# Tài liệu bale-sb-harness

Repo này chứa công cụ cho Second Brain. Vault Obsidian là submodule riêng tư tại `harness-vault/`. Xem [hướng dẫn lấy bản đầu tiên](../README.md#dùng-trên-máy-mới). Các ghi chú và cấu hình Obsidian được lưu trong repo riêng. Bản sao lưu trong `.local/` chỉ nằm trên máy.

## Bản đồ tài liệu

Bắt đầu từ [INDEX](INDEX.md) và chỉ mở tài liệu liên quan. [PERSONA](PERSONA.md) quy định cách giao tiếp. [Từ điển](UBIQUITOUS-LANGUAGES.md) thống nhất tên gọi.

| Khu vực | Nội dung |
| --- | --- |
| [harness-constraints](harness-constraints/README.md) | Phạm vi thao tác, quyền và cách kiểm tra |
| [templates](templates/README.md) | Dàn ý nghiên cứu và cải tiến |
| [R&D](../R&D/README.md) | Thử nghiệm có thể công khai bằng dữ liệu giả lập |
| [harness-improvements](../harness-improvements/README.md) | Thay đổi đã kiểm chứng và cách hoàn tác |
| [.agents](../.agents/README.md) | Skill dùng chung |
| [.claude/skills](../.claude/skills/) | Các skill của Claude dùng chung hướng dẫn với Codex |

Ghi chú nghiên cứu cá nhân vẫn nằm trong Vault riêng tư. Chỉ lưu ở repo cha nội dung phù hợp để công khai.

## Kiểm tra sau khi clone

Chạy `git submodule status --recursive` để kiểm tra 5 con trỏ. Mở Vault trong Obsidian và kiểm tra các liên kết tới 4 harness. Dùng tìm kiếm Markdown cho các yêu cầu tra cứu.

## Làm việc trên hai máy

Git chỉ đồng bộ khi bạn chạy lệnh. Trước khi chuyển máy, lưu thay đổi trong Vault và đẩy con trỏ mới ở repo cha. Khi mới clone, submodule thường ở trạng thái `detached HEAD`. Chuyển sang nhánh `main` trước khi sửa. Nếu đã có commit riêng ngoài nhánh, tạo nhánh giữ commit đó trước khi chuyển.

### Lấy bản mới

Chạy từ gốc harness. Kiểm tra repo cha và cả 5 submodule trước. Nếu còn thay đổi, commit chưa push hoặc nhánh đã phân kỳ, dừng để đối chiếu. Các lệnh dưới lấy đúng phiên bản đã ghim.

```sh
git status -sb
git -C harness-vault submodule foreach "git status -sb"
git pull --ff-only --no-recurse-submodules
git submodule update --init --recursive -- harness-vault
```

### Lưu thay đổi

Chỉ sửa repo lĩnh vực tại `harness-vault/10 - Harnesses/<alias>`. Ví dụ với SBH, kiểm tra `git -C "harness-vault/10 - Harnesses/SBH" status -sb` và remote trước khi chuyển nhánh. Nếu đang ở detached HEAD và đã có thay đổi, giữ lại công việc trước khi chuyển nhánh. Đẩy commit của SBH trước, rồi ghi nhận con trỏ `10 - Harnesses/SBH` trong Vault. Chủ repo tự đồng bộ bản ngoài Vault.

Ví dụ dưới dùng Vault. Kiểm tra `git -C harness-vault remote -v` trỏ tới repo riêng tư. Chỉ commit các thay đổi đã kiểm tra.

```sh
git -C harness-vault switch main
git -C harness-vault pull --ff-only origin main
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
