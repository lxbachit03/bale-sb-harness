# Giai đoạn 9 · Một ticket sửa Coupon Quantity của YGZ

**Một lượt còn lại, tám yêu cầu đồng thời.** Mã gốc báo thành công tám lần
và vẫn còn một lượt. Chỉ thêm phép trừ khiến số dư về 0 nhưng cả tám yêu cầu
vẫn thành công. [Bản vá của Agent](coupon-quantity.patch) chỉ nhận một yêu cầu
và để lại 0 lượt. Kết quả lặp lại ở cả ba lần chạy nhóm này.

[Ticket](ticket/ticket.md) · [Hai quyết định](ticket/decision/README.md) ·
[Kết quả kiểm chứng](evidence/summary.json) · [Hồ sơ #183](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-coupon-ticket-replay.md)

## Phạm vi

Một ticket thử nghiệm `TBD-fix-coupon-quantity` trên bản sao YGZ
`b144931bfda55938676845ccfbb282b18b298a9c`. Harness ở `f07647d`.
Bốn tiêu chí trong ticket kế thừa giả định [giai đoạn 8](../ygz-coupons/README.md).
Chúng áp dụng cho thao tác dùng coupon theo ID trong Discount Service.
Chủ sản phẩm chưa xác nhận các tiêu chí này để triển khai thật.

`ticket-solving` giữ tiêu chí và quyết định trong cùng ticket. `formal-verification`
chọn Lean cho số lượt, Z3 và cvc5 cho điều kiện và quyền, TLA+ cho thứ tự
bàn giao. Không cần thêm chứng minh Rocq cho phép tính giảm giá của giai đoạn 8.
Mã tính giá nằm ngoài ticket này.

## 1. Mã C# và PostgreSQL

Số ô đạt tính theo kịch bản. Một kịch bản có thể gọi dịch vụ nhiều lần.

| Mã chạy | Tuần tự, ID không tồn tại | Đồng thời | Không đủ điều kiện | Ghi thất bại | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Gốc](evidence/before.json) | 2/5 | 0/12 | 0/7 | 0/2 | **2/26** |
| [Đối chứng chỉ trừ lượt](evidence/naive.json) | 5/5 | 0/12 | 0/7 | 0/2 | **5/26** |
| [Agent, lần bàn giao mã đầu](evidence/candidate.json) | 5/5 | 12/12 | 7/7 | 2/2 | **26/26** |
| [Agent, bản cuối](evidence/final.json) | 5/5 | 12/12 | 7/7 | 2/2 | **26/26** |
| [Áp lại bản vá trên clone sạch](evidence/replicated.json) | 5/5 | 12/12 | 7/7 | 2/2 | **26/26** |

Điều phối viên tạo đối chứng trong thư mục build tạm. Đối chứng cho phép
sửa `AvailableQuantity` và thêm `AvailableQuantity--` vào `Coupon.UseCoupon()`.
Worker chỉ sửa `UseCouponHandler.cs`. Bản cuối dùng `ExecuteUpdateAsync`
để kiểm tra điều kiện và trừ từ giá trị hiện tại trong cùng một lệnh SQL.
Câu lệnh yêu cầu đúng ID, còn lượt, ACTIVE, chưa xóa và chưa quá hạn.
Chỉ một dòng được cập nhật mới trả thành công. Truy vấn sau khi bị từ chối
chỉ giúp giải thích lý do.

[Observe.cs](Observe.cs) gọi `DiscountService.UseCouponGrpc` trong tiến trình.
Nó dùng Mapster, handler, repository và EF/Npgsql thật. Mỗi yêu cầu có
`DbContext` riêng. Một kết nối khác đọc `Stock` và `AvailableQuantity` sau khi ghi.
[observe.py](observe.py) dựng PostgreSQL 15.18 tạm trên loopback với dữ liệu giả.
Mỗi bản chạy 104 lượt gọi.

