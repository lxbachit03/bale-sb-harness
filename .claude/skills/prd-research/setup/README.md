# Cài đặt prd-research

Chỉ cần khi đối chiếu báo cáo với tệp PDF. Thiếu hai gói này thì agent kiểm tra PDF bằng tay.

## 1. Cần có trước

Python 3.9 trở lên.

## 2. Cài

```powershell
python -m pip install pypdf pdfplumber
```

## 3. Kiểm tra

Lệnh đúng không báo lỗi:

```powershell
python -I -c "import pypdf, pdfplumber"
```

## 4. Gỡ

```powershell
python -m pip uninstall pypdf pdfplumber
```
