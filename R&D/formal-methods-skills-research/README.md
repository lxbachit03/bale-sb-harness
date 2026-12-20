# Formal Methods trong Harness Repo

**Kết luận đến giai đoạn 12**. Dùng kiểm chứng hình thức khi có một
tính chất cần chứng minh, một tổ hợp khó kiểm tra hoặc một chuỗi sự kiện
có thể sai. Giữ phép đo trên chương trình thật. Kết quả của một mô hình
chỉ áp dụng cho các giả định và miền đã kiểm tra.

- [Cách sử dụng trong công việc](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/README.md#dùng-formal-methods-trong-công-việc)
- [Chọn phương pháp và biết lúc dừng](../../.agents/skills/formal-verification/SKILL.md#decide-the-scope)
- [Quản lý bằng chứng của từng dự án](../../docs-harness/formal-verification/README.md)
- [Lộ trình tạm dừng sau giai đoạn 12](ROADMAP.md)

## Những gì đã kiểm tra

| Giai đoạn | Kết quả và giới hạn | Hồ sơ |
|---|---|---|
| 1 | Đối chiếu Permission Epoch giữa TLA+, Z3, Lean, Rocq và Python. Sửa khác biệt khi cấp lệnh mới. Kết quả áp dụng cho nơi nhận có kiểm tra quyền. | [#174](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-permission-epoch-alignment.md) |
| 2 | Dùng một đầu vào chung để chọn và phối hợp phương pháp. Yêu cầu đầy đủ đi thẳng vào kiểm tra. | [#175](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-formal-verification.md) |
| 3 | Registry theo dõi nguồn, mô hình, công cụ và phụ thuộc đã khai báo. Thay đổi ngoài danh mục cần được xem riêng. | [#176](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-formal-verification-registry.md) |
| 4 | So sánh Registry trước và sau một cải tiến Harness để tách thay đổi mới khỏi vấn đề có sẵn. | [#177](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-improve-harness-formal-verification.md) |
| 5 | Ticket lưu bằng chứng theo tiêu chí chấp nhận. Kiểm tra trạng thái chỉ đọc kết quả đã ghi. | [#178](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-ticket-and-harness-formal-verification.md) |
| 6 | Thử trên một Consumer Repo. Mỗi dự án quản lý riêng mô hình và bằng chứng trong Git, ngoài vùng đồng bộ Harness. | [#179](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-consumer-formal-verification-pilot.md) · [#180](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-consumer-registry-ownership.md) |
| 7 | Đánh giá khả năng tích hợp CI trên 19 tình huống. Chưa bật pipeline hay điều kiện chặn merge. | [#181](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-formal-verification-ci-pilot.md) |
| 8 | Đối chiếu mô hình Quantity và Discount với C# của YGZ. Phân biệt lỗi cập nhật số lượng và sai lệch đơn vị, giới hạn, kiểu giảm. | [#182](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1214-ygz-coupon-formal-verification.md) · [Dữ liệu](research_notes/ygz-coupons/README.md) |
| 9 | Ticket Quantity kết hợp mã, quyền Worker và nghiệm thu. Có bản sửa đạt phép đo nhưng sửa vượt phạm vi. | [#183](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-coupon-ticket-replay.md) · [Dữ liệu](research_notes/ygz-coupon-ticket/README.md) |
| 10 | Hai cách sửa Discount cục bộ đều thiếu một phần nghĩa vụ xuyên service. Kiểm tra cả đầu vào và kết quả tại nơi sử dụng. | [#184](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-discount-ticket-replay.md) · [Dữ liệu](research_notes/ygz-discount-ticket/README.md) |
| 11 | Qua 22 tình huống mỗi chế độ, Basket nhận yêu cầu chưa đủ để kết luận đã tạo đơn. Bản cải tiến tiếp theo đạt 15 tình huống về Pending, phục hồi giỏ và đối soát Held. | [#185](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-coupon-lifecycle.md) · [#186](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-pending-checkout-recovery.md) · [Vòng đời](research_notes/ygz-coupon-lifecycle/README.md) · [Phục hồi](research_notes/ygz-checkout-recovery/README.md) |
| 12 | Sáu Agent trong ba cặp đều đạt 2.354/2.354 ca từ bản nháp. Rà soát với Z3 và cvc5 bổ sung ba mô hình. Thời gian trung vị tăng từ 86,3 lên 167,7 giây. | [#187](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1215-ygz-formal-methods-controlled-trial.md) · [Đối chứng](research_notes/ygz-agent-comparison/README.md) |

## Ý nghĩa khi sử dụng

- **Coding.** Với số tiền, kiểm tra đơn vị, làm tròn, giới hạn và thứ tự
  phá hòa. Với luồng bất đồng bộ, theo dõi cả trạng thái sau retry hoặc
  phản hồi muộn tại service lưu kết quả.
- **AI Agent.** Đối chiếu hành động thật với quyền, mục tiêu và phiên
  cấp quyền. Khi bàn giao, giữ cùng phiên bản nguồn và tiêu chí chấp nhận.
- **Harness.** Xem phạm vi, độ mới và kết luận đã ghi riêng biệt.
  Một bằng chứng còn khớp nguồn vẫn có thể ghi nhận thất bại.
  Cần xác nhận lại khi đầu vào liên quan thay đổi.

Đây là tổng kết thí nghiệm. Các bản vá YGZ và chính sách làm tròn trong
R&D chưa được triển khai. Giai đoạn 12 chỉ đo bước rà soát trên một
ticket đã đạt điểm tối đa. Chưa có cơ sở để kết luận về năng suất,
khả năng tìm lỗi trên dự án khác hoặc lợi ích của kiểm chứng từ bước
thiết kế. Các phương pháp và kết quả ở trên không tạo thêm quyền cho Agent.
