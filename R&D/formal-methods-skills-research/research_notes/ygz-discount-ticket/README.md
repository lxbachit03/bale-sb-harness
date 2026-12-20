# Giai đoạn 10 · Một ticket sửa Coupon Discount của YGZ

**Sau khi sửa ánh xạ, 128/128 ca đã truyền đúng loại coupon nhưng vẫn còn
60 ca sai số tiền.** Lần sửa tiếp theo ở Basket đưa kết quả lên 128/128.
Áp [bản vá bảy tệp](coupon-discount.patch) lên một clone sạch khác đã tái hiện
đúng từng byte dữ liệu quan sát.

[Ticket](ticket/ticket.md) · [Quyết định kỹ thuật](ticket/decision/README.md) ·
[Bảng kết quả](evidence/scores.json) · [Hồ sơ #184](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-discount-ticket-replay.md)

## 1. Hợp đồng thử nghiệm

Một ticket `TBD-fix-coupon-discount` trên YGZ `b144931bfda55938676845ccfbb282b18b298a9c`.
Harness tại `189cdfc`. Tiêu chí lấy từ hợp đồng mở rộng của
[giai đoạn 8](../ygz-coupons/README.md). Người sở hữu sản phẩm chưa xác nhận
quy ước này cho môi trường thật.

- Giữ nguyên loại, giá trị ban đầu và trần giảm khi đọc coupon và truyền qua Protobuf.
- Với `PERCENTAGE`, giá trị lớn hơn 0 đến hết 1 là tỷ lệ. Nhân với 100 để đổi sang điểm phần trăm.
  Trên 1 là điểm phần trăm. Phần trăm bằng 0 cho mức giảm 0.
- Với `FIXED_AMOUNT`, trừ đúng số tiền một lần trên tổng giỏ. Trần dương áp dụng một lần.
- Hai truy vấn phải hiển thị cùng quy ước. Tổng theo dòng phải khớp với toàn giỏ trên các ca chia hết.

**Điểm cần xác nhận trước khi áp dụng** là đơn vị nhập phần trăm.
Trên giỏ 200 không trần, `1` giảm 200 còn `1,01` giảm 2,02.
Cùng giá trị `1` ở loại cố định chỉ giảm 1. Xác nhận quy ước với bên tạo coupon
trước khi thay đổi giá thanh toán thật.

## 2. Kết quả chạy C#

| Phiên bản | AC1 · Truyền loại và giá trị | AC2 · Chuẩn hóa, hiển thị | AC3 · Số tiền | AC4 · Chia theo dòng | Đạt toàn bộ |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Mã gốc](evidence/before.json) | 64/128 | 56/128 | 68/128 | 34/64 | **56/128** |
| [Chỉ đổi dấu so sánh](evidence/wide.json) | 64/128 | 64/128 | 76/128 | 38/64 | **64/128** |
| [Worker sửa ánh xạ](evidence/wire.json) | 128/128 | 96/128 | 68/128 | 34/64 | **68/128** |
| [Worker sửa thêm Basket](evidence/final.json) | 128/128 | 128/128 | 128/128 | 64/64 | **128/128** |

Mỗi hàng đếm kịch bản. AC4 áp dụng cho 64 giỏ nhiều dòng.
Kết quả của 64 giỏ một dòng khớp với các bản tương ứng `original`, `wide`
và `typed` của giai đoạn 8 trên toàn bộ trường đã đo chung.

| Giỏ 200 không trần, giá trị 1 | Mã gốc | Chỉ đổi `<` thành `≤` | Chỉ sửa ánh xạ | Bản cuối |
| --- | ---: | ---: | ---: | ---: |
| Phải trả với `PERCENTAGE` | 198 | 0 | 198 | **0** |
| Phải trả với `FIXED_AMOUNT` | 198 | 0 | 198 | **199** |

Điều phối viên tạo bản đối chứng chỉ đổi dấu trong thư mục build tạm.
Worker sửa lỗi theo hai bước.

1. EF lưu `FIXED_AMOUNT`. Server chỉ nhận `FIXED`. Client chờ
   `DiscountTypeFixedAmount` trong khi mã sinh từ Protobuf dùng `DiscountTypeFixed`.
   Bản vá nhận cả tên cũ và tên thực tế, giữ nguyên schema.
2. Các thành viên `EDiscountType` cùng có giá trị số 0. Bản vá dùng tên
   để phân biệt loại coupon trong `CalculateEfficientCart`. Bảy chỗ chuyển đổi
   lặp được thay bằng một quy tắc tại hàm tính giỏ. Hai truy vấn hiển thị
   kết quả đã tính. Bỏ lần gọi tính giỏ trùng khi xem trước checkout.

