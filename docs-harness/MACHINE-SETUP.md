# Chuyển BaleSBH sang máy Windows khác

[Harness Index](INDEX.md) · [Yêu cầu](../bootstrap/requirements.json)

Git lưu BaleSBH, harness-vault và năm Harness theo đúng commit. ZIP riêng lưu
thiết lập máy. Hãy thử khôi phục và kiểm tra máy mới trước khi bỏ bản cũ.
Chạy lệnh trong PowerShell tại root BaleSBH. Dùng tài khoản GitHub có quyền
đọc cả bảy repo. Chỉ chạy script từ bản clone bạn tin cậy.

## 1. Máy cũ

Đóng Obsidian. Chạy [doctor](../bootstrap/doctor.ps1) để xem nhánh, SHA,
thay đổi cục bộ, công cụ và đường dẫn vault. Lưu riêng mọi thay đổi chưa
push hoặc chưa được Git theo dõi. Kiểm tra các nhánh riêng trên từng repo.

```powershell
.\bootstrap\doctor.ps1 -Full
git status -sb
git submodule foreach --recursive 'git status -sb'
```

[Backup](../bootstrap/backup.ps1) chọn ba tệp nếu có. Đó là
`workspace.local.yaml`, `harness-vault/.obsidian/hotkeys.json` và
`harness-vault/.obsidian/workspace.json`. Thư mục đích phải tồn tại, nằm
ngoài checkout. Tên ZIP phải mới. Ví dụ dưới dùng ổ đĩa đã mã hóa.

```powershell
.\bootstrap\backup.ps1 -Archive 'E:\Bale-settings.zip' -WhatIf
.\bootstrap\backup.ps1 -Archive 'E:\Bale-settings.zip'
Get-FileHash 'E:\Bale-settings.zip' -Algorithm SHA256
```

ZIP **không mã hóa**. Giữ bản sao trong vùng lưu trữ riêng đã mã hóa và
lưu SHA-256 riêng để đối chiếu trên máy mới. Manifest phát hiện lỗi sao chép,
không xác minh danh tính người gửi. Không đưa ZIP lên Git.

### Nếu cần chuyển n8n

Dừng container `n8n-rnd` và các tiến trình khác đang ghi volume trước khi sao
lưu hoặc khôi phục. Kiểm tra bằng Docker Desktop. Các cờ sau là xác nhận
của bạn. Script không dừng dịch vụ hoặc kiểm chứng mã hóa của ổ đĩa.
ZIP này gồm cả thiết lập và toàn bộ tệp trong `harness-vault/1 - R&D/n8n/data/`,
kể cả SQLite và cấu hình có thể chứa bí mật. Giữ riêng khóa ngoài volume nếu có.

```powershell
.\bootstrap\backup.ps1 -Archive 'E:\Bale-n8n.zip' -IncludeN8n -N8nStopped -ProtectedStorage
Get-FileHash 'E:\Bale-n8n.zip' -Algorithm SHA256
```

Tự chuyển các dữ liệu ngoài danh sách trên qua kênh riêng phù hợp. Ví dụ
gồm .env, API key, .local, plugin Obsidian, hồ sơ Codex hoặc Claude và lịch sử
hội thoại. Đăng nhập lại trên máy mới. Cài lại dependency theo dự án.

## 2. Máy mới

Cần Git 2.30+ để clone, Python 3.10+ và Windows PowerShell 5.1 hoặc PowerShell 7.
Dùng đường dẫn ngắn. Nếu đã clone thì vào root và bỏ qua lệnh clone.

```powershell
New-Item -ItemType Directory -Force D:\repos\harness-repos
Set-Location D:\repos\harness-repos
git -c core.longpaths=true clone --recurse-submodules https://github.com/lxbachit03/bale-sb-harness.git
Set-Location bale-sb-harness
.\bootstrap\setup.ps1
```

[Setup](../bootstrap/setup.ps1) cũng hỗ trợ clone chưa có submodule. Script
khởi tạo từng checkout bị thiếu, kiểm tra origin và SHA rồi chạy doctor.
Nếu main có sẵn trỏ sang commit khác, giữ detached HEAD ở đúng SHA đã ghim.
Trước khi làm việc trên nhánh, kiểm tra `git branch -avv` tại repo đó.
Không chuyển tất cả submodule sang phiên bản mới nhất một cách tự động.

