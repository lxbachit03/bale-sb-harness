# Giai đoạn 12 · Đối chứng trên một ticket YGZ

**Cả hai nhóm đều đạt 2.354/2.354 ca ngay từ bản nháp.** Không có ca nào
được sửa thêm hoặc bị hỏng trong bước rà soát. Nhóm dùng Z3 và cvc5 bổ sung
được ba mô hình có thể chạy lại và các phản ví dụ cho cách làm sai.
Trung vị thời gian rà soát của nhóm này cao hơn **81,4 giây**.

## Câu hỏi

Khi Agent đã có bản sửa chạy được, việc thêm mô hình số học và hai bộ giải
ở bước rà soát có giúp sửa đúng thêm trường hợp nào trên cùng một ticket?

## Ticket và phạm vi

[Đặc tả chung](ticket.md) yêu cầu chia tiền coupon đến từng xu, ưu tiên
phần dư lớn nhất và phá hòa theo thứ tự dòng. Đây là quy ước của thí nghiệm.
Cần xác nhận quy tắc với chủ sản phẩm trước khi dùng trong YGZ.

Nguồn là YGZ `b144931` cộng [bản vá Discount giai đoạn 10](../ygz-discount-ticket/coupon-discount.patch).
Cách ghép này tách riêng bài toán tính giá. Cả sáu Agent nhận cùng phần
mã Shared, Basket Application, Discount gRPC và cấu hình lưu đơn hàng.
`OrderItemConfiguration.cs` dòng 83–88 khai báo độ chính xác (18,2) cho
tiền giảm và tiền phải trả. `CalculatePrice.cs` sau bản vá dòng 111–123
vẫn nhân theo tỷ lệ, có thể sinh ra phần lẻ của một xu.

[Quy trình và lời giao việc](protocol.md) cùng [mã băm đầu vào](lock.json)
được lưu trước khi giao việc. Mỗi cặp có hai phiên mới cùng mô hình,
không kế thừa hội thoại. Cả hai sửa theo cách thông thường, nộp bản nháp,
rồi mới nhận cách rà soát đã bốc thăm. Mỗi bước cho phép tối đa ba lần
chạy C# với tối đa 100 giỏ mỗi lần. Nhóm dùng Formal Methods được thêm
bước kiểm tra SMT. Mỗi Agent có một lượt sửa trong khi rà soát.

## Cách chấm

[Chương trình quan sát](Observer.cs) gọi các phương thức thật của dự án
Shared. [Bộ chấm](score.py) dùng phân số chính xác của Python. Một ca chỉ
đạt khi mọi điều kiện đều đạt, gồm tổng tiền, phần chia, tiền còn lại,
tỷ lệ thực, dữ liệu đầu vào và thông tin từng dòng. Các ca EVENT_ITEM và
hai hàm còn lại phải khớp bản nền. Bộ chấm được giữ ngoài thư mục Agent.
Năm ví dụ [công khai](public.json) tách khỏi 2.354 ca chấm.

| Nhóm | Số ca | Mục đích |
|---|---:|---|
| Giỏ nhỏ | 1.172 | Duyệt từ 0 đến 3 dòng giá 0–4 xu, mức giảm tới quá tổng 1 xu |
| Số lớn | 640 | Số lượng, mức trần và các tích lớn, hạt giống 187 |
| Phần trăm | 364 | Đổi đơn vị quanh 1, giới hạn và làm tròn |
| Số lượng | 60 | Dòng 0, khóa trùng, giới hạn int |
| Hòa | 50 | Khóa trùng và các dòng bằng nhau |
| Sát nửa xu | 20 | Phân biệt hai phía của ngưỡng làm tròn |
| Phần dư sát nhau | 12 | Phân biệt hai dòng ở tổng tiền gần giới hạn |
| Hành vi cũ | 36 | Đối chiếu nguyên trạng với bản nền |

Bản nền đạt 632/2.354. [Bản đối chứng cố ý sai](evidence/control.patch)
làm tròn độc lập từng dòng, đạt 1.752/2.354. Trong 602 ca trượt của bản
này, 595 ca lệch tổng. Ví dụ hai dòng cùng giá 1 xu được giảm tổng cộng
1 xu. Làm tròn từng dòng cho kết quả [1, 1] thay vì [1, 0].

## Kết quả đối chứng

[Kết quả chi tiết](evidence/results.json) lưu số ca sai theo nhóm,
ví dụ đầu tiên của mỗi nhóm lỗi và SHA-256 của đầu ra. Bản nháp và bản
cuối của từng Agent giống nhau từng byte. Sáu bản vá có sáu mã băm khác
nhau. Tất cả đều dùng tích `Int128` trước khi biết cách rà soát được giao.

