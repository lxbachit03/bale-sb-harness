# Lộ trình nghiên cứu Formal Methods cho Harness Repo

**Tạm dừng theo yêu cầu ngày 15/12/2026.** Giai đoạn 12 đã hoàn thành
ở `070f14a`. Chỉ tiếp tục khi người dùng yêu cầu. Điểm tiếp theo là
**giai đoạn 13**. Đây là tài liệu nghiên cứu, không phải kế hoạch đang chạy.

Việc chuẩn hóa để sử dụng ngay dựa trên [kết quả đến giai đoạn 12](README.md).
Giai đoạn 18 sẽ xem lại quyết định đó khi có thêm bằng chứng.
CI ở mức đánh giá của [giai đoạn 7](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-formal-verification-ci-pilot.md).
Lộ trình này không cấp quyền triển khai, commit hay chạy các giai đoạn sau.

## Mốc đối chiếu đã có

[Giai đoạn 12](research_notes/ygz-agent-comparison/README.md) dùng YGZ
`b144931bfda55938676845ccfbb282b18b298a9c` cùng bản vá Discount giai đoạn 10.
Sáu phiên Agent đều đạt 2.354/2.354 ca từ bản nháp. Bước rà soát có SMT
tăng thời gian trung vị từ 86,3 lên 167,7 giây và bổ sung ba mô hình.
Chưa đo được khả năng loại lỗi vì điểm đã chạm trần.

## 13 · Phát hiện lỗi được cài kín

Câu hỏi nghiên cứu là liệu Agent dùng Formal Methods có phát hiện thêm lỗi
khó tìm trong cùng thời gian rà soát hay không.

1. Dùng [ticket chia tiền coupon](research_notes/ygz-agent-comparison/ticket.md)
   làm điểm khởi đầu. Chuẩn bị các biến thể sai và một bản đúng để đo báo nhầm.
   Chọn lỗi mới. Giữ đáp án, bộ chấm và lịch sử giải ngoài thư mục Agent.
2. Trước khi chạy, chốt biến thể, tiêu chí, cách tính thời gian và quy tắc
   xử lý khi hết giờ. Giữ cùng đặc tả, nguồn, công cụ quan sát, mô hình Agent
   và ngân sách cho mỗi cặp. Phân nhóm ngẫu nhiên giữa các phiên mới.
3. Nhóm A rà soát thông thường. Nhóm B được dùng `$formal-verification`.
   Cả hai nhận cùng bản vá trong mỗi cặp. Thu nhận xét trước khi tiết lộ kết quả.
4. Đối chiếu từng phát hiện với hành vi C#. Đếm lỗi đúng kèm đầu vào tái hiện,
   lỗi bỏ sót, báo nhầm và thời gian tới lỗi đúng đầu tiên. Ghi riêng lượt
   hết giờ, công cụ không chạy được và chi phí nếu đo được.

Sản phẩm dự kiến là bộ đối chứng chạy lại được, kết quả theo cặp và giới hạn
kết luận. Dùng [giao thức cũ](research_notes/ygz-agent-comparison/protocol.md)
để tham khảo. Giai đoạn 13 đo phát hiện lỗi trên mã có sẵn.

## 14 · Ngăn lỗi từ thiết kế

Đề xuất ticket mới về hủy Checkout đang xử lý trên YGZ. Chốt trước quy tắc
khi hủy và xác nhận đơn đến gần nhau. Xét xác nhận muộn, hủy trùng, hoàn coupon
khi đơn vẫn được tạo và thay đổi lệch giữa Basket, Discount và Ordering.
Dùng [thí nghiệm phục hồi](research_notes/ygz-checkout-recovery/README.md)
làm mốc tham khảo.

| Nhóm | Trình tự |
|---|---|
| A | Yêu cầu → viết mã → rà soát |
| B | Yêu cầu → viết mã → kiểm chứng hình thức → rà soát |
| C | Yêu cầu → kiểm chứng hình thức → viết mã → rà soát |

Dùng TLA+ cho thứ tự sự kiện và Z3 cho điều kiện hủy hoặc hoàn coupon.
So sánh lỗi ở bản đầu, số lần làm lại, lỗi còn lại và tổng thời gian.
Đối chiếu cả ba nhóm trên cùng tập lịch sử thực thi.

## 15 · Thay đổi yêu cầu và phát hiện hồi quy

Thử yêu cầu giả định cho phép nhiều coupon trên một đơn. Lưu báo cáo Registry
trước thay đổi. Đối chiếu mô hình bị ảnh hưởng, bằng chứng hết hiệu lực,
xung đột với quy tắc cũ và các kết quả có thể dùng lại. Đo cả thay đổi bị bỏ
sót ngoài Registry lẫn lượt kiểm chứng lại không cần thiết.

## 16 · Phối hợp nhiều Agent

Trong một thử nghiệm được phép, Coordinator chia việc cho ba Worker phụ trách
Basket, Discount và Ordering. Reviewer kiểm tra toàn tuyến. So sánh khi có và
không có đặc tả hình thức chung. Đo số sai lệch tại ranh giới service, lần
làm lại và việc bàn giao bằng chứng đúng phiên bản. Giữ nguyên quyền của từng vai.

## 17 · Kiểm tra khả năng áp dụng ở dự án khác

Chọn một Consumer Repo ngoài YGZ khi tiếp tục. Dùng Registry riêng, mô hình
và quan sát của dự án đó. Kiểm tra khả năng tái hiện từ bản Git sạch, chi phí
chuyển đổi, lỗi phát hiện được và giới hạn tái sử dụng. Tách kết quả theo dự án.

## 18 · Đánh giá lại cách áp dụng trong Harness

Tổng hợp kết quả các giai đoạn đã thực hiện. Xác định khi nào kiểm tra thông
thường là đủ, khi nào cần Z3, TLA+, Lean hoặc Rocq và khi nào nên dừng.
Đối chiếu kết luận với hướng dẫn đang dùng trong `$formal-verification`,
`$ticket-solving`, `$improve-harness` và `$harness-check`.
Chỉ đề xuất thay đổi có bằng chứng cho từng loại công việc.
Ghi riêng các câu hỏi còn mở và phần không đủ dữ liệu để kết luận.
