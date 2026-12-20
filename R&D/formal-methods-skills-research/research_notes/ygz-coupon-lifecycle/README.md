# Giai đoạn 11 · Vòng đời coupon từ Basket qua Discount đến Ordering

**Hai bản vá cùng chạy vẫn để hai khách hàng dùng lượt cuối.** Cả hai đơn
được lưu với giá giảm và số dư vẫn là 1. Trong ba lần tạo tranh chấp,
bản phối hợp chỉ lưu một đơn mỗi lần và số dư về 0.

**Phản hồi của Basket vẫn có thể đến quá sớm.** Trong 6/22 tình huống của
bản phối hợp, ít nhất một yêu cầu đã nhận kết quả thành công của Basket nhưng
không có đơn tương ứng trong Ordering. Phép đo 22/22 bên dưới áp dụng cho
trạng thái lưu và xử lý sự kiện. Chưa thể coi phản hồi checkout là xác nhận cuối.

[Ticket](ticket/ticket.md) · [Quyết định](ticket/decision/README.md) ·
[Kết quả](evidence/summary.json) · [Bản vá bổ sung](coupon-lifecycle.patch) ·
[Hồ sơ #185](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-coupon-lifecycle.md)

## 1. So sánh ba cách xử lý

Dùng YGZ `b144931bfda55938676845ccfbb282b18b298a9c` với cả hai bản vá
[Quantity](../ygz-coupon-ticket/coupon-quantity.patch) và
[Discount](../ygz-discount-ticket/coupon-discount.patch).
Mỗi cách xử lý bắt đầu với một cụm PostgreSQL 15.18 tạm mới.
Mỗi tình huống dùng coupon riêng. Số lượt tiêu thụ ròng bằng số dư đầu trừ số dư cuối.

| Cách xử lý | Kịch bản đạt | Đơn lưu | Lượt tiêu thụ ròng | Ca sai cân bằng |
| --- | ---: | ---: | ---: | ---: |
| [Ghép hai bản vá](evidence/combined.json) | 3/22 | 24 | 0 | 19 |
| [Trừ trước mỗi lần giao sự kiện](evidence/direct.json) | 13/22 | 19 | 25 | 6 |
| [Phối hợp theo mã đơn](evidence/coordinated.json) | **22/22** | **16** | **16** | **0** |

Các tiêu chí yêu cầu số tiền đúng, không vượt số lượt và chỉ tạo một đơn
cho mỗi yêu cầu logic. Kiểm tra từng trường hợp riêng để tránh sai lệch
bù trừ khi cộng gộp. Số tiền trên các sự kiện và đơn đã quan sát khớp
mô hình ở cả ba bản. Lỗi chính nằm ở thời điểm trừ, hoàn và ghi nhận lượt.

| Tình huống | Kết quả quan sát |
| --- | --- |
| Giỏ 200, coupon cố định 1, hai dòng | Preview, sự kiện và đơn đều còn 199. Tổng các dòng đã lưu cũng là 199. |
| Giá trị phần trăm 1, 0,1 và 50 có trần 20 | Phải trả lần lượt 0, 180 và 180 theo quy ước thí nghiệm. |
| Hai khách hàng, một lượt | Khóa bảng để cả hai phiên cùng chờ ghi. Quan sát đủ hai phiên ở cả ba lần. Bản phối hợp chỉ cho một đơn được lưu. |
| Lỗi tạo URL thanh toán | Bản ghép báo lỗi nhưng đã phát sự kiện và lưu đơn. Bản sửa không phát sự kiện và không yêu cầu xóa giỏ. |
| PostgreSQL từ chối INSERT đơn | Bản trừ trực tiếp làm mất một lượt. Bản phối hợp hoàn một lượt và ghi `released`. |
| Gửi lại trước hoặc sau khi lưu | Với cùng `checkout_id`, có thể có hai thông điệp. Bản phối hợp tạo một đơn, trừ một lượt, gọi lập lịch một lần. |
| Giao trùng tuần tự hoặc đồng thời | Biên nhận đã xác nhận được dùng lại. Yêu cầu đổi khách hàng nhưng giữ mã đơn bị từ chối. |
| Gián đoạn sau giữ lượt, trước lưu đơn | Lần giao sau dùng lại lượt đã giữ và tạo đơn. |
| Mất phản hồi sau khi lưu đơn | Lần giao sau tìm thấy đơn và xác nhận lượt. Không ghi đơn hoặc trừ lượt thêm. |
| Hết hạn sau preview hoặc trước lúc trừ | Bản phối hợp không lưu đơn và không mất lượt. |
| Timeout khi tra cứu hoặc nhận lượt | Không có đơn hoặc lượt mất trong bản phối hợp. Khi lỗi ở bước nhận lượt, Basket đã trả thành công trước đó. |

### 6 tình huống phản hồi sớm

Ba ca tranh lượt cuối, lỗi ghi đơn, hết hạn sau khi phát sự kiện và timeout
khi trừ lượt. `CheckoutBasketHandler` gọi publish rồi yêu cầu xóa các dòng đã chọn.
`BasketController` ánh xạ kết quả thành công sang `Ok` theo mã nguồn.
Thử nghiệm ghi nhận kết quả handler và lời gọi xóa giỏ qua bộ mô phỏng.
Chưa gửi HTTP thật hay xác nhận việc xóa trên kho giỏ thật.

Đề xuất dùng trạng thái đang xử lý cho tới khi Ordering xác nhận. Khi đơn
thất bại, giữ hoặc phục hồi giỏ. Cần quyết định thời điểm cho phép khách
thanh toán, luồng thông báo kết quả và cách xử lý các lượt giữ quá hạn
trước khi đưa thay đổi này vào hệ thống thật.

## 2. Phần nào chạy thật

[Observe.cs](Observe.cs) điều khiển 22 kịch bản. [Adapters.cs](Adapters.cs)
nối các phương thức C# với dữ liệu giả và thu kết quả.

1. Ghi coupon bằng EF, đọc lại bằng `GetCouponByCodeHandler` ở context khác.
   Preview chạy `GetCheckoutBasketHandler`. Client và server trao đổi bản tin
   đã mã hóa và giải mã Protobuf trong tiến trình.
2. Checkout thường đi từ JSON qua DTO và Mapster tới `CheckoutBasketHandler`.
   Ca blockchain gọi `CheckoutBasketWithBlockchainHandler` bằng command.
   Cả hai chạy `Handle`. Biên publish ghi lại JSON của
   `BasketCheckoutIntegrationEvent`. Thử lại bằng cách giao lại nội dung đó.
3. Bản phối hợp dùng `CouponClaims` trước khi chuyển thông điệp cho Ordering.
   Bộ điều phối gọi `DiscountService.UseCouponGrpc`, mapping, handler và
   câu UPDATE của giai đoạn 9 trong cùng giao dịch Discount.
4. `BasketCheckoutIntegrationEventHandler.Consume` chuyển thông điệp tới
   `CreateOrderHandler`. Repository và EF lưu thật ở cơ sở dữ liệu Ordering riêng.
   Đọc trực tiếp `Orders`, `OrderItems`, `Coupons` và biên nhận từ các kết nối khác.

Dữ liệu danh tính, giỏ, tồn kho catalog, bộ chuyển tiếp MediatR, broker, scheduler
và dịch vụ thanh toán được mô phỏng. Có COD, tạo URL VNPay giả lập và lệnh
blockchain với dữ liệu giả. Không gọi nhà cung cấp, không chuyển tiền, không
tạo giao dịch blockchain. Không chạy HTTP, mạng gRPC, MassTransit thật,
Quartz thật, callback hoặc migration triển khai.

### Cơ chế thử nghiệm

`coupon-lifecycle.patch` áp **sau** hai bản vá trước. Worker sửa bốn tệp Basket.
Điều phối viên thêm `CouponClaims.cs` trong Discount. Chỉ chương trình thí nghiệm
nối lớp này vào đường giao thông điệp. Áp patch riêng lên các dịch vụ đang chạy
chưa kích hoạt cơ chế này.

- `checkout_id` là khóa tùy chọn cho checkout thường. Khi thiếu, Basket
  tiếp tục sinh GUID mới. Hai lần thử lại phải mang cùng khóa.
- Biên nhận ràng buộc mã đơn với coupon, khách hàng và nội dung checkout.
  Khóa duy nhất trên mã đơn chỉ cho phép một lần giữ lượt. Ghi `held`
  và trừ lượt trong cùng giao dịch PostgreSQL của Discount.
- Khi xử lý tiếp, khóa dòng biên nhận. Nếu đã có đơn, xác nhận lại.
  Nếu chưa có, chạy consumer. Chỉ hoàn lượt khi giao dịch tạo đơn đã bị
  từ chối chắc chắn. Kết quả chưa rõ giữ nguyên `held` chờ giao lại.
- Hai cơ sở dữ liệu có giao dịch riêng. Việc đối chiếu giả định mọi đơn trong
  thử nghiệm đi qua cùng bộ xử lý và cùng khóa nghiệp vụ. Cần kiểm tra đầy đủ
  danh tính đơn và ràng buộc tenant khi có nhiều nguồn ghi độc lập.
  Cần cơ chế giao lại bền vững và đối soát định kỳ khi không có lần gửi lại.

## 3. Kiểm chứng hình thức và Harness

- [TLA+](Lifecycle.tla) mô hình hóa hai mã đơn, lần lượt một và hai lượt.
  TLC duyệt 90 và 162 trạng thái. Năm đối chứng cho thấy lỗi bỏ trừ,
  không hoàn, trừ trùng, hoàn khi đơn đã lưu và bỏ kiểm tra hết hạn.
  Một vết thực thi cho thấy có thể xác nhận sau mất phản hồi.
  Không chứng minh hệ thống tự phục hồi khi không có lần giao lại.
- [Lean](Lifecycle.lean) kiểm tra bảy định lý. Mọi lịch sử hữu hạn của
  mô hình bảo toàn `còn lại + đang giữ + đã xác nhận`. Một khóa đã rời
  trạng thái mới không thể bị trừ lần nữa sau một chuỗi thao tác bất kỳ.
- [Rocq](../ygz-coupons/Discount.v) kiểm tra lại ba định lý của giai đoạn 8.
  Mã OCaml trích xuất cung cấp số tiền tham chiếu. Đầu vào dùng đơn vị
  1/100, kết quả là 1/10.000 đơn vị tiền. Giá trị 1 của PERCENTAGE được
  hiểu là 100%. Các ví dụ được chọn để lưu đúng ở độ chính xác hai chữ số.
  Chưa quyết định cách làm tròn hoặc xử lý mức cố định lớn hơn giỏ.
- [Z3 và cvc5](verify.py) so công thức với Rocq, số dư với số đơn và số tiền
  trên thông điệp và đơn. Hai bộ giải thống nhất 66 truy vấn mỗi bản.
  Mất chứng cứ chờ khóa hoặc sai dấu băm đầu vào cho kết quả chưa đủ bằng chứng.
- [Worker](evidence/agent.json) review không sửa tệp nào trong 2.588 tệp,
  sau đó sửa bốn tệp. Một lệnh mới loại bỏ hạn chế SOLANA ngoài phạm vi.
  Chín yêu cầu sai do điều phối viên gửi thử đều bị từ chối.
  Sổ lệnh xác nhận bàn giao theo giao thức hợp tác.
- [Registry](evidence/registry.json) phát hiện thay đổi trực tiếp ở
  `lifecycle.publication` và ảnh hưởng đến `lifecycle.delivery`.
  Khi thay bộ quan sát để chạy cả DTO và Mapster, `lifecycle.debit` cũng
  chuyển sang STALE. `lifecycle.price` vẫn CURRENT/PASS.
  Trong Consumer Repo tạm, 12 tệp Registry và tệp C# mới chưa được Git
  quản lý. Trước khi chia sẻ phải duyệt và lưu lại bằng chứng đúng phiên bản.

## 4. Chạy lại

Chạy từ gốc Harness. Cần Python 3.10+, Java, TLC, Lean, Z3, cvc5 và Docker
với image Rocq đã lưu cục bộ theo [verify.py của giai đoạn 8](../ygz-coupons/verify.py).
Đặt `TLA2TOOLS_JAR` và nếu cần `JAVA_EXE`, `LEAN_EXE`, `Z3_EXE`, `CVC5_EXE`.
Mỗi lần chạy dùng một đường dẫn đầu ra mới.

```powershell
$p = 'R&D/formal-methods-skills-research/research_notes/ygz-coupon-lifecycle'
$work = Join-Path ([IO.Path]::GetTempPath()) ('ygz11-' + [guid]::NewGuid())
python -I -B -X utf8 "$p/replay.py" --out "$work/saved"
```

Để chạy C# từ clone sạch, cần .NET SDK, Git, PostgreSQL image theo
[observe.py của giai đoạn 9](../ygz-coupon-ticket/observe.py) và thư mục
NuGet ngoại tuyến `$feed`. Lệnh tạo clone cục bộ, áp hai bản vá, chạy bản
ghép và bản đối chứng, áp bản vá bổ sung rồi chạy bản phối hợp.

```powershell
$ygz = 'mock-sources/YGZ-Microservices-Multitenancy'
python -I -B -X utf8 "$p/replay.py" --ygz $ygz --feed $feed --out "$work/full"
```

[replay.py](replay.py) chạy lại mô hình và đối chiếu lịch sử bàn giao đã lưu.
Bước này không gọi lại Agent. [capture.py](capture.py) dùng SDK 10.0.302 với
`net8.0`, runtime .NET 10.0.10 qua `--roll-forward Major`. Chỉ biên dịch các
phần persistence dùng trong Ordering. Hai build có 33 cảnh báo, 0 lỗi.
Chạy `verify.py` riêng trả 0 khi các tiêu chí lưu bền đạt và đối chứng bộc lộ lỗi,
1 khi bản phối hợp vi phạm tiêu chí, 2 khi dữ liệu hoặc công cụ chưa đủ.
Đọc cả `acceptedWithoutAllOrders` trong báo cáo để đánh giá trải nghiệm khách hàng.