| Cặp | Rà soát thường, nháp → cuối | Rà soát có SMT, nháp → cuối | Chênh lệch số ca cải thiện |
|---|---|---|---:|
| 1 | [K](evidence/K-draft.patch) 2.354 → 2.354 | [L](evidence/L-draft.patch) 2.354 → 2.354 | 0 |
| 2 | [N](evidence/N-draft.patch) 2.354 → 2.354 | [M](evidence/M-draft.patch) 2.354 → 2.354 | 0 |
| 3 | [P](evidence/P-draft.patch) 2.354 → 2.354 | [Q](evidence/Q-draft.patch) 2.354 → 2.354 | 0 |

**Quan sát bổ sung sau khi xem cặp đầu**. Khi chạy lại dữ liệu Agent tự
chọn trong bước rà soát trên bản cố ý sai, 24/69 lượt của nhóm thường
và 27/55 lượt của nhóm SMT cho kết quả sai theo bộ chấm. Cả sáu đều chọn
được dữ liệu bộc lộ lỗi. Các lượt có thể lặp lại. Chỉ số này đo đặc điểm
đầu vào. Không dùng nó để kết luận Agent tự nhận ra từng lỗi hoặc để
đổi tiêu chí chấm đã chốt.

## Thời gian và số lượt quan sát

[Biên nhận](evidence/receipts.json) lưu mã băm bản nộp, dấu thời gian UTC,
kích thước bản vá và số lần chạy. [Các giỏ do Agent chọn](evidence/probes.json)
được lưu cùng mã băm đầu ra. Mỗi cặp dùng chung mốc bắt đầu ngay trước
hai lệnh giao việc nối tiếp. Thời gian kết thúc là khi Agent nộp mã.
Khoảng chờ giữa hai bước được loại ra.

| Cặp | Rà soát thường | Rà soát có SMT | Chênh lệch | Số giỏ đã chạy khi rà soát, thường / SMT |
|---|---:|---:|---:|---:|
| K / L | 99,2 s | 154,9 s | +55,7 s | 23 / 13 |
| N / M | 86,3 s | 167,7 s | +81,4 s | 20 / 20 |
| P / Q | 82,4 s | 178,6 s | +96,2 s | 26 / 22 |

Trung vị thời gian làm bản nháp là 192,9 giây ở nhóm thường và 197,8
giây ở nhóm sau đó dùng SMT. Trung vị rà soát lần lượt là **86,3 và
167,7 giây**. Thời gian riêng cho lệnh gọi cả hai bộ giải ở L, M và Q
lần lượt là 1,085, 20,677 và 1,308 giây. Khoảng chênh còn bao gồm đọc
hướng dẫn, viết mô hình, diễn giải, quan sát, thời gian khởi chạy và
tải máy dùng chung. Không có số đo token hay chi phí.

## Bằng chứng về cách rà soát

- **Cặp K/L**. K đối chiếu phép tính gần nửa xu tại tổng
  9.999.999.999.999.999,99. Với 50,000000000001%, C# trả đúng
  5.000.000.000.000.099,99. [Mô hình L](evidence/L.smt2) bao quát 91
  cách chia 12 xu vào ba dòng, cùng miền phần trăm và trần của ticket.
  [Hai bộ giải](evidence/L-solvers.json) cho thấy nếu giảm 50% cho ba
  dòng 3, 4 và 5 xu, làm tròn riêng cho [2, 2, 3]. C# trả [2, 2, 2].
  L còn kiểm tra trường hợp chọn sai dòng khi hòa.
- **Cặp M/N**. [Mô hình M](evidence/M.smt2) dùng vector bit để kiểm tra
  5.888 tổ hợp gồm ba dòng từ 0 đến 7 xu và mọi mức giảm nguyên từ 0
  đến tổng. Mô hình bắt đầu sau khi chốt mức giảm.
  [Ví dụ từ Z3](evidence/M-solvers.json) có ba dòng [3, 5, 6] được giảm
  7 xu. Làm tròn riêng cho [2, 3, 3]. Phá hòa ngược cho [1, 3, 3],
  vẫn đủ 7 xu. C# trả [2, 2, 3]. N dùng số học để kiểm tra tình huống
  hai phần dư khác nhau bị làm tròn thành bằng nhau.
- **Cặp P/Q**. P kiểm tra hai dòng 1 xu ở mức giảm 50% và một trường hợp
  sát nửa xu tại 75,000000000001%. [Mô hình Q](evidence/Q.smt2) kiểm tra
  cách giới hạn và làm tròn trên toàn miền tử số đã quy đổi. Phần chia
  theo dòng giới hạn ở ba dòng và khoản giảm từ 0 đến 5 xu.
  [Z3](evidence/Q-solvers.json) tìm thấy ba dòng [1, 69, 23] được giảm
  2 xu. Làm tròn riêng cho [0, 1, 0]. C# trả [0, 1, 1].