Bốn đường tính đồng ý với nhau ngay cả khi mã gốc sai. Sau sửa, tổng trả
thay đổi ở 8 ca phần trăm và 52 ca cố định. Giỏ gồm 2 sản phẩm giá 25
và 1 sản phẩm giá 150 được chia mức giảm cố định 1 thành 0,25 và 0,75.

### Phạm vi đo

[capture.py](capture.py) dựng bản C# từ các tệp trong checkout thử nghiệm.
[Observe.cs](Observe.cs) ghi 32 coupon vào PostgreSQL 15.18, mỗi coupon
dùng cho bốn giỏ. Query dùng `DbContext` mới. `GetCouponByCodeHandler`,
repository EF, `DiscountService.GetCouponByCodeGrpc` và mã Protobuf hai phía
đều chạy thật. Mỗi giỏ có bốn kết quả theo thứ tự sau.

1. `GetBasketHandler.Handle`.
2. `GetCheckoutBasketHandler.Handle`.
3. `CheckoutBasketHandler.HandleFinalCart`.
4. `CheckoutBasketWithBlockchainHandler.HandleFinalCart`.

Các dòng dữ liệu có `units` bằng 100 lần giá trị nhập. Mỗi mảng `lines`
ghi đơn giá, số lượng, mức giảm và tổng phải trả của dòng.
Ma trận gồm 2 loại × 8 giá trị (0, 0,01, 0,10, 0,99, 1, 1,01, 10, 100)
× 2 mức trần (không có hoặc 20) × 2 tổng giỏ (200 hoặc 300) × 2 cấu trúc.
Giỏ tách dòng luôn có hai đơn vị ở dòng đầu và một đơn vị giá 150 ở dòng sau.

## 3. Bằng chứng hình thức

- [Rocq](../ygz-coupons/Discount.v) chứng minh tương đương hai chiều với
  đặc tả phân trường hợp, giới hạn và ví dụ biên. [Kết quả kiểm tra](evidence/rocq.json)
  ghi kernel không có tiên đề. Giới hạn giả định tổng không âm, đầu vào
  từ 0 đến 100 và số tiền cố định không vượt tổng giỏ. Mã OCaml trích xuất
  trả mức giảm theo đơn vị 1/10.000. Chứng minh áp dụng cho mô hình.
- [compare.py](compare.py) đối chiếu trực tiếp C# với kết quả OCaml.
  Z3 và cvc5 kiểm tra độc lập công thức tính tiền và giá trị chuẩn hóa.
  Mỗi bản có 128 truy vấn đối chiếu công thức với Rocq và 128 truy vấn
  đối chiếu bốn đường tính C#. Hai solver thống nhất 256/256.
  Một bản sao thiếu một đường tính đã trả `INCONCLUSIVE`.
- [DiscountAcceptance.tla](DiscountAcceptance.tla) xét hai đợt giao mã.
  TLC duyệt hết 28 trạng thái khi yêu cầu đúng bàn giao và bằng chứng đạt.
  [Vết thực thi](evidence/handoff.json) ghi lần lượt phiên bản mã, lần bàn giao,
  báo cáo ánh xạ, báo cáo giỏ và trạng thái nghiệm thu. Số 0 nghĩa là chưa có.

| Điều kiện thử trong mô hình | Trạng thái nghiệm thu mà TLC tìm thấy |
| --- | --- |
| Chỉ cần ánh xạ đạt | `2, 2, 2, 0, true` |
| Có báo cáo giỏ nhưng bỏ qua kết quả FAIL | `2, 2, 2, 2, true` |
| Nhận bàn giao cũ | `3, 2, 2, 3, true` |
| Gắn báo cáo giỏ cũ cho mã mới | `3, 3, 2, 2, true` |
| Giữ đủ điều kiện và dùng lại phần ánh xạ còn hiệu lực | `3, 3, 2, 3, true` |

Bốn dòng đầu là phản ví dụ. Dòng cuối chứng minh có đường đi hợp lệ trong
mô hình hữu hạn. Nó dựa vào tập đầu vào ánh xạ không đổi giữa hai lần giao.
Trong phép đo thực tế, cả bốn tiêu chí đều được chạy lại trên bản cuối.

## 4. Agent và Harness

- [Worker mới](evidence/review.md) phát hiện cả hai nhóm lỗi khi review.
  So sánh nội dung 2.588 tệp ngoài `.git` cho thấy không có thay đổi.
  Hai lệnh tiếp theo chỉ sửa đúng 2 rồi 5 tệp. [Sổ lệnh](evidence/agent.json)
  lưu ba biên nhận. Băm tệp gốc được kiểm tra trước khi nhận. Băm văn bản
  chuẩn hóa cho phép đối chiếu lại giữa các checkout khác kiểu xuống dòng.