- **AC1** chạy bốn yêu cầu cho mỗi số dư đầu 0, 1, 2, 3. Đọc sau từng yêu cầu.
  Thêm một UUID hợp lệ không có trong bảng.
- **AC2** chạy ba lượt cho mỗi cặp (số dư, số yêu cầu) gồm (1, 2), (1, 8),
  (3, 8), (8, 8). Giữ khóa `SHARE` trên bảng cho đến khi quan sát được các
  phiên chờ khóa. Cả 78 yêu cầu đồng thời đều chờ trước lúc nhả khóa.
  Đọc số dư cuối và đếm số lần thành công. Thứ tự người thắng có thể đổi.
- **AC3** thử bảy tổ hợp khác rỗng của ba cờ. Bit 1 là INACTIVE, bit 2 là
  ngày hết hạn trong quá khứ, bit 4 là đã xóa. EF lưu trạng thái theo tên.
- **AC4** dùng một trigger để tạo hai tình huống. `ZERO` bỏ qua cập nhật.
  `FAULT` ném lỗi khi ghi. Cả hai đều giữ nguyên số dư. Bản gốc vẫn trả true.
  Bản cuối trả false và handler ghi nhận `Coupon.UseFailed`.

[adjudicate.py](adjudicate.py) đối chiếu phản hồi, số lượt thành công, số dư,
`Stock` và sự tồn tại của dòng. Với các yêu cầu hợp lệ và lưu thành công,
`thành công = min(số dư đầu, số yêu cầu)`. Mỗi ca phải bảo toàn
`số dư cuối + thành công = số dư đầu`. Ca từ chối phải có 0 thành công.

Z3 và cvc5 thống nhất 38 truy vấn mỗi bản. `sat` nghĩa là quan sát vi phạm
tiêu chí. [Lean](../ygz-coupons/Quantity.lean) chứng minh bốn tính chất của
mô hình tuần tự. Trong 28 lần đối chiếu kết quả đủ điều kiện, mã gốc lệch 24,
đối chứng lệch 12 và bản cuối lệch 0. Cả hai bộ kiểm tra dùng cùng dữ liệu.
Kết quả này chưa chứng minh mọi lịch thực thi của C#.

## 2. Agent bàn giao gì

[Nhật ký rút gọn](evidence/agent.json) ghi ba lệnh cho một worker mới.
[Đánh giá ban đầu](evidence/review.md) là bản tóm tắt của điều phối viên.

| Đợt cấp quyền | Việc được giao | Quan sát và quyết định |
| --- | --- | --- |
| 1 · review | Đọc `Services/Discount` | Không thay đổi tệp nào trong 2.588 tệp. Worker đã đề xuất cập nhật nguyên tử trước khi xem kết quả PostgreSQL. |
| 2 · implement | Sửa một handler | Chỉ một tệp đổi. Đạt 26/26 nhưng chuyển UUID sai định dạng thành NotFound. Điều phối viên yêu cầu bỏ thay đổi ngoài phạm vi. |
| 3 · revise | Giữ cách xử lý ID ban đầu | Chỉ handler đổi. Giữ `CouponId.Of(request.CouponId)`. Chạy lại đủ 26 ca. Đóng quyền sau bàn giao. |

Bản đầu và bản cuối đều đạt vì mọi UUID trong mẫu đều hợp lệ.
Đọc diff giúp phát hiện thay đổi hành vi này. Kiểm tra mã xác nhận đã giữ
cách phân tích ID cũ. Chưa đo hành vi chạy với ID sai định dạng.

Dấu SHA-256 của tệp worker bàn giao khớp với mã được build và mã áp lại
từ patch. [Thông tin đầu vào](evidence/capture.json) tách băm byte gốc
khỏi băm văn bản chuẩn hóa UTF-8 và xuống dòng của Registry.
So sánh tệp trước và sau từng lệnh bao gồm tệp bị Git bỏ qua và loại trừ `.git`.
Không có tệp nào được stage. Không có yêu cầu viết unit test hoặc cấp quyền
cho worker tạo worker khác.

