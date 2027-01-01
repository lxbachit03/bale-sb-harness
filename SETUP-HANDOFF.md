# SETUP-HANDOFF — Khôi phục Bale Second Brain Harness trên máy mới

Bạn có thể gửi riêng file này cho AI agent có quyền chạy lệnh trên máy Windows mới.
Lưu file ngoài thư mục định clone, chẳng hạn trong Downloads. Gửi kèm yêu cầu sau.

> Đọc SETUP-HANDOFF.md và thực hiện ngay trên máy này. Hãy tự clone BaleSBH cùng toàn bộ
> submodule, chạy setup, kiểm tra và báo kết quả. Chỉ hỏi tôi khi thực sự cần
> đăng nhập, cấp quyền hoặc xử lý xung đột với dữ liệu đang có.

## Nhiệm vụ của agent

Thực hiện các bước dưới đây bằng PowerShell. Không chỉ trả lại danh sách lệnh.
Mục tiêu là có **7 repo** với BaleSBH ở nhánh `main` và 6 submodule ở đúng
commit mà repo cha ghi nhận. Không cần có sẵn bất kỳ file nào từ máy cũ.
Nếu người dùng chỉ yêu cầu đọc hoặc đánh giá tài liệu, không thay đổi máy.

### 1. Kiểm tra máy và chọn nơi lưu

- Dùng đường dẫn người dùng chỉ định nếu có. Nếu không, ưu tiên
  `D:\repos\harness-repos\bale-sb-harness` khi ổ D là ổ cục bộ ghi được.
  Nếu không có, dùng `$HOME\repos\harness-repos\bale-sb-harness`.
  Nếu đã mở đúng repo trong workspace, dùng lại bản đó.
- Kiểm tra Git 2.30 trở lên và Python 3.10 trở lên bằng `git --version`,
  `python --version` hoặc `py -3 --version`. Nếu thiếu Python, vẫn clone trước.
  Khi được phép cài đặt, dùng WinGet cho công cụ còn thiếu, lần lượt là
  `winget install --exact --id Git.Git --source winget` và
  `winget install --exact --id Python.Python.3.14 --source winget`.
  Mở phiên shell mới và kiểm tra lại. Không thay đổi chính sách PowerShell toàn máy.
- Dùng tài khoản GitHub đã đăng nhập có quyền đọc cả 7 repo. Nếu Git yêu cầu
  xác thực, để người dùng đăng nhập qua trình duyệt hoặc Git Credential Manager.
  Không yêu cầu gửi mật khẩu hoặc token qua chat. Khi gặp lỗi, nêu đúng repo
  bị chặn và tiếp tục từ bản đã tải sau khi người dùng đăng nhập.

### 2. Clone từ GitHub

Ví dụ dưới tự chọn vị trí mặc định. Điều chỉnh `$root` theo bước 1 trước khi
chạy. Chỉ tạo bản clone mới khi thư mục đích chưa tồn tại hoặc đang trống.

```powershell
$ErrorActionPreference = 'Stop'
$url = 'https://github.com/lxbachit03/bale-sb-harness.git'
$base = if (Test-Path -LiteralPath 'D:\') { 'D:\repos' } else { Join-Path $HOME 'repos' }
$root = Join-Path $base 'harness-repos\bale-sb-harness'
$parent = Split-Path -Parent $root
New-Item -ItemType Directory -Force -Path $parent | Out-Null
if (!(Test-Path -LiteralPath $root) -or
    ((Test-Path -LiteralPath $root -PathType Container) -and
     !(Get-ChildItem -LiteralPath $root -Force | Select-Object -First 1))) {
    git -c core.longpaths=true clone --branch main --recurse-submodules $url $root
    if ($LASTEXITCODE -ne 0) { throw 'Clone incomplete. Inspect the failing repository before retrying.' }
}
Set-Location -LiteralPath $root
git rev-parse --show-toplevel
git config --local --get remote.origin.url
git status -sb
git submodule status --recursive
```

Với thư mục đã có dữ liệu, xác minh thư mục gốc Git đúng bằng `$root` và
origin đúng tài khoản, tên repo bên dưới. Chấp nhận HTTPS hoặc SSH tương ứng.
Nếu sai, dừng tại thư mục đó. Không xóa hoặc ghi đè. Với bản có sẵn, kiểm tra
thêm `git submodule foreach --recursive 'git status -sb'`. Giữ nguyên mọi
thay đổi, commit chưa push và nhánh đang làm việc. Không tự reset, stash,
commit, push hoặc clone thêm một bản bên trong repo.

Tất cả repo thuộc `https://github.com/lxbachit03/`. Đối chiếu hai file
`.gitmodules` ở root và trong vault với danh sách sau. Không clone rời từng Harness.

