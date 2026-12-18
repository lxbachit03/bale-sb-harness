# bale-sb-harness

BaleSBH tổ chức Second Brain bằng Markdown và Git. Mở Vault riêng tư trong Obsidian để duyệt ghi chú và đồ thị thư mục.

[Bản đồ tác vụ](docs-harness/INDEX.md) · [Tài liệu harness](docs-harness/README.md) · [Hướng dẫn cho Codex](AGENTS.md)

## Dùng trên máy mới

Cài Git. Dùng tài khoản GitHub có quyền đọc các repo riêng tư. Chạy một lệnh trong thư mục muốn lưu dự án.

```sh
git clone --recurse-submodules https://github.com/lxbachit03/bale-sb-harness.git
```

Repo gốc có một submodule là `harness-vault`. Vault chứa bốn submodule lĩnh vực trong `10 - Harnesses/`. **Chỉ chỉnh sửa bản trong Vault**. Bale không dùng bản ngoài Vault khi thiếu repo con. Không cần chuyển nhánh để chạy.

| Thư mục làm việc trong Vault | Repo tương ứng |
| --- | --- |
| `10 - Harnesses/SBH` | `self-business-harness` |
| `10 - Harnesses/SDH` | `self-development-harness` |
| `10 - Harnesses/SFH` | `self-finance-harness` |
| `10 - Harnesses/LAH` | `live-agent-harness` |

Mỗi thư mục trên giữ lịch sử và quyền truy cập riêng của repo lĩnh vực. Giữ ghi chú cá nhân ở ngoài bốn thư mục này.

Kiểm tra sau khi clone nếu muốn

```sh
cd bale-sb-harness
git submodule status --recursive

```

Trong Obsidian, chọn **Open folder as vault** rồi chọn đúng thư mục con `bale-sb-harness/harness-vault`. Mở `INDEX-SB` để xem điểm vào chung hoặc `10 - Harnesses` để truy cập các harness. Trong Codex, mở thư mục cha `bale-sb-harness`. Đăng nhập các kết nối ngoài khi cần. Git không chuyển phiên đăng nhập giữa hai máy.

- Nếu đang dùng cấu trúc cũ hoặc clone thiếu submodule, lưu thay đổi trước, chạy `git pull --ff-only --no-recurse-submodules` rồi `git submodule update --init --recursive -- harness-vault` trong repo cha. Lệnh sau chỉ cập nhật Vault và các repo bên trong.

Xem [cách chuyển giữa hai máy](docs-harness/README.md#làm-việc-trên-hai-máy) để cập nhật ghi chú và con trỏ submodule.

## Dùng trong Codex

Bạn có thể trò chuyện bằng tiếng Việt. Codex tìm từ khóa tiếng Anh và soạn ghi chú trong Vault bằng tiếng Anh.

- “Ghi nhanh vào Second Brain một ý về …”
- “Tìm các nguồn liên quan trong Vault. Chỉ xem trước.”
- “Dựa vào Vault, vì sao một message đã xử lý có thể quay lại? Dẫn nguồn.”
- “Tổng kết ngày trong Second Brain. Chỉ dùng Vault.”