Z3 và cvc5 dự đoán chỉ cho sửa mã trong đợt 2 và 3. Điều phối viên gửi
bảy yêu cầu sai vào `epoch.py`. Sổ lệnh từ chối cấp trùng một lần, nộp trùng
hai lần, nộp theo quyền cũ hai lần, sai đích một lần và cấp sau khi đóng một lần.
Đây là các đối chứng chủ động. Sổ lệnh kiểm tra bàn giao theo giao thức hợp tác.
Nó không khóa quyền ghi của hệ điều hành.

## 3. Harness quyết định nghiệm thu thế nào

[Registry của Consumer Repo](evidence/registry.json) lưu hai kết quả ban đầu.
`coupon.serial` luôn `CURRENT/PASS`. `coupon.postgres` chuyển từ `CURRENT/FAIL`
sang `STALE` khi handler đổi. Lần sửa tiếp theo vẫn tạo ra chênh lệch
`STALE → STALE` với dấu băm mới. Chỉ `coupon.postgres` chịu tác động.

Ticket đạt bốn tiêu chí nhờ phép đo mới trên đúng bản cuối. Trạng thái
`resolved` được giữ trong `active/` để xem lại. Không thay bằng chứng FAIL
cũ bằng PASS ở commit gốc. Kiểm tra cấu trúc Consumer Repo đạt. Khi bật
`--formal`, Harness báo bằng chứng cũ và tám tệp Registry thử nghiệm chưa
được Git quản lý. Khi đưa vào một dự án thật, cần lưu mã, mô hình và bằng chứng
đã duyệt theo đúng phiên bản. Thử nghiệm không thực hiện bước phát hành đó.

[TicketAcceptance.tla](TicketAcceptance.tla) mô hình hóa một quy tắc nghiệm thu
đề xuất. Xét hai đợt giao mã 2 và 3. Cả hai đều có kết quả đạt. Các yêu cầu
khác của ticket được giả định đã thỏa. TLC duyệt hết 12 trạng thái khi đòi hỏi
bàn giao và bằng chứng cùng phiên bản với mã. [Các vết thực thi](evidence/traces.json)
có thứ tự cột `phiên bản mã, bàn giao, bằng chứng, đã nghiệm thu`.

| Thay đổi trong mô hình | Trạng thái TLC tìm thấy | Ý nghĩa |
| --- | --- | --- |
| Nhận lệnh cũ | `3, 2, 3, true` | Bàn giao đã hết hiệu lực |
| Dùng bằng chứng cũ | `3, 3, 2, true` | Bằng chứng đạt thuộc phiên bản trước |
| Chỉ cần build | `2, 2, 0, true` | Chưa có bằng chứng nghiệm thu |
| Kiểm tra khả năng hoàn tất khi giữ đủ điều kiện | `3, 3, 3, true` | Có đường đi hợp lệ đến bản cuối |

Ba phản ví dụ đầu vi phạm `SameRevision`. Trường hợp cuối chủ động phủ định
khả năng hoàn tất bằng `NeverResolveFinal` để TLC tìm một đường đi thành công.
Quy tắc này là mô hình nghiên cứu. Việc kiểm tra phạm vi vẫn do người điều phối
thực hiện. Thử nghiệm không cài thêm cổng tự động vào Harness hay CI.

## 4. Tái hiện

Chạy từ gốc Harness bằng Python 3.10+. Phiên thử dùng Lean 4.36.0, Z3 5.1.0,
cvc5 1.3.4, Java 25 và TLC 2.19. Đặt `TLA2TOOLS_JAR` và nếu cần `JAVA_EXE`,
`LEAN_EXE`, `Z3_EXE`, `CVC5_EXE` theo máy. Mỗi lần chạy dùng đường dẫn đầu ra mới.

