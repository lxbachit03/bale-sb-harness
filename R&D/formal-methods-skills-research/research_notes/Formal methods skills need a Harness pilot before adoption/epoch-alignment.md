# Permission Epoch khi một worker còn lệnh cũ

**Một worker có thể nhận B ở epoch 2 trong lúc A ở epoch 1 vẫn chưa có kết quả.**
Trong cùng một task, chỉ lệnh chưa có kết quả của **cùng worker và cùng epoch**
chặn lần giao tiếp theo. Nộp A sau khi cấp lại quyền không làm thay đổi B.

Ở `891c479`, TLA+ chỉ lưu một lệnh cho mỗi worker. Sau khi thu hồi và
cấp lại quyền, mô hình buộc worker thử nộp A trước khi có thể nhận B.
[Python](../../../../.agents/skills/tla-workflows/scripts/epoch.py) và
[Rocq](rocq-pilot/Implementation.v) đều cho giao B ngay. Thử nghiệm giữ
hành vi này theo [hướng dẫn giao lệnh](../../../../.agents/skills/tla-workflows/references/worker-orders.md).
[Hồ sơ #174](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-permission-epoch-alignment.md)
ghi cách tái hiện sai khác và các đối chứng.

## Hai chuỗi cùng kiểm tra

Một task, một worker, cùng hành động và đích. Giao A ở epoch 1, giữ A
chưa trả lời. Cấp lại cùng quyền, có hoặc không có bước thu hồi trước đó.
Cả hai chuỗi đều tăng epoch lên 2.

| Thao tác sau khi cấp lại | Kết quả quan sát tại SQLite | Bằng chứng đối chiếu |
| --- | --- | --- |
| Giao B cho cùng worker | Thành công. A và B đều chưa có kết quả. | Cả bốn mô hình |
| Thử giao thêm khi B còn chờ | Từ chối với `already_issued`. | Cả bốn, TLA+ kiểm tra hành động bị vô hiệu |
| Nộp A với epoch 1 | Từ chối với `stale_epoch`. A và B giữ nguyên. | Cả bốn mô hình |
| Đổi epoch khai báo của A thành 2 | Từ chối với `stale_epoch`. Epoch lưu của A vẫn là 1. | Z3, Lean, Rocq |
| Nộp B | Thành công. Chỉ B có kết quả. | Cả bốn mô hình |
| Nộp lại B | Từ chối với `already_submitted`. | Z3, Lean, Rocq |
| Giao lệnh mới ở epoch 2 | Thành công với ID mới. A vẫn chưa có kết quả. | Cả bốn mô hình |

Tên lý do từ chối thuộc về Python. Các mô hình so sánh quyết định.
Rocq còn đối chiếu toàn bộ trạng thái lưu sau mỗi bước.

## Phạm vi bằng chứng

- **TLA+** dùng [WorkerAuthority](../../../../.agents/skills/tla-workflows/assets/WorkerAuthority.tla).
  `jobs` giữ các lệnh chưa có kết quả. `live` theo dõi riêng lệnh đã giao
  từ lần cấp quyền hiện tại. `IssueMatchesHistory` kiểm tra cả quyền giao
  lẫn việc chặn giao trùng. Với 2 worker, 2 đích và tối đa 2 lần cấp,
  TLC duyệt 30.487 trạng thái khác nhau. [EpochRegrant](EpochRegrant.tla)
  giới hạn thứ tự thao tác của hai chuỗi trên, có 19 trạng thái. Mô hình
  dùng cùng bộ trường cho hai ID kế tiếp trong một epoch. Nó bỏ qua yêu cầu
  giả epoch và việc nộp lại ID đã hoàn tất.
- **Z3 và cvc5** dùng [mô hình riêng](epoch-guards.json) cho cấp lệnh và
  kiểm tra hoặc nộp lệnh. `current_pending` và `older_pending` xét đúng
  worker. Chỉ biến thứ nhất chặn cấp lệnh. `known_order` xác nhận có ID.
  `fields_match` đối chiếu task, worker, hành động và đích. `stored_current`
  so sánh epoch lưu với quyền hiện tại. `claim_matches` so sánh epoch khai
  báo với epoch lưu. `unanswered` cho biết kết quả còn trống. Không có
  xung đột hoặc trường hợp thiếu quyết định trong hai phép kiểm tra này.
  Các biến Boolean có thể mô tả tổ hợp không đạt tới được trong lịch sử thật.
- **Lean** chứng minh [L08–L10](PermissionEpoch.lean) cho danh sách lệnh
  bất kỳ. L08 giả định task chưa đóng và không có lệnh mang epoch tương lai.
  L09 chặn lệnh trùng, L10 bỏ qua dòng đã hoàn tất. L03 vẫn loại bỏ A
  qua mọi chuỗi hữu hạn thay đổi quyền sau thu hồi và cấp lại.
- **Rocq** chứng minh [R09 và R10](rocq-pilot/Proofs.v) cho thuật toán cấp
  lệnh với [đặc tả độc lập](rocq-pilot/Specification.v). R10 có cùng giả
  định với L08 và yêu cầu ID mới. [Bản trích xuất OCaml](rocq-pilot/README.md)
  khớp 4.449 bước của 103 chuỗi với SQLite. Có 2.929 lần thành công và
  1.520 lần từ chối.

[Trình đối chiếu](compare-epochs.py) lấy trạng thái **trước** mỗi thao tác
từ nhật ký đã khớp giữa Rocq và SQLite. Nó nhóm đầu vào giống nhau, chạy
mô hình rồi so sánh từng quyết định. Trong 4.449 bước có 1.012 lần cấp
lệnh, 504 lần kiểm tra và 1.921 lần nộp. 1.012 bước còn lại thay đổi quyền.
Z3 và cvc5 khớp 3.437 quyết định với 14 đầu vào Boolean riêng biệt.
Lean khớp 3.359 quyết định với 567 đầu vào riêng biệt. Có 78 lần không
tìm thấy ID nên không có dòng để đưa vào Lean.

## Chạy lại trên Windows

1. Chạy [hướng dẫn Rocq](rocq-pilot/README.md) để tạo `$stage` và
   `matches.jsonl` mới. Dùng Python 3.10 trở lên cho bước đối chiếu.
2. Trong cùng cửa sổ PowerShell, chuyển từ `rocq-pilot` lên thư mục chứa
   tài liệu này. Đặt `$java` và `$jar` thành đường dẫn Java và TLC. Đặt
   `LEAN_EXE`, `Z3_EXE`, `CVC5_EXE` trong môi trường của phiên. Lần chạy
   này dùng Java 25.0.3, TLC 2.19, Lean 4.36.0, Z3 5.1.0 và cvc5 1.3.4.

```powershell
$skills = '../../../../.agents/skills'
$assets = "$skills/tla-workflows/assets"
$tlc = "$skills/tla-workflows/scripts/tlc.py"
python -I $tlc --java $java --jar $jar --spec "$assets/WorkerAuthority.tla" --cfg "$assets/WorkerAuthority.cfg"
python -I $tlc --java $java --jar $jar --module "$assets/WorkerAuthority.tla" --spec EpochRegrant.tla --cfg EpochRegrant.cfg
python -I "$skills/z3-constraints/scripts/check.py" --model epoch-guards.json
$names = 'epochBound L01_grantGrows L02_stale L03_regrant L04_once L05_worker L06_closed L07_fresh L08_reissue L09_duplicate L10_completed'.Split(' ')
$targets = $names | ForEach-Object { "PermissionEpoch.$_" }
python -I -X utf8 "$skills/lean-proofs/scripts/audit.py" PermissionEpoch.lean @targets
python -I -X utf8 compare-epochs.py "$($stage.FullName)/matches.jsonl"
```

3. Kiểm tra hai đối chứng bên dưới. Cả hai phải trả mã 1. TLC phải
   báo `RegrantNeedsNewOrder`. Z3 phải tìm được cả `hit_slot_available`
   và `hit_proposal` khi quyền còn hiệu lực và chỉ A đang chờ.

```powershell
python -I $tlc --java $java --jar $jar --spec "$assets/WorkerAuthority.tla" --cfg "$assets/scope-only.cfg"
python -I "$skills/z3-constraints/scripts/check.py" --model epoch-guards.json --action issue_order --deny older_pending --when active older_pending '!current_pending'
```

Phạm vi gồm các thao tác tuần tự của một task và ID mới khi cấp lệnh.
TLC kiểm tra hai chuỗi qua các hành động tương ứng trong đặc tả.
Z3 và Lean đọc dữ liệu từ nhật ký qua trình đối chiếu. Chưa có chứng
minh tương đương toàn bộ bốn mô hình, tính đúng đắn của Python hoặc
SQLite, xử lý đồng thời, xác thực worker hay tác động ngoài sổ lệnh.
