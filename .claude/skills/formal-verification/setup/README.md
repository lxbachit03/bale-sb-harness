# Cài đặt formal-verification

Dùng cho `formal-verification`, `z3-constraints`, `tla-workflows`, `lean-proofs` và `rocq-proofs`. Chỉ cần cài
công cụ của phương pháp bạn dùng.

| Công cụ | Trả lời câu hỏi | Tải về |
| :--- | :--- | :--- |
| Z3 5.1.0, cvc5 1.3.4 | Có tổ hợp nào vi phạm quy tắc không? | 17 MB và 12 MB |
| TLC 1.7.4, cần Java | Có thứ tự sự kiện nào gây lỗi không? | 2 MB, thêm Java |
| Lean 4.36.0 | Tính chất có đúng với mọi đầu vào không? | 616 MB |
| Rocq 9.2, cần Docker | Thuật toán có khớp đặc tả không? | Docker và một ảnh khoảng 1 GB |

## 1. Z3, cvc5 và TLC

```powershell
powershell -ExecutionPolicy Bypass -File .agents/skills/formal-verification/setup/install.ps1
```

Chỉ cần một công cụ thì ghi tên nó, `z3`, `cvc5` hoặc `tla`:

```powershell
powershell -ExecutionPolicy Bypass -File .agents/skills/formal-verification/setup/install.ps1 -Tools z3
```

Script tải về `%USERPROFILE%\.formal-tools` và đặt biến `Z3_EXE`, `CVC5_EXE`, `TLA2TOOLS_JAR` cho tài khoản
Windows của bạn. Nó kiểm mã SHA-256 của mọi tệp.

TLC cần Java:

```powershell
winget install --id EclipseAdoptium.Temurin.21.JRE -e
```

## 2. Lean

```powershell
powershell -ExecutionPolicy Bypass -Command "& ./.agents/skills/formal-verification/setup/install.ps1 -Tools lean"
```

Script giải nén bằng `tar` có sẵn trong Windows 11. Nếu `tar` không đọc được `.zst`, script báo cách làm tay.

## 3. Rocq

```powershell
winget install --id Docker.DockerDesktop -e
```

Mở Docker Desktop, chờ nó chạy xong, rồi tải đúng ảnh mà repo đã dùng:

```powershell
docker pull rocq/rocq-prover@sha256:33926fb3757b2b560c3844157bd64173a26b6d338a256be1ae5eec8df2019025
```

## 4. Kiểm tra

Mở lại PowerShell để nhận biến môi trường. Chạy lệnh ứng với công cụ đã cài:

```powershell
python -I .agents/skills/z3-constraints/scripts/check.py
```

```powershell
java -cp $env:TLA2TOOLS_JAR tlc2.TLC -h
```

```powershell
& $env:LEAN_EXE --version
```

```powershell
docker run --rm --pull=never --network none rocq/rocq-prover@sha256:33926fb3757b2b560c3844157bd64173a26b6d338a256be1ae5eec8df2019025 rocq --version
```

## 5. Gỡ

Xóa `%USERPROFILE%\.formal-tools` và bốn biến `Z3_EXE`, `CVC5_EXE`, `TLA2TOOLS_JAR`, `LEAN_EXE` trong cửa sổ
"Edit environment variables for your account" của Windows.