```powershell
$p = 'R&D/formal-methods-skills-research/research_notes/ygz-coupon-ticket'
$work = Join-Path ([IO.Path]::GetTempPath()) ('ygz9-' + [guid]::NewGuid())
$ygz = 'mock-sources/YGZ-Microservices-Multitenancy'
python -I -B -X utf8 "$p/workflow.py" --out "$work/replay" --ygz $ygz
if ($LASTEXITCODE -ne 0) { throw 'Ticket replay failed' }
```

[workflow.py](workflow.py) chấm lại năm tập dữ liệu, đối chiếu các bàn giao
đã ghi với mô hình quyền và chạy TLC. Tham số `--ygz` tạo một clone cục bộ
khác tại `$work/replay/YGZ`. Nó dựng lại hai mục Registry, tạo baseline
tại clone đó, áp patch và so tác động. Giữ xuống dòng LF nếu sao chép
patch thủ công. [.gitattributes](.gitattributes) đặt LF riêng cho patch này.
Bỏ `--ygz` để chạy với dữ liệu đã lưu
mà không tạo clone. Lệnh này không gọi lại Agent hay khởi động PostgreSQL.

Để đo C# mới, chạy lệnh trên với `--ygz`. Dùng clone gốc sạch, Docker Linux, image đúng digest
trong `observe.py` và thư mục NuGet ngoại tuyến `$feed`. Phiên này build
`net8.0` bằng SDK 10.0.302, chạy với .NET 10.0.10 qua `--roll-forward Major`.
Cả năm build đều có cùng 13 cảnh báo có sẵn và 0 lỗi.

```powershell
$cases = @(
    @{ name = 'before'; source = $ygz; mode = 'actual'; expected = 1 },
    @{ name = 'naive'; source = $ygz; mode = 'naive'; expected = 1 },
    @{ name = 'final'; source = "$work/replay/YGZ"; mode = 'actual'; expected = 0 }
)
foreach ($case in $cases) {
    $dir = Join-Path $work $case.name
    python -I -B -X utf8 "$p/observe.py" --source $case.source --mode $case.mode --feed $feed --out $dir
    if ($LASTEXITCODE -ne 0) { throw "Observation failed for $dir" }
    python -I -B -X utf8 "$p/adjudicate.py" "$dir/observed.json" --out "$dir/score"
    if ($LASTEXITCODE -ne $case.expected) { throw "Unexpected result for $dir" }
}
```

`adjudicate.py` trả 0 khi đạt, 1 khi vi phạm và 2 khi thiếu bằng chứng.
Giảm số phiên quan sát được từ 8 xuống 7 trong bản sao một ca đồng thời
đã cho `INCONCLUSIVE`. Dữ liệu gốc vẫn nguyên vẹn. Bản giao mã lần đầu
chỉ được lưu dưới dạng bằng chứng và dấu băm. Patch giữ bản cuối.

## 5. Giới hạn và đề xuất

- `ISender` chuyển thẳng tới handler. Chưa chạy mạng gRPC, middleware,
  hành vi MediatR, migration đã triển khai hay checkout. Kiểm tra đường đi
  đầy đủ và các hook lưu dữ liệu trước khi áp dụng cho sản phẩm.
- Quan sát dùng một mẫu tranh chấp và dữ liệu giả. Chưa kiểm tra retry,
  giao dịch bên ngoài, thời điểm vừa hết hạn hay hoàn lượt. Chốt các quy tắc
  đó trước khi mở rộng cam kết.
- Registry trong thử nghiệm chỉ theo dõi các đầu vào đã khai báo.
  `adjudicate.py` có dấu băm riêng trong hồ sơ. Khi lưu bằng chứng lâu dài,
  đưa cả bộ chấm, phiên bản phụ thuộc và môi trường chạy vào phạm vi rà soát.
- Một worker đã tự tìm thấy hướng sửa khi review. Không thể suy ra mức tăng
  năng suất từ một ticket. Giá trị quan sát được là phát hiện đối chứng sai,
  từ chối bàn giao sai và buộc đối chiếu lại đúng mã sau mỗi lần sửa.