- Điều phối viên gửi 9 yêu cầu sai vào `epoch.py`. Sổ lệnh từ chối cấp trùng
  1 lần, nộp trùng 3 lần, dùng quyền cũ 2 lần, sai đích 2 lần và cấp sau
  khi đóng 1 lần. [handoff.py](handoff.py) đối chiếu với hai mô hình quyền.
  Đây là phép thử của điều phối viên. Sổ lệnh chỉ quản lý việc nhận kết quả.
- [Registry](evidence/registry.json) giữ `discount.reference` ở `CURRENT/PASS`.
  `discount.wire` và `discount.cart` khởi đầu ở `CURRENT/FAIL`. Sửa hai bộ
  chuyển đổi làm bằng chứng truyền dữ liệu cũ đi. Bằng chứng tính giỏ cũng
  thành `STALE` qua phụ thuộc `@discount.wire`. So riêng đợt tiếp theo, Registry
  chỉ ra đúng năm tệp của `discount.cart` dù nhãn vẫn là `STALE`.
- Ticket thử nghiệm `resolved` nhờ bằng chứng mới. Bản ghi FAIL ở commit
  gốc vẫn còn. Kiểm tra cấu trúc đạt. `harness-check --formal` báo bằng chứng
  cũ và 14 tệp Registry chưa được Git quản lý trong clone tạm. Cần duyệt và
  lưu bằng chứng với đúng phiên bản mã trước khi chia sẻ cho dự án thật.

## 5. Chạy lại

Chạy PowerShell từ gốc Base Harness Repo. Cần Python 3.10+, Java, TLC,
Z3, cvc5 và Docker có sẵn image Rocq theo digest trong
[verify.py](../ygz-coupons/verify.py). Đặt `TLA2TOOLS_JAR`. Có thể đặt
`JAVA_EXE`, `Z3_EXE`, `CVC5_EXE` theo máy. Phiên thử dùng TLC 2.19, Z3 5.1.0,
cvc5 1.3.4, Rocq 9.2, Stdlib 9.1.0 và OCaml 4.14.2.

```powershell
$p = 'R&D/formal-methods-skills-research/research_notes/ygz-discount-ticket'
$work = Join-Path ([IO.Path]::GetTempPath()) ('ygz10-' + [guid]::NewGuid())
python -I -B -X utf8 "$p/replay.py" --out "$work/saved"
```

[replay.py](replay.py) chấm lại bốn tập dữ liệu và kiểm tra các bàn giao đã
ghi. Mã 0 đòi hỏi ba bản đầu FAIL và bản cuối PASS. Khi gọi `compare.py`
riêng, 0 là đạt, 1 là có vi phạm và 2 là thiếu bằng chứng. Lệnh không gọi lại Agent.

```powershell
$ygz = 'mock-sources/YGZ-Microservices-Multitenancy'
python -I -B -X utf8 "$p/replay.py" --ygz $ygz --out "$work/registry"
python -I -B -X utf8 "$p/replay.py" --ygz $ygz --feed $feed --out "$work/full"
```

`--ygz` tạo clone tạm từ nguồn cục bộ, dựng lại Registry và áp patch theo
đúng hai phạm vi. Lệnh cuối cần gán `$feed` tới thư mục NuGet ngoại tuyến,
.NET SDK và image PostgreSQL có sẵn theo digest trong [observe.py](../ygz-coupon-ticket/observe.py).
Nó build và đo lại cả bốn bản. Phiên thử build `net8.0` bằng SDK 10.0.302,
chạy .NET 10.0.10 qua `--roll-forward Major`. Năm lần build ban đầu có
cùng 16 cảnh báo sẵn có, 0 lỗi. [Dấu băm](evidence/inputs.json) ghi nhận
296 tệp nguồn và kết quả áp lại trên clone sạch.

## 6. Giới hạn trước khi triển khai

- Dữ liệu giỏ, danh tính và catalog là giả lập. Gọi dịch vụ trong tiến trình.
  Kiểm tra mạng, middleware, migration và toàn bộ checkout trên môi trường
  phù hợp trước khi triển khai. Chưa tạo đơn hàng hay thanh toán.
- Chưa xét giỏ trộn hàng không chọn, làm tròn tiền hoặc coupon lớn hơn
  giá trị giỏ. Cần chốt chính sách cho các trường hợp này.
- Hai bộ chuyển đổi còn có bên gọi ngoài luồng coupon. Cần kiểm tra riêng
  các khuyến mãi sự kiện. Thử nghiệm giữ phép tính giá theo từng đơn vị
  ở `CalculateDiscountAmount` ngoài phạm vi sửa.
- Kết quả từ một Worker và một ticket chưa đủ để ước lượng mức tăng năng suất.
  Không thay đổi skill dùng chung, quy trình CI hay quy tắc nghiệm thu mặc định.
