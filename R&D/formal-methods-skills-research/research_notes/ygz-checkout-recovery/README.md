# Checkout trả Pending, phục hồi giỏ hàng và đối soát lượt Held

Phần bổ sung cho [giai đoạn 11](../ygz-coupon-lifecycle/README.md) xử lý
ba vấn đề của cùng luồng checkout. Trên clone YGZ sạch, **15/15 tình huống đạt**.
Trong 14 yêu cầu được nhận, 8 đơn đã xác nhận và 6 giỏ được phục hồi.
Một yêu cầu lỗi trước khi nhận đơn nên giỏ giữ nguyên.

[Bản vá](checkout-recovery.patch) · [Ticket](ticket/ticket.md) ·
[Quyết định](ticket/decision/README.md) · [Quan sát C#](evidence/observed.json) ·
[Kết quả](evidence/summary.json) · [Hồ sơ #186](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-pending-checkout-recovery.md)

## 1. Khách hàng thấy gì

Cả `POST /api/v1/baskets/checkout` và `POST /api/v1/baskets/checkout/blockchain`
trả `202 Accepted` sau khi lưu yêu cầu vào PostgreSQL. Trường `status` là
`Pending`. Phản hồi có `order_id` và `Location`. Chưa trả đường dẫn thanh toán
hay chi tiết đơn hàng.

Dùng `GET /api/v1/baskets/checkout/{orderId}` để đọc kết quả. Khi đi qua
gateway, ứng dụng khách thêm tiền tố dịch vụ Basket.

| HTTP | Trạng thái | Hành vi |
| --- | --- | --- |
| 202 | `Pending` | Tiếp tục kiểm tra cùng mã đơn. |
| 200 | `Confirmed` | Đơn đã lưu. Hiện đường dẫn phù hợp với phương thức thanh toán. |
| 200 | `Failed` | Đơn thất bại. Các dòng hàng đã được hoàn vào giỏ. |
| 404 | Không có kết quả | Không có mã đó hoặc không đúng chủ sở hữu, tenant hay chi nhánh. |

Dùng lại cùng `checkout_id` cho cùng yêu cầu thường. Luồng blockchain
dùng `crypto_uuid`. Khóa cũ với nội dung khác bị từ chối. Khi thiếu
`checkout_id`, máy chủ vẫn có thể tạo mã mới nên không thể nhận diện
hai lần gửi là cùng một thao tác.

Ứng dụng khách dùng chung một hàm kiểm tra trạng thái. Chỉ kết quả
`Confirmed` cho phép chuyển trang. Sau khi có kết quả cuối, ứng dụng
đọc lại giỏ từ máy chủ. Thời gian chờ trên giao diện giới hạn khoảng
hai phút. Hết thời gian chờ không hủy yêu cầu trên máy chủ.

## 2. Giỏ hàng được phục hồi thế nào

Marten đọc lại giỏ gốc vì phép tính giảm giá thay đổi bản sao trong bộ nhớ.
Khi nhận đơn, một giao dịch lưu `PendingCheckout` và tạm lấy ra đúng
các dòng được gửi. Tài liệu này giữ bản gốc của các dòng hàng, thông điệp
tạo đơn, thông tin người đặt và khóa đối chiếu yêu cầu.

Khi thất bại chắc chắn, một giao dịch khác đọc giỏ hiện tại, hoàn số lượng
và đánh dấu `Failed`. Cùng SKU thì cộng lại số lượng. Các dòng khác
được giữ nguyên. Nếu giỏ đã bị xóa, chỉ dựng lại những dòng đã tạm giữ.
Khi thành công, máy chủ bỏ bản lưu các dòng hàng mà không xóa lần nữa
trên giỏ hiện tại. Marten kiểm tra phiên bản và trạng thái cuối để chống
xử lý trùng. Tác vụ nền thử lại nếu chưa xóa được bản cache cũ.

| Tình huống | Kết quả quan sát |
| --- | --- |
| Đơn bị PostgreSQL từ chối | Hoàn 2 sản phẩm đã chọn, giữ nguyên dòng chưa chọn. |
| Khách thêm 3 sản phẩm cùng SKU và một dòng khác | Giỏ có 5 sản phẩm của SKU đó và vẫn còn dòng mới. |
| Khách xóa giỏ trong khi chờ | Chỉ khôi phục 2 sản phẩm đã tạm giữ. |
| Hai khách tranh lượt cuối | Một đơn xác nhận. Giỏ của người còn lại được hoàn. |
| Tạo URL thanh toán thất bại | HTTP 400, không tạo bản ghi chờ, giỏ không đổi. |
| Đơn không dùng coupon | Vẫn qua Pending, lưu tổng gốc, không tiêu thụ lượt. |

## 3. Tự động đối soát

Hai tác vụ `BackgroundService` được đăng ký trong mã YGZ. Tác vụ Basket
đọc yêu cầu đang chờ và gửi qua MassTransit. Tác vụ Discount quét các lượt
`held` đến hạn, độc lập với lần gửi lại của Basket. Mỗi đợt đọc tối đa
32 bản ghi. Khóa dòng và thời điểm thử tiếp theo giới hạn xử lý trùng.
Ordering trả kết quả có mã đơn tương ứng.

Trong phép đo, **tạm dừng tác vụ Basket** cho tới khi tác vụ Discount
đã tự đối soát các lượt bên dưới.

| Trạng thái khi gián đoạn | Tác vụ Discount thực hiện |
| --- | --- |
| Đã giữ lượt, chưa ghi đơn | Gửi lại dữ liệu đã lưu với cùng mã đơn. Xác nhận một đơn, một lượt. |
| Đơn đã lưu, mất phản hồi, bản ghi cũ thiếu payload | Kiểm tra mã đơn và coupon, xác nhận lượt đã dùng. |
| Ordering từ chối ghi đơn | Xác nhận không có đơn, hoàn một lượt và ghi `released`. |
| Chưa xác định được kết quả | Giữ `held`, giỏ vẫn `Pending`. Lần quét sau tự xác nhận khi dịch vụ hoạt động lại. |

Không hoàn lượt chỉ vì quá thời gian. Với bản ghi cũ thiếu cả payload và
bằng chứng kết quả ở Ordering, hệ thống giữ lượt, ghi cảnh báo và thử lại.
Cần điều tra các bản ghi như vậy nếu không thể khôi phục kết quả gốc.

Bản vá có bước khởi tạo bảng `coupon_claims`, bổ sung `payload`,
`retry_at` và chỉ mục các lượt chờ. Đã chạy trên cơ sở dữ liệu tạm.
Cần duyệt quyền DDL, nâng cấp schema, thời hạn giữ dữ liệu và cách bảo vệ
thông tin đặt hàng trước khi triển khai.

## 4. Chứng cứ và giới hạn

- [Chương trình quan sát](Observe.cs) và [host](Host.cs) chạy C# thật
  với PostgreSQL 15.18, Marten 7.38.1, EF và MassTransit in-memory.
  Ba cơ sở dữ liệu tách riêng cho Basket, Discount và Ordering.
  Kết quả đọc giỏ qua cache khớp PostgreSQL trong cả 15 ca. Có kiểm tra
  gửi trùng, phản hồi muộn, tra cứu khác người dùng và liên kết bị ẩn.
- Gọi trực tiếp controller và kiểm tra đối tượng HTTP cùng JSON.
  Chưa chạy trình duyệt, gateway, middleware xác thực, RabbitMQ, Redis
  hoặc cổng thanh toán thật. Mô phỏng gián đoạn bằng ngoại lệ và khởi động
  tác vụ quét với context mới. Chưa thử tắt tiến trình giữa lúc triển khai.
- [Hàm kiểm tra trạng thái trên web](client-replay.mjs) chạy bằng Node.js
  trên 14 phản hồi đã nhận. Kiểm tra cú pháp 4 tệp TypeScript/TSX và
  kiểu nghiêm ngặt của hàm chờ. Chưa build toàn bộ ứng dụng Next.js.
- [Recovery.tla](Recovery.tla) mô hình hóa một checkout với một lượt đang
  giữ. TLC duyệt 10 trạng thái. Các đối chứng phát hiện xác nhận sớm,
  hoàn lượt khi chưa biết kết quả, hoàn giỏ hai lần và không có tác vụ quét.
  Tính hoàn tất giả định dịch vụ hoạt động lại, có dữ liệu để tiếp tục
  và các bước sẵn sàng cuối cùng được thực thi.
- [Registry](evidence/registry.json) nhận diện thay đổi ở `checkout.pending`
  và `checkout.recovery`. Hai bằng chứng ban đầu vẫn `STALE`. `checkout.price`
  vẫn `CURRENT/PASS`. Các bản ghi thử và nguồn mới ở clone tạm chưa được stage.
  [Bàn giao](evidence/handoffs.json) ghi phạm vi Worker và 6 yêu cầu sai do
  điều phối viên gửi thử.

## 5. Chạy lại

Từ gốc Base Harness Repo, dùng Python 3.10+, Java, TLC 2.19.
Đặt `TLA2TOOLS_JAR` và nếu cần `JAVA_EXE`. Mỗi lần dùng thư mục mới.

```powershell
$p = 'R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery'
$work = Join-Path ([IO.Path]::GetTempPath()) ('ygzr-' + [guid]::NewGuid())
python -I -B -X utf8 "$p/verify.py" --out "$work/saved"
```

Để đo lại C#, cần Git, .NET SDK, Node.js có hỗ trợ TypeScript, Docker
và image PostgreSQL có sẵn theo [digest của giai đoạn 9](../ygz-coupon-ticket/observe.py).
Dùng `$feed` trỏ tới nguồn NuGet cục bộ. Có thể truyền `--feed` nhiều lần.
Phiên này build `net8.0` bằng SDK 10.0.302 và chạy .NET 10.0.10 qua
`--roll-forward Major`. Build có 53 cảnh báo và 0 lỗi.

```powershell
$ygz = 'mock-sources/YGZ-Microservices-Multitenancy'
python -I -B -X utf8 "$p/capture.py" --ygz $ygz --feed $feed --feed "$HOME/.nuget/packages" --out "$work/fresh"
if ($LASTEXITCODE -ne 0) { throw 'Recovery capture failed' }
python -I -B -X utf8 "$p/verify.py" --captures "$work/fresh" --out "$work/checked"
```

[capture.py](capture.py) tạo clone tạm tại `b144931` rồi áp lần lượt
Quantity, Discount, Lifecycle và [checkout-recovery.patch](checkout-recovery.patch).
Bản vá bổ sung phụ thuộc ba bản trước. [verify.py](verify.py) kiểm tra
dấu băm, dữ liệu, mã web đã áp và mô hình. Hai khách tranh lượt cuối
có thể đổi vị trí người thắng giữa các lần chạy.