- Thêm `-WhatIf` để xem trước. Không thể kiểm tra nội dung bên trong vault chưa clone.
- Thiếu Python hoặc Git khi đã có script thì chạy
  `.\bootstrap\setup.ps1 -InstallPrerequisites` để dùng WinGet.
  Mở lại PowerShell và chạy setup lần nữa. Nếu Git cũ, nâng cấp riêng.
- `-InstallVisualExplainer` chạy npm ci theo lockfile ở hai bản skill của BaleSBH.
  Lệnh thay node_modules tại hai thư mục này, tắt lifecycle scripts.
  Kết hợp `-InstallPrerequisites` để yêu cầu Node.js LTS nếu thiếu npm.
  Các công cụ tùy chọn khác do bạn cài theo nhu cầu.
- Mở thư mục BaleSBH trong Codex hoặc Claude Code. Trong Obsidian chọn
  **Open folder as vault** và chọn chính thư mục harness-vault sau bước 3.

## 3. Khôi phục trước khi mở ứng dụng

Đối chiếu SHA-256 với máy cũ. Chỉ dùng ZIP tin cậy. [Restore](../bootstrap/restore.ps1)
kiểm tra danh sách, đường dẫn, kích thước và SHA-256 trước khi ghi. Bỏ qua
tệp giống hệt. Nếu tệp có nội dung khác, toàn bộ yêu cầu dừng. Sao lưu
tệp đích và tự quyết định tệp cần giữ trước khi thử lại.

```powershell
Get-FileHash 'E:\Bale-settings.zip' -Algorithm SHA256
.\bootstrap\restore.ps1 -Archive 'E:\Bale-settings.zip' -WhatIf
.\bootstrap\restore.ps1 -Archive 'E:\Bale-settings.zip'
```

Với ZIP n8n, dùng lệnh sau thay cho bản settings. Khôi phục vào volume
trống trước lần khởi động đầu tiên. Không trộn hai database.

```powershell
.\bootstrap\restore.ps1 -Archive 'E:\Bale-n8n.zip' -IncludeN8n -N8nStopped -ProtectedStorage -WhatIf
.\bootstrap\restore.ps1 -Archive 'E:\Bale-n8n.zip' -IncludeN8n -N8nStopped -ProtectedStorage
```

### PPH tùy chọn

PPH nằm ngoài vault. Tự clone repo printing-platform trên nhánh develop nếu cần.
Kiểm tra lại đường dẫn đã chuyển từ máy cũ. Thứ tự ưu tiên là workspace.local.yaml
(cú pháp JSON như [mẫu](../workspace.example.yaml)), PPH_ROOT rồi đường dẫn
mặc định ../../business-projects/printing-platform. Chạy
`.\bootstrap\doctor.ps1 -Full -CheckPPH` để xác minh định danh chỉ đọc.

## 4. Đồng bộ hằng ngày

```powershell
.\bootstrap\sync.ps1 -WhatIf
.\bootstrap\sync.ps1
.\bootstrap\doctor.ps1 -Full
git submodule status --recursive
```

[Sync](../bootstrap/sync.ps1) xem trước bằng origin/main có sẵn tại máy.
Khi chạy thật, script fetch và kiểm tra lịch sử cả bảy repo trước khi cập nhật.
Chỉ main của BaleSBH đi theo origin/main. Repo con theo SHA được repo cha
ghi nhận. Script dừng nếu có file chưa lưu, nhánh riêng, lịch sử phân kỳ
hoặc cần lùi phiên bản. Không tự stash, reset, commit hay push.
Nếu mất mạng, thiếu quyền hoặc quá trình cập nhật dừng giữa chừng, kiểm tra
git status tại repo được báo, xử lý nguyên nhân rồi chạy lại. Các repo đã
cập nhật không tự quay lui. Dùng setup khi thiếu submodule.

Doctor mặc định chạy quick và deep. `-Full` chạy full check BaleSBH ở chế độ
không ghi drift log và kiểm tra deep. Thiếu công cụ tùy chọn và thay đổi
cục bộ chỉ được báo để xem xét. Sai origin, sai SHA hoặc lỗi kiểm tra làm
lệnh thất bại. Thành công có dòng OK và mã thoát 0. Kiểm tra submodule phải
có sáu dòng không bắt đầu bằng dấu cộng, dấu trừ hoặc U.
