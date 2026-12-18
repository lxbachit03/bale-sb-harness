# bale-sb-harness

Công cụ Python và hướng dẫn cho Codex để tổ chức Second Brain trong Obsidian. Bộ định tuyến và kiểm thử nằm ở repo công khai. CLI, cấu hình và ghi chú nằm trong submodule riêng tư [harness-vault](https://github.com/lxbachit03/harness-vault). Repo cha lưu URL và mã commit của Vault. Các quy trình chạy thủ công.

[Bản đồ tác vụ](docs-harness/INDEX.md) · [Tài liệu harness](docs-harness/README.md) · [Hướng dẫn cho Codex](AGENTS.md)

## Chọn tác vụ

Chạy `python -X utf8 -B "harness-vault/09 - System/bale.py" route "Tìm ghi chú ngân sách"` để xem gợi ý. Lệnh này không lưu yêu cầu. Nếu đã biết cần tìm gì, dùng trực tiếp `python -X utf8 -B "harness-vault/09 - System/brain.py" find "budget" --brief`.

[Định tuyến](docs-harness/INDEX.md) · [Kiểm thử](docs-harness/README.md). Bộ định tuyến nằm trong `src/`, kiểm thử ở `tests/`. Chạy các ví dụ từ root BaleSBH. Các tệp CLI nằm ở `harness-vault/09 - System/`.

## Dùng trên máy mới

Cài Git và Python 3.12 trở lên. Dùng tài khoản GitHub có quyền đọc các repo riêng tư. Chạy một lệnh trong thư mục muốn lưu dự án.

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
python -X utf8 "harness-vault/09 - System/brain.py" check --brief
python -X utf8 "harness-vault/09 - System/evaluate_bale.py"
```

Trong Obsidian, chọn **Open folder as vault** rồi chọn đúng thư mục con `bale-sb-harness/harness-vault`. Mở `INDEX.md`. Giữ tên `harness-vault` để các nút mở nhật ký hoạt động. Trong Codex, mở thư mục cha `bale-sb-harness`. Đăng nhập các kết nối ngoài khi cần. Git không chuyển phiên đăng nhập giữa hai máy.

- Nếu đang dùng cấu trúc cũ hoặc clone thiếu submodule, lưu thay đổi trước, chạy `git pull --ff-only --no-recurse-submodules` rồi `git submodule update --init --recursive -- harness-vault` trong repo cha. Lệnh sau chỉ cập nhật Vault và các repo bên trong.
- Cần khởi tạo Vault để chạy CLI và kiểm thử. Có thể thêm `--vault` trước lệnh con của brain.py để chọn Vault khác.
- Nếu máy dùng lệnh `python3`, thay `python` trong các ví dụ. `brain.py` mặc định dùng thư mục cha của 09 - System.

Xem [cách chuyển giữa hai máy](docs-harness/README.md#làm-việc-trên-hai-máy) để cập nhật ghi chú và con trỏ submodule.

## Dùng trong Codex

Bạn có thể trò chuyện bằng tiếng Việt. Codex tìm từ khóa tiếng Anh và soạn ghi chú trong Vault bằng tiếng Anh. Khi dùng trực tiếp `capture` hoặc `record`, hãy nhập nội dung tiếng Anh vì công cụ lưu nguyên văn.

- “Ghi nhanh vào Second Brain một ý về …”
- “Xử lý Inbox của Second Brain. Chỉ xem trước.”
- “Dựa vào Vault, vì sao một message đã xử lý có thể quay lại? Dẫn nguồn.”
- “Tổng kết ngày trong Second Brain. Chỉ dùng Vault.”

Mở [sáu quy trình](obsidian://open?vault=harness-vault&file=09%20-%20System%2FWorkflows) để xem phạm vi dữ liệu của mỗi câu lệnh. Khi bạn gọi quy trình cần dữ liệu ngoài, Codex dùng các kết nối Gmail, Calendar hoặc GitHub ở chế độ đọc. Mở Vault hay chạy riêng Python đều không truy cập các dịch vụ đó.

## Công cụ dòng lệnh

Chạy lệnh sau từ root BaleSBH. Công cụ chỉ dùng thư viện chuẩn của Python.

Khi tra cứu bằng Codex, ưu tiên kết quả ngắn. Nếu biết sẵn tệp và đề mục, đọc thẳng đoạn đó. Những lệnh sau không cần mở Obsidian hay khởi động dịch vụ.

```powershell
python -X utf8 "harness-vault/09 - System/brain.py" find "RabbitMQ" --brief
python -X utf8 "harness-vault/09 - System/brain.py" context morning --guide
python -X utf8 "harness-vault/09 - System/brain.py" check --brief
```

`find --brief` trả tối đa 3 kết quả mặc định, mỗi kết quả kèm đường dẫn, số dòng và trích đoạn tối đa 120 ký tự. Dùng `--limit` để chọn số kết quả hoặc bỏ `--brief` để xem thêm liên kết. Với `check` và `gaps`, `--brief` chỉ in 5 mục đầu cùng số mục còn lại. `context --guide` kèm hướng dẫn của đúng quy trình trong `09 - System/Workflows.md`. Bỏ `--guide` khi đã có hướng dẫn.

Các ví dụ với đầu ra đầy đủ

```powershell
python -X utf8 "harness-vault/09 - System/brain.py" find "idempotency"
python -X utf8 "harness-vault/09 - System/brain.py" find "RabbitMQ" --archive --limit 3
python -X utf8 "harness-vault/09 - System/brain.py" check
python -X utf8 "harness-vault/09 - System/brain.py" gaps
python -X utf8 "harness-vault/09 - System/brain.py" context morning
python -X utf8 "harness-vault/09 - System/brain.py" context week --date 2026-12-16
```

`find` xếp hạng từ khóa, tên, bí danh và thẻ, kèm đường dẫn, dòng và liên kết. Hỗ trợ tiếng Việt không dấu. Codex đọc các nguồn tìm được để trả lời. Chưa có chỉ mục vector. `check` rà liên kết wiki theo tên tệp hoặc đường dẫn từ gốc, tiêu đề, tên trùng, biến mẫu và trang trống. `gaps` gợi ý chỗ còn thiếu nguồn, liên kết hoặc ngày ôn và các trang cùng nguồn. Công cụ đọc các thuộc tính đơn giản theo mẫu của Vault.

Các lệnh sau ghi vào Vault khi chạy. `journal` tạo tệp nếu thiếu. `capture` từ chối ghi đè ghi chú cùng tên.

```powershell
python -X utf8 "harness-vault/09 - System/brain.py" journal daily
python -X utf8 "harness-vault/09 - System/brain.py" journal weekly
python -X utf8 "harness-vault/09 - System/brain.py" journal monthly
python -X utf8 "harness-vault/09 - System/brain.py" journal yearly
python -X utf8 "harness-vault/09 - System/brain.py" capture "Retry after commit" "What if a worker commits before sending the ACK?"
```

## Tổng hợp theo yêu cầu

`context` chọn đường dẫn nguồn. Đọc các ghi chú đó trước khi viết. Với nguồn ngoài, dẫn link về đúng thư, PR, commit hoặc sự kiện và nêu rõ phần chưa đọc được. Không suy diễn rằng nguồn không truy cập được là nguồn không có hoạt động.

| Mã | Đầu vào bổ sung | Vị trí ghi |
| --- | --- | --- |
| morning | Gmail, Calendar | Daily → Morning brief |
| inbox | Quick Capture, Inbox của Vault | Phân loại từng ghi chú trong Codex |
| evening | GitHub | Daily → Daily review |
| learn | Bài đến hạn | Daily → Review questions |
| week | Nhật ký ngày từ thứ Hai | Weekly → Weekly review |
| month | Nhật ký và lĩnh vực | Monthly → Monthly review |

Gửi phần tổng hợp bằng tiếng Anh qua stdin đến `python -X utf8 "harness-vault/09 - System/brain.py" record morning`, thay `morning` bằng mã phù hợp. `inbox` chỉ dùng `context`. Dùng cùng `--date YYYY-MM-DD` cho cả hai lệnh nếu cần. `record` nhận đoạn văn, danh sách và tiêu đề cấp 3 trở xuống. Công cụ đánh dấu vùng mình tạo bằng hai dòng bình luận Obsidian và mã kiểm tra. Giữ lại hai dòng đó. Viết ghi chú cá nhân bên ngoài. Nếu phần ở giữa đã bị sửa, công cụ dừng để đối chiếu. Tùy chọn `--vault` đứng trước lệnh con để thử trên bản sao.

## Kiểm tra và khôi phục

```powershell
python -X utf8 -B -m unittest -v
git submodule status
git -C harness-vault status --short --branch
```

Git chỉ chuyển tệp đã commit và push. Bố cục cửa sổ, dữ liệu plugin và tệp cục bộ bị bỏ qua. Giữ bản sao lưu ngoài repo hoặc trong `.local/`. Khi cần khôi phục, so sánh bản sao với thư mục hiện tại trước khi chép lại.

CSS của Vault ở `harness-vault/.obsidian/snippets/second-brain.css`. Có thể tắt ở Appearance → CSS snippets. Nếu đổi tên Vault, cập nhật tham số `vault=harness-vault` trong các liên kết Obsidian và dùng `--vault` khi gọi công cụ.
