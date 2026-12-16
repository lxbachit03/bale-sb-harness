# bale-sb-harness

Công cụ Python và hướng dẫn cho Codex để tổ chức Second Brain trong Obsidian. Mặc định công cụ đọc Vault tại `D:\obsidian-vaults\harness-vault`. Có thể chọn thư mục khác bằng `--vault`. Repo này không chứa dữ liệu Vault và không tự chạy tác vụ định kỳ.

[Tài liệu harness](docs-harness/README.md) · [Hướng dẫn cho Codex](AGENTS.md)

## Dùng trong Codex

- “Ghi nhanh vào Second Brain một ý về …”
- “Xử lý Inbox của Second Brain. Chỉ xem trước.”
- “Dựa vào Vault, vì sao một message đã xử lý có thể quay lại? Dẫn nguồn.”
- “Tổng kết ngày trong Second Brain. Chỉ dùng Vault.”

Mở [sáu quy trình](obsidian://open?vault=harness-vault&file=09%20-%20System%2FCh%E1%BA%A1y%20th%E1%BB%A7%20c%C3%B4ng) để xem phạm vi dữ liệu của mỗi câu lệnh. Khi bạn gọi quy trình cần dữ liệu ngoài, Codex dùng các kết nối Gmail, Calendar hoặc GitHub ở chế độ đọc. Mở Vault hay chạy riêng Python đều không truy cập các dịch vụ đó.

## Công cụ dòng lệnh

Dùng PowerShell trong `D:\repos\harness-repos\bale-sb-harness` với Python 3.12 trở lên. Chỉ dùng thư viện chuẩn. Các lệnh dưới đây chạy độc lập.

Khi tra cứu bằng Codex, ưu tiên kết quả ngắn. Nếu biết sẵn tệp và đề mục, đọc thẳng đoạn đó. Những lệnh sau không cần mở Obsidian hay khởi động dịch vụ.

```powershell
python -X utf8 brain.py find "RabbitMQ" --brief
python -X utf8 brain.py context morning --guide
python -X utf8 brain.py check --brief
```

`find --brief` trả tối đa 3 kết quả mặc định, mỗi kết quả kèm đường dẫn, số dòng và trích đoạn tối đa 120 ký tự. Dùng `--limit` để chọn số kết quả hoặc bỏ `--brief` để xem thêm liên kết. Với `check` và `gaps`, `--brief` chỉ in 5 mục đầu cùng số mục còn lại. `context --guide` kèm hướng dẫn của đúng quy trình trong `09 - System/Chạy thủ công.md`. Bỏ `--guide` khi đã có hướng dẫn.

Các ví dụ với đầu ra đầy đủ

```powershell
python -X utf8 brain.py find "tinh luy dang"
python -X utf8 brain.py find "RabbitMQ" --archive --limit 3
python -X utf8 brain.py check
python -X utf8 brain.py gaps
python -X utf8 brain.py context morning
python -X utf8 brain.py context week --date 2026-12-16
```

`find` xếp hạng từ khóa, tên, bí danh và thẻ, kèm đường dẫn, dòng và liên kết. Hỗ trợ tiếng Việt không dấu. Codex đọc các nguồn tìm được để trả lời. Chưa có chỉ mục vector. `check` rà liên kết wiki theo tên tệp hoặc đường dẫn từ gốc, tiêu đề, tên trùng, biến mẫu và trang trống. `gaps` gợi ý chỗ còn thiếu nguồn, liên kết hoặc ngày ôn và các trang cùng nguồn. Công cụ đọc các thuộc tính đơn giản theo mẫu của Vault.

Các lệnh sau ghi vào Vault khi chạy. `journal` tạo tệp nếu thiếu. `capture` từ chối ghi đè ghi chú cùng tên.

```powershell
python -X utf8 brain.py journal daily
python -X utf8 brain.py journal weekly
python -X utf8 brain.py journal monthly
python -X utf8 brain.py journal yearly
python -X utf8 brain.py capture "Câu hỏi về retry" "Điều gì xảy ra khi commit xong nhưng chưa ACK?"
```

## Tổng hợp theo yêu cầu

`context` chọn đường dẫn nguồn. Đọc các ghi chú đó trước khi viết. Với nguồn ngoài, dẫn link về đúng thư, PR, commit hoặc sự kiện và nêu rõ phần chưa đọc được. Không suy diễn rằng nguồn không truy cập được là nguồn không có hoạt động.

| Mã | Đầu vào bổ sung | Vị trí ghi |
| --- | --- | --- |
| morning | Gmail, Calendar | Daily → Buổi sáng |
| inbox | Ghi nhanh, Inbox của Vault | Phân loại từng ghi chú trong Codex |
| evening | GitHub | Daily → Cuối ngày |
| learn | Bài đến hạn | Daily → Câu hỏi ôn tập |
| week | Nhật ký ngày từ thứ Hai | Weekly → Tổng kết tuần |
| month | Nhật ký và lĩnh vực | Monthly → Tổng kết tháng |

Gửi phần tổng hợp qua stdin đến `python -X utf8 brain.py record morning`, thay `morning` bằng mã phù hợp. `inbox` chỉ dùng `context`. Dùng cùng `--date YYYY-MM-DD` cho cả hai lệnh nếu cần. `record` nhận đoạn văn, danh sách và tiêu đề cấp 3 trở xuống. Công cụ đánh dấu vùng mình tạo bằng hai dòng bình luận Obsidian và mã kiểm tra. Giữ lại hai dòng đó. Viết ghi chú cá nhân bên ngoài. Nếu phần ở giữa đã bị sửa, công cụ dừng để đối chiếu. Tùy chọn `--vault` đứng trước lệnh con để thử trên bản sao.

## Kiểm tra và khôi phục

```powershell
python -X utf8 -B -m unittest -v
git -C D:\obsidian-vaults\harness-vault status --short
git -C D:\obsidian-vaults\harness-vault log -1 --oneline
```

Vault có thể dùng Git riêng trên máy. Lịch sử Git không thay thế bản sao của toàn bộ Vault. Giữ bản sao lưu ngoài repo hoặc trong `.local/` đã được Git bỏ qua. Để khôi phục, giải nén ra thư mục mới và so sánh trước khi chép lại tệp cần dùng.

Màu và bố cục riêng cho Home ở `.obsidian/snippets/second-brain.css`. Có thể tắt ở Appearance → CSS snippets. Nếu đổi tên Vault, cập nhật tham số `vault=harness-vault` trong các liên kết Obsidian. Nếu di chuyển Vault, cập nhật `DEFAULT` trong `brain.py` và đường dẫn trong hướng dẫn cho Codex.
