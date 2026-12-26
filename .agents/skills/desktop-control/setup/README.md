# Cài đặt desktop-control

## 1. Cần có trước

Node.js kèm npm.

## 2. Cài

```powershell
npm install -g agent-desktop@1.3.1
```

Với Antigravity, thêm mục `agent-desktop` có `args: ["mcp", "--headed"]` vào `mcp_config.json` của nó. Cách này
dùng chuột và bàn phím thật; đọc [DESKTOP-CONTROL.md](../../../../docs-harness/DESKTOP-CONTROL.md) trước.

## 3. Kiểm tra

```powershell
agent-desktop --version
```

## 4. Gỡ

```powershell
npm uninstall -g agent-desktop
```