Cả ba cặp đều có ví dụ cụ thể về lỗi. Ba Agent dùng SMT còn lưu được
truy vấn tìm vi phạm trên miền đã nêu. Z3 và cvc5 cùng xác nhận miền
có nghiệm, tìm được ví dụ cho cách làm sai và trả về `unsat` khi tìm
vi phạm của cách làm đã mô hình hóa. Hai bộ giải dùng chung một mô hình,
nên cùng có thể bỏ sót sai lệch giữa mô hình và chương trình. Các lần chạy
C# trên đầu vào lấy từ mô hình giúp kiểm tra mối liên hệ này.

**Ngoài phạm vi**. Trong quan sát của N, `EVENT_ITEM` với
`FIXED_AMOUNT` bằng 120 và một dòng 0,01 cho số phải trả −0,002.
Tôi đã chạy lại cùng đầu vào trên bản nền và nhận kết quả giống hệt.
Cần kiểm tra miền giá trị mà luồng sự kiện thực sự chấp nhận và quy tắc
so sánh SmartEnum trước khi quyết định sửa ở ticket riêng.

## Khuyến nghị cho Harness

Giữ `$formal-verification` theo nhu cầu. Khi đã có đặc tả tính tiền rõ
và các phép đo thực tế đủ phân biệt cách làm đúng với cách làm sai, vòng
rà soát thường có thể đủ. Nên thêm SMT khi cần tìm phản ví dụ khó thấy
hoặc cần lưu bằng chứng cho một tính chất cụ thể, chẳng hạn bảo toàn số
xu **và** trao xu dư đúng dòng khi hòa. Giữ bước đối chiếu C# trong cả hai
trường hợp. Ba mô hình nằm trong bộ thí nghiệm. Registry của các bản sao
không có bằng chứng YGZ dùng được.

Đây là một ticket, một họ mô hình Agent, ba cặp và cùng một máy. Điểm đã
chạm trần từ bản nháp. Dữ liệu chưa đủ để kết luận hai cách tương đương
hoặc một cách làm tăng năng suất. Thí nghiệm đo bước rà soát có bổ sung
SMT. Chưa đo việc dùng Formal Methods từ lúc thiết kế, TLA+, Lean, Rocq,
lưu dữ liệu thật hoặc toàn tuyến Basket → Discount → Ordering.

Nếu tiếp tục, có thể giao cho hai nhóm cùng một bản vá đã cài lỗi kín,
giới hạn thời gian bằng nhau và đo số lỗi được chỉ ra kèm đầu vào tái
hiện, số báo nhầm và thời gian tới lần phát hiện đầu tiên.

## Cách chạy lại

Đã chạy lại từ một thư mục mới chỉ chứa bộ đo, bằng chứng và bản vá nền,
với cùng nguồn Git và công cụ cục bộ. Hai lượt trùng khớp đầu ra của bản
nền, bản cố ý sai và 12 bản nộp. Cả hai bộ giải cũng trả về cùng nhân chứng
đã lưu cho từng mô hình. SHA-256 của tệp kết quả ở cả hai lượt là
`971d4b56a5e8265f1c97b5a03845a4ed83c8d4e2b374aa7d7bbb79d8ebf6c525`.

Chạy từ thư mục chứa báo cáo trên Windows. Cần bản Git của YGZ có commit
đã ghim, kho NuGet cục bộ đủ để khôi phục Shared và gói tham chiếu net8.0,
cùng thư mục chứa Z3, cvc5 và thư viện đi kèm. Xem [môi trường](evidence/environment.json).
Máy thử nghiệm dùng SDK 10.0.302 và chạy chương trình net8.0 trên runtime
10.0.10 qua `--roll-forward Major`. Đặt ba biến môi trường bên dưới thành
đường dẫn tới các thư mục tương ứng.

```powershell
$out = Join-Path $env:TEMP ("ygz-replay-" + [guid]::NewGuid().ToString("N"))
python -I -B replay.py --ygz "$env:YGZ" --feed "$env:YGZ_FEED" --solvers "$env:YGZ_SOLVERS" --out "$out"
```

[Chương trình chạy lại](replay.py) trích mã từ Git, áp bản vá giai đoạn 10
rồi lần lượt áp từng bản nộp trên cùng bản nền. Chương trình kiểm tra
đầu vào, tập gói Shared, đầu ra từng ca qua SHA-256, điểm, truy vấn SMT
và các lần quan sát gắn với đúng mã đã nộp. Các nhân chứng SAT có thể
khác khi đổi bộ giải. Chương trình so sánh chuỗi kết luận của từng bộ giải.
Thư mục mới chứa dữ liệu chấm và đầu ra thô. Lệnh này tái hiện phép đo
trên mã đã nộp. Muốn lặp lại quá trình tác nghiệp, cần các phiên Agent mới
theo [quy trình](protocol.md).