| Vị trí tính từ BaleSBH | Repository |
|---|---|
| `.` | `bale-sb-harness` |
| `harness-vault` | `harness-vault` |
| `harness-vault/10 - Harnesses/BASE` | `base-harness-repo` |
| `harness-vault/10 - Harnesses/LAH` | `live-agent-harness` |
| `harness-vault/10 - Harnesses/SBH` | `self-business-harness` |
| `harness-vault/10 - Harnesses/SDH` | `self-development-harness` |
| `harness-vault/10 - Harnesses/SFH` | `self-finance-harness` |

### 3. Hoàn tất thiết lập

Đọc `AGENTS.md` ở root và thực hiện Session retrieval trong
`docs-harness/INDEX.md` với model thực tế của phiên. Nếu thiếu submodule
do lần clone trước bị ngắt, hoàn tất khởi tạo trước khi kết luận routing lỗi.
Đọc thêm `docs-harness/MACHINE-SETUP.md` nếu có.

Chạy từ root của bản clone mới hoặc bản đang khôi phục còn thiếu submodule.

```powershell
if (Test-Path -LiteralPath '.\bootstrap\setup.ps1') {
    .\bootstrap\setup.ps1
} else {
    git -c core.longpaths=true submodule update --init --recursive --checkout
    if ($LASTEXITCODE -ne 0) { throw 'Submodule initialization failed' }
}
```

Chỉ dùng lệnh Git dự phòng khi các repo đã khởi tạo đều sạch và khớp SHA
với repo cha. Nếu thiếu script, báo rõ bản GitHub chưa có Bootstrap.
Với bản đã cài đầy đủ, nếu cần cập nhật, dùng `.\bootstrap\sync.ps1 -WhatIf`
rồi `.\bootstrap\sync.ps1` khi không có xung đột. Không dùng
`git submodule update --remote` hoặc ép tất cả về đầu nhánh main.
Detached HEAD ở submodule đúng SHA là hợp lệ.

### 4. Xác minh kết quả

```powershell
if (Test-Path -LiteralPath '.\bootstrap\doctor.ps1') {
    .\bootstrap\doctor.ps1 -Full
} else {
    $check = '.agents/skills/harness-check/scripts/harness_check.py'
    python -I -B $check --no-save
    if ($LASTEXITCODE -ne 0) { throw 'Full check failed' }
    python -I -B $check --deep
    if ($LASTEXITCODE -ne 0) { throw 'Deep check failed' }
}
git status -sb
git submodule foreach --recursive 'git status -sb'
$pins = @(git submodule status --recursive)
if ($LASTEXITCODE -ne 0 -or $pins.Count -ne 6 -or @($pins | Where-Object { $_ -notmatch '^ ' }).Count) {
    throw 'Expected six initialized submodules at their recorded commits'
}
$pins
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

Nếu chỉ có Python Launcher, thay `python` trong lệnh dự phòng bằng `py -3`.
So sánh SHA root với GitHub. Nếu GitHub vừa thay đổi, báo chênh lệch và
dùng quy trình sync an toàn. Không báo hoàn tất khi thiếu repo, sai SHA,
không xác minh được remote hoặc một kiểm tra trả mã lỗi.

### 5. Bàn giao cho người dùng

Báo bằng tiếng Việt số repo đã có, nhánh và SHA ngắn từng repo, trạng thái
Git, kết quả full/deep check, công cụ tùy chọn còn thiếu và lỗi nếu có.
In hai đường dẫn tuyệt đối để người dùng mở ngay trên máy này.

- **Codex hoặc Claude Code** mở `$root`.
- **Obsidian** chọn **Open folder as vault** và mở `$root\harness-vault`.

Phân biệt bản Git đã tải với dữ liệu riêng của máy cũ. Git không mang theo
thiết lập Obsidian bị bỏ qua, n8n local, .env, API key hoặc lịch sử chat.
Nếu người dùng cung cấp ZIP và yêu cầu khôi phục, làm theo phần khôi phục
trong `docs-harness/MACHINE-SETUP.md` trước khi mở ứng dụng. Không có ZIP
vẫn hoàn thành được phần Git. Không tự cài thêm ứng dụng hoặc chạy dịch vụ.

**PPH là dự án độc lập.** Chỉ khi người dùng yêu cầu thêm PPH, clone
`https://github.com/lxbachit03/printing-platform.git` nhánh `develop` vào
`../../business-projects/printing-platform` tính từ root nếu chưa có.
Kiểm tra bằng `.\bootstrap\doctor.ps1 -CheckPPH` khi script có sẵn.
