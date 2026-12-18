# Tài liệu bale-sb-harness

Repo này chứa công cụ cho Second Brain. Vault Obsidian là submodule riêng tư tại `harness-vault/`. Xem [hướng dẫn lấy bản đầu tiên](../README.md#dùng-trên-máy-mới). Các ghi chú và cấu hình Obsidian được lưu trong repo riêng. Bản sao lưu trong `.local/` chỉ nằm trên máy.

## Bản đồ tài liệu

Bắt đầu từ [INDEX](INDEX.md) và chỉ mở tài liệu liên quan. [PERSONA](PERSONA.md) quy định cách giao tiếp. [Từ điển](UBIQUITOUS-LANGUAGES.md) thống nhất tên gọi.

| Khu vực | Nội dung |
| --- | --- |
| [harness-constraints](harness-constraints/README.md) | Phạm vi thao tác, quyền và cách kiểm tra |
| [templates](templates/README.md) | Mẫu nghiên cứu, kế hoạch, quyết định, quy tắc và cải tiến |
| [R&D](../R&D/README.md) | Thử nghiệm có thể công khai bằng dữ liệu giả lập |
| [harness-improvements](../harness-improvements/README.md) | Thay đổi đã kiểm chứng và cách hoàn tác |
| [.agents](../.agents/README.md) | Skill dùng chung |
| [.claude/skills](../.claude/skills/) | Các skill của Claude dùng chung hướng dẫn với Codex |

Ghi chú nghiên cứu cá nhân vẫn nằm trong Vault riêng tư. Chỉ lưu ở repo cha nội dung phù hợp để công khai.

## Thành phần

| Thành phần | Vai trò |
| --- | --- |
| [brain.py](../harness-vault/09%20-%20System/brain.py) | Tìm kiếm, xác định nguồn theo kỳ, tạo nhật ký, cập nhật phần tổng hợp và kiểm tra liên kết |
| [test_brain.py](../tests/test_brain.py) | Tạo Vault tạm để thử thao tác đọc và ghi |
| [AGENTS.md](../AGENTS.md) | Hướng dẫn Codex lựa chọn quy trình và bảo vệ dữ liệu cá nhân |
| [README.md](../README.md) | Ví dụ câu lệnh và hướng dẫn sử dụng hằng ngày |

## Luồng xử lý

1. Khi người dùng gọi một quy trình, `context` liệt kê các ghi chú liên quan trong Vault theo giờ Việt Nam.
2. Codex đọc các nguồn cần thiết, bổ sung dữ liệu từ dịch vụ được phép khi có yêu cầu và tổng hợp kèm liên kết.
3. `record` cập nhật phần tổng hợp trong nhật ký. Nếu người dùng đã sửa nội dung trong vùng đó, công cụ dừng để đối chiếu. Quy trình Inbox xử lý từng ghi chú riêng.

## Chọn công cụ theo nhu cầu

Lọc tại nguồn và chuyển cho model phần cần để quyết định. Khi cần số lượng, đếm trước rồi trả tổng. Khi cần kết luận, giữ đường dẫn, số dòng và đọc thêm nếu đoạn trích chưa đủ. Dùng `context <mã> --guide` để lấy một quy trình cùng danh sách nguồn. Khi đọc Gmail, Calendar hoặc GitHub, giới hạn truy vấn theo thời gian, gom dữ liệu trùng và chỉ mở chi tiết các mục liên quan. Với yêu cầu thống kê toàn bộ, duyệt đủ các trang trước khi báo tổng.

| Nhu cầu | Lựa chọn đầu tiên |
| --- | --- |
| Đọc, tìm, ghi hoặc kiểm tra Markdown | Tệp cục bộ hoặc `brain.py`. Dùng `--brief` với `find`, `check`, `gaps`. |
| Biết trang nào đang mở, chạy lệnh trong ứng dụng | Obsidian CLI khi cần trạng thái trực tiếp |
| Tích hợp một dịch vụ qua HTTP | REST API |
| Cho nhiều ứng dụng AI dùng chung công cụ | MCP |
| Trao đổi sự kiện hai chiều liên tục | WebSocket nếu cách đơn giản hơn không đáp ứng |

Đây là quy tắc lựa chọn khi làm việc với Codex. `brain.py` không tự cài đặt hay bật dịch vụ. Giới hạn văn bản đầu ra không phải hạn mức token của model.

## Kiểm tra sau khi clone

Dùng Python 3.12 trở lên. Khi chỉ có repo công khai, kiểm tra cấu trúc từ root bằng lệnh sau.

```powershell
python -I -B .agents/skills/harness-check/scripts/check.py
```

Sau khi khởi tạo Vault, chạy bộ kiểm thử với dữ liệu tạm. Để kiểm tra cả bốn hợp đồng thực, chạy thêm lệnh evaluate_bale.py sau khi đã khởi tạo các submodule con.

```powershell
python -X utf8 -B -m unittest -v
python -X utf8 -B "harness-vault/09 - System/evaluate_bale.py"
```

Khi có quyền truy cập Vault, kiểm tra nhánh và liên kết từ thư mục cha.

```powershell
git submodule status
git -C harness-vault status -sb
python -X utf8 "harness-vault/09 - System/brain.py" check --brief
```

## Làm việc trên hai máy

Git chỉ đồng bộ khi bạn chạy lệnh. Trước khi chuyển máy, lưu thay đổi trong Vault và đẩy con trỏ mới ở repo cha. Khi mới clone, submodule thường ở trạng thái `detached HEAD`. Chuyển sang nhánh `main` trước khi sửa. Nếu đã có commit riêng ngoài nhánh, tạo nhánh giữ commit đó trước khi chuyển.

### Lấy bản mới

Chạy từ gốc harness. Kiểm tra repo cha và cả 5 submodule trước. Nếu còn thay đổi, commit chưa push hoặc nhánh đã phân kỳ, dừng để đối chiếu. Các lệnh dưới lấy đúng phiên bản đã ghim.

```sh
git status -sb
git -C harness-vault submodule foreach "git status -sb"
git pull --ff-only --no-recurse-submodules
git submodule update --init --recursive -- harness-vault
python -X utf8 "harness-vault/09 - System/brain.py" check --brief
python -X utf8 "harness-vault/09 - System/evaluate_bale.py"
```

### Lưu thay đổi

Chỉ sửa repo lĩnh vực tại `harness-vault/10 - Harnesses/<alias>`. Ví dụ với SBH, kiểm tra `git -C "harness-vault/10 - Harnesses/SBH" status -sb` và remote trước khi chuyển nhánh. Nếu đang ở detached HEAD và đã có thay đổi, giữ lại công việc trước khi chuyển nhánh. Đẩy commit của SBH trước, rồi ghi nhận con trỏ `10 - Harnesses/SBH` trong Vault. Chủ repo tự đồng bộ bản ngoài Vault.

Ví dụ dưới dùng Vault. Kiểm tra `git -C harness-vault remote -v` trỏ tới repo riêng tư. Chỉ commit các thay đổi đã kiểm tra.

```sh
git -C harness-vault switch main
git -C harness-vault pull --ff-only origin main
# Chỉnh sửa rồi thay đường dẫn ví dụ bằng tệp cần lưu.
git -C harness-vault add -- "đường-dẫn-tương-đối-trong-vault.md"
git -C harness-vault diff --cached --stat
git -C harness-vault commit -m "Update notes"
git -C harness-vault push origin main
```

Sau khi push thành công, cập nhật con trỏ công khai. Dòng `git ls-files` chỉ được hiện **một mục có mode 160000** cho Vault. Nếu có tên tệp con, dừng trước khi commit. Tránh ghi chi tiết cá nhân vào thông điệp commit của repo cha.

```sh
git add -- harness-vault
git ls-files --stage -- harness-vault
git diff --cached --stat
git commit -m "Update vault reference"
git push origin main
```

Để lấy lại phiên bản Vault đã ghim, dùng `git submodule update --init --recursive -- harness-vault` trên bản làm việc sạch. Lệnh này có thể đưa Vault về một commit cũ hơn nhánh `main`.
