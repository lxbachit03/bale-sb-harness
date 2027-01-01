# Quy tắc nghiệp vụ cần kiểm

**Trạng thái:** khung mẫu, chờ User chọn. Năm quy tắc và bốn yếu tố dưới đây là
**ví dụ** lấy từ báo cáo nghiên cứu FRD. Đây chưa phải danh sách đầy đủ của 158
nhóm AC.

- **Ticket:** 01-sample-ticket, chưa có `ticket.md`.
- **Đã đọc cho ví dụ này:** một phần [báo cáo nghiên cứu FRD](../prd-research/frd-package-with-multi-currency-research.md).
- **Chưa đọc:** PDF gốc, spreadsheet và Figma được FRD dẫn tới. Không có mã nguồn
  WeMasterTrade, nên chưa quy tắc nào được đối chiếu với mã.

## 1. Quy tắc

Nguồn ghi một trong ba loại: **Nêu rõ** (FRD, AC), **Suy ra** (mã nguồn, kèm
`file:dòng`), **Giả định** (Agent đề xuất).

| # | Nhóm | Quy tắc | Có thể sai thế nào | Nguồn |
| --- | --- | --- | --- | --- |
| 1 | Tiền | Số USD của một giao dịch đã tạo không đổi khi Admin sửa tỷ giá | Màn hình tính lại bằng tỷ giá mới, làm lệch doanh thu cũ | Nêu rõ: [AC-29-02](../prd-research/frd-package-with-multi-currency-research.md#ac-29-02), trang 90 |
| 2 | Tiền | Mỗi yêu cầu rút lợi nhuận chỉ được trả một lần, đúng số USD trader đã thấy khi gửi | Admin sửa tỷ giá giữa lúc gửi và lúc duyệt, hoặc yêu cầu được duyệt hai lần | Nêu rõ cách quy đổi: [AC-16-04](../prd-research/frd-package-with-multi-currency-research.md#ac-16-04), trang 53–54. Giả định: "một lần" và "đúng số đã thấy" |
| 3 | Tài khoản | Phase 2 và tài khoản funded giữ currency của phase 1 | Currency bị xóa trước khi trader lên phase | Nêu rõ: [AC-11-01](../prd-research/frd-package-with-multi-currency-research.md#ac-11-01), trang 40–41 |
| 4 | Đơn mua | Tắt một currency thì chặn checkout mới, nhưng giao dịch đang chờ vẫn hoàn tất | Admin tắt currency đúng lúc trader bấm thanh toán | Nêu rõ: [AC-17-04](../prd-research/frd-package-with-multi-currency-research.md#ac-17-04), trang 57–58 |
| 5 | Cấu hình | Tỷ giá luôn lớn hơn 0 và không quá 100.000; USD luôn bằng 1 | Tỷ giá 0 hoặc trống lọt vào phép chia | Nêu rõ: [AC-18-03](../prd-research/frd-package-with-multi-currency-research.md#ac-18-03), [AC-18-04](../prd-research/frd-package-with-multi-currency-research.md#ac-18-04), trang 62–63 |
| `<n>` | `<nhóm>` | `<quy tắc bằng lời nghiệp vụ>` | `<tình huống làm sai>` | `<Nêu rõ, Suy ra hoặc Giả định: nguồn>` |

**Test hoặc review là đủ:** 5.

## 2. Yếu tố bên ngoài

Bằng chứng ghi **Đã thấy** (kèm `file:dòng`) hoặc **Cần kiểm tra** (kèm cách kiểm).
Ví dụ này không có mã nguồn, nên mọi dòng đều là Cần kiểm tra.

| # | Nhóm | Yếu tố | Quy tắc | Chuyện gì xảy ra | Bằng chứng |
| --- | --- | --- | --- | --- | --- |
| A | Môi trường | Nhiều máy chủ giữ bản nhớ đệm tỷ giá riêng | 1, 2 | Hai request gần nhau dùng hai tỷ giá | Cần kiểm tra: cấu hình cache và số instance |
| B | Dữ liệu trong database | Giao dịch cũ chưa lưu currency hoặc tỷ giá | 1, 3 | Không quy đổi được, hoặc bị coi nhầm là USD | Cần kiểm tra: đếm giao dịch trống hai cột này. Liên quan [Q-07](../prd-research/frd-package-with-multi-currency-research.md#q-07) |
| C | Bên thứ ba | Cổng thanh toán báo kết quả trễ hoặc hai lần | 1, 4 | Currency đã tắt khi thông báo đến, hoặc tạo hai giao dịch | Cần kiểm tra: tài liệu callback của cổng thanh toán |
| D | Giữa các service | Lệnh tạo tài khoản MT5 bị gửi lại hoặc thất bại | 3 | Có hai tài khoản phase 2, hoặc sai group | Cần kiểm tra: cách gửi lại và khóa chống trùng |
| `<x>` | `<nhóm>` | `<yếu tố>` | `<số>` | `<hậu quả>` | `<Đã thấy hoặc Cần kiểm tra: nguồn>` |

Nhóm không có yếu tố liên quan: `<ghi tên nhóm, hoặc "không có">`.

## 3. Câu hỏi cần chốt

Tối đa ba câu, chỉ hỏi điều làm thay đổi một quy tắc ở trên. Câu đã có trong báo cáo
nghiên cứu thì dùng lại mã cũ.

| Câu hỏi | Quy tắc | Đề xuất |
| --- | --- | --- |
| [Q-05](../prd-research/frd-package-with-multi-currency-research.md#q-05): yêu cầu rút tiền dùng tỷ giá lúc gửi hay lúc duyệt? | 2 | Lúc gửi, để trader nhận đúng số đã thấy |
| [Q-08](../prd-research/frd-package-with-multi-currency-research.md#q-08): giao dịch được coi là đang chờ từ lúc nào? | 4 | Từ lúc hệ thống tạo giao dịch |
| [Q-10](../prd-research/frd-package-with-multi-currency-research.md#q-10): phase sau dùng group nào khi currency đã bị xóa? | 3 | Group đã lưu lúc mua gói |

## 4. Lựa chọn của User

**Agent đề xuất kiểm:** 1, 2, 3, 4, vì chúng phụ thuộc vào thứ tự sự kiện.

- **Ngày trả lời:** `<YYYY-MM-DD>`
- **Số được chọn:** `<ví dụ: 1, 2>`
- **Quy tắc cần sửa hoặc bổ sung:** `<nội dung>`
- **Trả lời câu hỏi:** `<mã câu hỏi và câu trả lời>`

Chưa có trả lời thì dừng tại đây. Có trả lời rồi, mô hình đặt trong
[models/](models/README.md) và kết quả ghi vào [results.md](results.md).
