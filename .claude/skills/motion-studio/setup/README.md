# Cài Motion Studio

`motion-studio` làm video đồ họa chuyển động. Bản gốc không có giấy phép, nên repo công khai này không chứa
nó. 21 skill HyperFrames đi kèm thì đã có sẵn trong Git.

## 1. Cần có trước

Node.js 22 trở lên và Git.

## 2. Lấy tệp zip

Đặt `motion-studio-0.4.1.zip` vào chính thư mục này, `.agents/skills/motion-studio/setup/`. Git bỏ qua tệp đó, nên
`git clone` không mang nó theo. Chép nó từ máy cũ, hoặc tải từ
[bài viết của tác giả](https://nhatanh.ai/video-minh-hoa/). Script chỉ nhận đúng bản 0.4.1.

## 3. Cài

Chạy từ gốc repo:

```powershell
powershell -ExecutionPolicy Bypass -File .agents/skills/motion-studio/setup/install.ps1
```

Script kiểm mã SHA-256, giải nén vào `.agents/skills` và `.claude/skills`, sửa phần đầu của `SKILL.md`, rồi
cài FFmpeg và FFprobe vào `.claude/skills/motion-studio`. Nó tải khoảng 160 MB.

**Đừng làm theo `INSTALL.md` trong tệp zip.** Hướng dẫn đó cài vào thư mục người dùng và ghi đường dẫn riêng
của máy vào thiết lập. Hook có sẵn của repo đã làm phần này.

## 4. Kiểm tra

Đóng Claude Code, mở phiên mới trong repo, rồi nhờ agent chạy:

```text
npx hyperframes@0.8.181 doctor
```

Dòng Node.js, FFmpeg và FFprobe phải đạt. Lần đầu dựng video, HyperFrames có thể tải một bản Chrome chạy nền.
Sau đó gõ: `Làm cho tôi một video 10 giây giới thiệu repo này`. Skill phải hỏi bạn chọn phong cách.

## 5. Lỗi thường gặp

| Thông báo | Cách sửa |
| :--- | :--- |
| `Không thấy ...motion-studio-0.4.1.zip` | Chép tệp zip vào thư mục ở bước 2 |
| `Sai mã SHA-256` | Tệp tải hỏng hoặc khác bản. Tải lại bản 0.4.1 |
| `Đã cài ở ...motion-studio` | Script không ghi đè. Gỡ theo bước 6 rồi chạy lại |
| Không thấy FFmpeg khi dựng | Mở phiên Claude Code mới, vì hook chỉ chạy lúc mở phiên |

Mới chạy thử trên Claude Code, chưa thử trên Codex, OpenCode và Antigravity.

## 6. Gỡ

Trong `.agents/skills/motion-studio` và `.claude/skills/motion-studio`, xóa mọi thứ trừ thư mục `setup`. Hook tự bỏ qua khi không có skill.
