# Đối chiếu Coupon Quantity và Coupon Discount trên YGZ

Thử nghiệm ở [commit b144931](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/commit/b144931bfda55938676845ccfbb282b18b298a9c)
cho thấy mã C# gốc **không đạt hợp đồng thử nghiệm**. Xem [kết quả máy đọc được](summary.json)
và [hồ sơ #182](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-ygz-coupon-formal-verification.md).
Các quy ước dưới đây phục vụ thí nghiệm, chưa phải quyết định thay đổi sản phẩm.

## 1. Coupon Quantity

Giả sử mỗi yêu cầu thành công tiêu thụ đúng một lượt. Không có hoàn lượt,
bổ sung hoặc thử lại. Với số lượt đầu là `n`, sau mỗi lần ghi phải có
`còn lại + số lần thành công = n`. Khi cả hai yêu cầu hợp lệ đã kết thúc,
số lần thành công phải bằng `min(n, 2)`.

[Quantity.cs](Quantity.cs) chạy `UseCouponHandler.Handle` và `Coupon.UseCoupon` thật.
Hai yêu cầu A, B có cùng mã. Mỗi yêu cầu đọc một đối tượng riêng. Mỗi chữ hoa
là một lần đọc, chữ thường là lúc hoàn tất yêu cầu. Bộ điều phối kiểm soát
thời điểm xác nhận ghi. Mỗi cách lưu có 4 mức tồn từ 0 đến 3 và đủ 6 thứ tự
giữ nguyên quan hệ đọc trước khi hoàn tất. Xem [quan sát C#](observations/quantity.json).

| Cách lưu trong bộ mô phỏng | Sai cân bằng | Thành công vượt số lượt đầu |
| --- | ---: | ---: |
| `original` lưu đúng giá trị handler gửi | 18/24 | 6/24 |
| `snapshot` trừ 1 từ giá trị đã đọc rồi ghi đè | 12/24 | 4/24 |
| `atomic` trừ 1 nếu số lượng hiện tại còn dương, trả lỗi khi hết | 0/24 | 0/24 |

Hai ví dụ cùng bắt đầu với 1 lượt.

- `AaBb` trên bản gốc. A gửi 1 và nhận thành công. B đọc lại 1, gửi 1 và cũng thành công. Số lượt cuối vẫn là 1.
- `ABab` trên bản trừ từ giá trị đã đọc. A và B cùng đọc 1 và cùng ghi 0. Cả hai thành công. Chỉ kiểm tra số lượt không âm sẽ bỏ sót trường hợp này.

[Quantity.tla](Quantity.tla) mô hình hóa các thao tác đọc và hoàn tất riêng.
TLC duyệt 76 trạng thái cho mỗi cách lưu khi đối chiếu. Cả 72 lịch đều khớp
về giá trị đọc, việc gửi lệnh ghi, số lượt trước và sau, cùng quyết định.
Các lượt kiểm tra bất biến chạy riêng. Đây là kiểm tra hữu hạn, không có
giả định công bằng hay cam kết hoàn tất khi tiến trình bị dừng.

[Quantity.lean](Quantity.lean) chứng minh với mọi số tự nhiên `n, k` rằng
mô hình tuần tự trừ có điều kiện cho kết quả `(n − k, min(n, k))` với phép trừ
chặn tại 0. Bốn khai báo qua kiểm tra, chỉ dùng `propext` và `Quot.sound`.
Muốn suy ra tính chất đó cho hệ thống thật cần xác nhận tính nguyên tử của thao tác lưu.

### Điều kiện sử dụng và xác nhận ghi

- Trong 16 tổ hợp còn 0 hoặc 1 lượt, active hoặc inactive, hết hạn hoặc còn hạn,
  đã xóa hoặc chưa xóa, quy tắc tham chiếu chỉ nhận mã active còn lượt,
  còn hạn và chưa xóa. Z3 và cvc5 khớp hành vi quan sát ở 16/16 tổ hợp.
  So với quy tắc tham chiếu, handler trực tiếp lệch 7/16 và `IsValid()` lệch 1/16.
  `EDiscountState.ACTIVE` và `INACTIVE` có cùng giá trị số. Luồng tra cứu theo
  code còn kiểm tra hạn, tồn và tên trạng thái. Không suy diễn kết quả handler
  trực tiếp thành kết quả của toàn bộ checkout.
- Ba ca riêng dùng `GenericRepository.UpdateAsync` thật và EF theo dõi thực thể.
  Chỉ thay đầu vào đọc và bước lưu. Khi ghi 1 dòng, 0 dòng hoặc ném ngoại lệ,
  handler đều báo thành công. Hai ca sau trả `Success(false)` từ repository
  vì phép chuyển ngầm của `Result<bool>`. Handler chỉ kiểm tra `IsFailure`.

**Đề xuất** xác định điều kiện hợp lệ ngay tại thao tác tiêu thụ. Trừ có
điều kiện trong cùng lần ghi, kiểm tra cả kết quả lẫn số dòng ảnh hưởng,
phân biệt hết lượt và lỗi lưu. Thử lại với giao dịch đồng thời trên cơ sở dữ
liệu thử nghiệm trước khi kết luận về PostgreSQL.

## 2. Coupon Discount

Thử hai hợp đồng khác nhau. Hợp đồng hẹp theo [ca review cũ](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1206-cross-provider-code-review.md)
quy ước `PERCENTAGE = 1` là 100% và giữ hành vi cũ của loại khác. Hợp đồng
mở rộng còn yêu cầu giữ đúng loại khi truyền và trừ số tiền cố định một
lần trên giỏ. Phần trăm trong khoảng (0, 1] được nhân 100. Trên 1 được
hiểu là điểm phần trăm. Ví dụ 1,01 được hiểu là 1,01%. Cần xác nhận đơn
vị tại nguồn vì hai cách biểu diễn tạo bước nhảy ngay sau 1.

[Discount.cs](Discount.cs) tạo Coupon, gọi `GetCouponByCodeGrpc` phía server,
tuần tự hóa và đọc lại Protobuf phía client. Hai query `GetBasket` và
`GetCheckoutBasket` chạy qua `Handle`. Hai lệnh checkout chỉ chạy phương thức
tính giỏ `HandleFinalCart` qua reflection. Dữ liệu giả thay cho mediator,
kho giỏ hàng, người dùng và catalog. Không gọi mạng, thanh toán hoặc phát sự kiện.

Mỗi bản chạy 64 bộ đầu vào. Có hai loại, tám giá trị 0, 0,01, 0,10, 0,99,
1, 1,01, 10, 100, giỏ một mặt hàng giá 200 hoặc 300, không trần hoặc trần
20. Tệp JSON lưu `units` bằng 100 lần giá trị đầu vào. Bốn số tiền được ghi
theo thứ tự hai query, checkout thường, checkout blockchain.

| Bản C# | Phần trăm khớp đầy đủ | Cố định khớp số tiền | Cố định khớp đầy đủ | Tổng tiền loại cố định đổi so với gốc |
| --- | ---: | ---: | ---: | ---: |
| [Gốc](observations/original.json) | 28/32 | 6/32 | 0/32 | 0 |
| [Chỉ đổi thành ≤ 1](observations/wide.json) | 32/32 | 6/32 | 0/32 | 4 |
| [So tên cho cả khoảng](observations/named.json) | 32/32 | 6/32 | 0/32 | 12 |
| [Chỉ thêm ngoại lệ cho phần trăm đúng 1](observations/boundary.json) | 32/32 | 6/32 | 0/32 | 0 |
| [Sửa cả ánh xạ và phép tính](observations/typed.json) | 32/32 | 32/32 | 32/32 | 26 |

Khớp đầy đủ yêu cầu đúng loại trên đường truyền và ở giỏ, giá trị quy đổi,
hai giá trị hiển thị, bốn mức giảm và bốn tổng tiền. Cả bốn đường tính
đồng ý với nhau ở mọi bộ đầu vào của mỗi bản. Chúng cùng dùng logic chung
nên có thể cùng sai.

- Bản gốc giảm 2 trên giỏ 200 với cả hai loại có giá trị 1, không trần.
  `FIXED_AMOUNT` thành `DiscountTypeUnknown` rồi `UNKNOWN`. Server nhận tên
  `FIXED`. Client chờ `DiscountTypeFixedAmount`, còn Protobuf sinh `DiscountTypeFixed`.
  Các thành viên `EDiscountType` đều mang giá trị số 0. Cả so sánh `==`
  và `.Equals` được quan sát đều có thể chọn nhầm nhánh phần trăm.
- Chỉ đổi dấu so sánh làm cả hai loại giảm 200. Với phạm vi hẹp, chỉ bản
  `boundary` thỏa điều kiện chuẩn hóa cho mọi giá trị theo bước 0,01 từ
  0 đến 100 trong mô hình Z3 và cvc5. Bản này giữ lỗi cũ của loại cố định.
- Với hợp đồng mở rộng, bản `typed` cho mức giảm 200 và 1 tương ứng.
  Nó sửa cả hai đầu ánh xạ, kiểm tra tên ở Basket và trong
  `CalculateEfficientCart`. Đây là đối chứng trong bản sao, chưa phải bản
  sửa sản phẩm. Bảy vị trí điều kiện được thay trong mã nguồn, gồm cả
  một helper không có lời gọi trong luồng đã chạy.

[Discount.v](Discount.v) dùng số nguyên để tính theo 1/10.000 đơn vị tiền.
Rocq chứng minh kết quả tương đương đặc tả phân trường hợp, chứng minh
giới hạn và kiểm tra ví dụ biên. Giới hạn giả định tổng không âm, giá trị
từ 0 đến 100 và mức cố định không vượt tổng giỏ. Kernel báo không có tiên
đề. [Adapter OCaml](adapter.ml) chạy hai hàm trích xuất để đối chiếu.
Kết luận chỉ áp dụng cho mô hình đã nêu và mẫu C# đã chạy. Chưa kiểm tra
làm tròn tiền, giỏ nhiều mặt hàng hoặc đường tạo mã từ giao diện.

## Chạy lại

Chạy PowerShell từ gốc Base Harness Repo. Mỗi lần dùng thư mục đầu ra mới.
Cần Python 3.10+, Java và TLC, Lean, Z3, cvc5, Docker Linux amd64 cùng image
Rocq có sẵn theo digest trong [verify.py](verify.py). Đặt `TLA2TOOLS_JAR`,
`JAVA_EXE`, `LEAN_EXE`, `Z3_EXE`, `CVC5_EXE` theo máy nếu cần. Container
chạy ngoại tuyến. Phiên này dùng TLC 2.19, Java 25.0.3, Lean 4.36.0, Z3 5.1.0,
cvc5 1.3.4, Rocq 9.2, Stdlib 9.1.0 và OCaml 4.14.2.

```powershell
$p = 'R&D/formal-methods-skills-research/research_notes/ygz-coupons'
$work = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python -I -B -X utf8 "$p/verify.py" --captures "$p/observations" --out "$work/proof"
$LASTEXITCODE
```

Mã 1 là kết quả dự kiến ở commit này, có phản ví dụ theo hợp đồng thử nghiệm.
Mã 0 nghĩa là khớp trong phạm vi đã xét. Mã 2 nghĩa là chưa kết luận được.
Xem `summary.json`, `comparison.json`, các truy vấn SMT, vết TLC và
`rocq/audit.txt` trong thư mục kết quả.

Để lấy lại dữ liệu C#, dùng [capture.py](capture.py) với clone theo
[mock-sources](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/mock-sources/README.md) tại đúng commit, .NET SDK
và thư mục NuGet ngoại tuyến chứa các gói phụ thuộc. Đặt `$feed` thành đường
dẫn thư mục đó. Lệnh đọc Git archive, chỉ build mã trong thư mục tạm.
Dự án nhắm `net8.0`. Phiên này dùng SDK 10.0.302, runtime 10.0.10 qua
`--roll-forward Major` và Ardalis.SmartEnum 8.2.0.

```powershell
python -I -B -X utf8 "$p/capture.py" --feed $feed --out "$work/fresh"
if ($LASTEXITCODE -ne 0) { throw 'C# capture failed' }
python -I -B -X utf8 "$p/verify.py" --captures "$work/fresh" --out "$work/fresh-proof"
```
