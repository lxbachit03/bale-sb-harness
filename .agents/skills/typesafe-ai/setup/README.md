# Cài đặt typesafe-ai

Skill không cần cài gói. Nó cần khóa `TYPESAFE_API_KEY`; thiếu khóa thì skill báo và dùng cách dự phòng.

## 1. Cần có trước

Một khóa từ tài khoản TypeSafe của bạn. Bạn tự nhập khóa; đừng dán vào chat và đừng ghi vào tệp trong repo.

## 2. Lưu khóa

Lệnh này lưu khóa vào biến môi trường của tài khoản Windows và không để lại khóa trong lịch sử lệnh:

```powershell
$k = Read-Host 'Khoa' -AsSecureString; [Environment]::SetEnvironmentVariable('TYPESAFE_API_KEY', [Net.NetworkCredential]::new('', $k).Password, 'User'); Remove-Variable k
```

Mở lại Claude Code để nhận khóa.

## 3. Kiểm tra

Lệnh này in `True` khi đã có khóa và không in giá trị:

```powershell
[bool][Environment]::GetEnvironmentVariable('TYPESAFE_API_KEY', 'User')
```

## 4. Gỡ

```powershell
[Environment]::SetEnvironmentVariable('TYPESAFE_API_KEY', $null, 'User')
```
