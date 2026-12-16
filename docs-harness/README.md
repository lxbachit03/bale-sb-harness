# Tài liệu bale-sb-harness

Repo này chứa công cụ cho Second Brain. Vault Obsidian nằm riêng trên máy. Khi clone repo, bạn nhận được mã nguồn và hướng dẫn vận hành. Ghi chú, cấu hình Obsidian và bản sao lưu vẫn nằm ở máy gốc.

## Thành phần

| Thành phần | Vai trò |
| --- | --- |
| [brain.py](../brain.py) | Tìm kiếm, xác định nguồn theo kỳ, tạo nhật ký, cập nhật phần tổng hợp và kiểm tra liên kết |
| [test_brain.py](../test_brain.py) | Tạo Vault tạm để thử thao tác đọc và ghi |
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

Dùng Python 3.12 trở lên. Các bài kiểm thử chỉ dùng thư viện chuẩn và tự tạo dữ liệu tạm.

```powershell
python -X utf8 -B -m unittest -v
```

Khi đã có Vault theo cấu trúc Second Brain với mẫu `07 - Templates/Daily.md`, có thể kiểm tra liên kết bằng lệnh chỉ đọc sau. Thay đường dẫn nếu Vault nằm ở vị trí khác.

```powershell
python -X utf8 brain.py --vault "D:\obsidian-vaults\harness-vault" check
```

Trước khi đẩy thay đổi, xem `git diff --cached --name-only` để xác nhận danh sách tệp. Chỉ đưa dữ liệu giả lập vào ví dụ và kiểm thử.
