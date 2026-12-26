# Cài đặt visual-explainer

Tạo trang HTML thì chỉ cần Node.js. Các bước dưới đây cần cho bước tự kiểm trang, PowerPoint, MCP và video. Git không lưu các gói này, nên mỗi máy phải cài một lần.

## 1. Cần có trước

| Phần mềm | Dùng cho | Kiểm tra |
| :--- | :--- | :--- |
| Node.js kèm npm (đã thử với 24.18) | Mọi tính năng | `node --version` |
| Google Chrome | Tự kiểm trang, video | Mở được Chrome |

## 2. Cài gói npm

Chạy từ gốc repo. Mỗi lệnh tải khoảng 45 MB từ npm. Chỉ cần cài cho host bạn dùng.

Claude Code:

```powershell
npm ci --ignore-scripts --prefix .claude/skills/visual-explainer
```

Codex, OpenCode và Antigravity:

```powershell
npm ci --ignore-scripts --prefix .agents/skills/visual-explainer
```

## 3. Cài FFmpeg, chỉ khi làm video

```powershell
winget install --id Gyan.FFmpeg
```

Mở lại cửa sổ dòng lệnh rồi chạy `ffmpeg -version` và `ffprobe -version`.

Nếu máy đã có skill `motion-studio`, bạn có thể dùng FFmpeg đi kèm nó thay cho lệnh trên. Lệnh này chỉ
có tác dụng trong cửa sổ đang mở:

```powershell
$env:PATH += ";$PWD\.claude\skills\motion-studio\node_modules\ffmpeg-static;$PWD\.claude\skills\motion-studio\node_modules\@ffprobe-installer\win32-x64"
```

## 4. Kiểm tra đã cài đúng

Tự kiểm trang. Kết quả đúng có dòng `✓ Visual check: no problems`:

```powershell
node .claude/skills/visual-explainer/kit/render.mjs benchmarks/visual-explainer/runs/2026-12-26-merged-skill/search-host/search-host-comparison.src.html
```

PowerPoint. Kết quả đúng có dòng `Slides: 6`:

```powershell
node .claude/skills/visual-explainer/pptx/export.mjs benchmarks/visual-explainer/runs/2026-12-26-merged-skill/slides/rnd-deck.html "$env:TEMP/rnd-deck.pptx"
```

Video, mất khoảng một phút. Kết quả đúng có dòng `(30.2 s)`:

```powershell
node .claude/skills/visual-explainer/video/render.mjs benchmarks/visual-explainer/runs/2026-12-26-merged-skill/video/rnd-video.html "$env:TEMP/rnd-video.mp4" --captions
```

Trên Codex, OpenCode hoặc Antigravity, đổi `.claude` thành `.agents`. Các tệp mẫu trong `benchmarks/` chỉ có ở Base Harness.

## 5. Lỗi thường gặp

| Thông báo | Cách sửa |
| :--- | :--- |
| `Visual check skipped` hoặc `playwright-core is not installed` | Làm bước 2 |
| `Cannot find package ...` | Làm bước 2 cho đúng thư mục của host đang dùng |
| Báo thiếu `ffmpeg` hoặc `ffprobe` | Làm bước 3, rồi mở lại cửa sổ dòng lệnh |
| `2 high severity vulnerabilities` khi cài | Thư viện đọc ảnh của phần PowerPoint có thể bị treo khi gặp ảnh độc hại. Chỉ xuất PowerPoint từ trang bạn tin. Đừng chạy `npm audit fix --force`: nó đổi phiên bản gói đã ghim |

Máy chủ MCP là tùy chọn. Skill chạy được mà không cần thêm nó vào cấu hình của host.

## 6. Gỡ

Xóa thư mục `node_modules` trong thư mục skill. Skill vẫn tạo được trang HTML.
