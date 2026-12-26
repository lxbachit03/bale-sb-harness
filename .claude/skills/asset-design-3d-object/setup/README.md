# Cài đặt asset-design-3d-object

Cài Blender và Blender MCP, để agent dựng mô hình ngay trong cửa sổ Blender bạn đang xem.

## 1. Cần có trước

Python 3 và Blender; repo đã thử với 5.3.1:

```powershell
winget install --id BlenderFoundation.Blender -e
```

## 2. Cài máy chủ và add-on

```powershell
powershell -ExecutionPolicy Bypass -File .agents/skills/asset-design-3d-object/setup/install.ps1
```

Script tải hai tệp chính thức của Blender Lab (5,5 MB, có kiểm mã SHA-256) và khoảng 18 MB gói Python. Mọi
thứ nằm trong `%USERPROFILE%\.blender-mcp\v1.0.3`. Add-on dùng một hồ sơ riêng, nên Blender bạn mở
hằng ngày không đổi. Base Harness đã khai báo máy chủ trong `.mcp.json`; repo khác phải tự thêm mục đó,
xem [blender-mcp.md](../references/blender-mcp.md).

Đừng cài bản cộng đồng `ahujasid/blender-mcp`: nó gửi dữ liệu sử dụng và từng có lỗ hổng bảo mật.

## 3. Kiểm tra

1. Mở phiên Claude Code mới và chấp nhận máy chủ `blender`.
2. Mở Blender kèm add-on. Cửa sổ dòng lệnh này phải để mở:

   ```powershell
   python -I .claude/skills/asset-design-3d-object/scripts/open_blender_mcp.py
   ```

3. Nhờ agent: `Liệt kê các vật thể trong cảnh Blender đang mở`. Cảnh mới có `Cube`, `Camera` và `Light`.

`PORT IN USE` nghĩa là một cửa sổ Blender khác đã giữ cổng 9876. Dùng cửa sổ đó hoặc đóng nó.

## 4. Gỡ

Xóa `%USERPROFILE%\.blender-mcp\v1.0.3`. Từ chối máy chủ `blender` khi Claude Code hỏi.
