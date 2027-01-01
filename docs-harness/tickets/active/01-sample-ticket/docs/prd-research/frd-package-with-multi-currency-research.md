# Gói giao dịch đa tiền tệ · Nghiên cứu FRD với MarkItDown

**Trader chọn tiền tệ cho gói MT5. Số dư và phí dùng đồng tiền của gói, số tiền phải trả tùy phương thức thanh toán. Ví và khoản chi trả cuối cùng vẫn dùng USD.**

**97** trang PDF · **31** user story · **158** nhóm AC · **205** đoạn trích · **16** câu hỏi chờ

**Nguồn** [FRD_Package with multi currency.pdf](../../FRD_Package%20with%20multi%20currency.pdf) · SHA-256: 6830f91d184088303b66858e72c7531fbfa65b851519be8bdc453c93ca08c392

**Kiểm tra lại ngày 31/12/2026.** [Xem bản HTML có bộ lọc](frd-package-with-multi-currency-research.html) · [Báo cáo gốc](frd-package-with-multi-currency-research-baseline.md).

Bìa ghi 1.0. Bảng sửa đổi có 1.1 cho gói 1-Phase nhưng chưa có ngày phát hành. Cần BA chốt bản áp dụng ở Q-11. Xem [trang 1](../../FRD_Package%20with%20multi%20currency.pdf#page=1), [trang 2](../../FRD_Package%20with%20multi%20currency.pdf#page=2).

Mẫu chưa có ticket.md, người phụ trách, DoD hay mã nguồn WeMasterTrade. Phân công dưới đây là đề xuất từ FRD. Chưa có bằng chứng về API, mã triển khai hoặc kết quả chạy thật.

[Phạm vi](#pham-vi) · [Công thức và ví dụ](#doi-soat) · [Các điểm dễ đọc sai](#bang-chung) · [Phân công](#phan-cong) · [16 câu hỏi](#hoi-dap) · [Tra 158 AC](#tieu-chi) · [Cách đối chiếu](#phuong-phap)

<a id="pham-vi"></a>

## Phạm vi

Áp dụng cho MT5 Instant, 2-Phase và 1-Phase. Admin quản lý tỷ giá thủ công, danh sách tiền và group theo gói. Trader chọn gói và thanh toán. Vận hành cần đối soát tiền gốc, USD quy đổi và tiền thực thu. Phần đối soát là tác động dự kiến. Xem [trang 3](../../FRD_Package%20with%20multi%20currency.pdf#page=3), [trang 4](../../FRD_Package%20with%20multi%20currency.pdf#page=4).

Ngoài phạm vi đợt này có tỷ giá thị trường tự động, thay đổi đồng tiền chi trả và luồng mua đa tiền tệ cho cTrader. Mục 7.5 vẫn nêu giao diện cTrader chỉ chọn USD. Xem Q-02 và [trang 4](../../FRD_Package%20with%20multi%20currency.pdf#page=4), [trang 19](../../FRD_Package%20with%20multi%20currency.pdf#page=19).

<a id="doi-soat"></a>

## Công thức và ví dụ

Ký hiệu r(C) là số đơn vị tiền C cho 1 USD. Với USD, r = 1. Giữ nguyên đơn vị của từng thành phần trước khi cộng.

- **Quy đổi** — Từ USD sang C, nhân r(C). Từ C về USD, chia r(C). Nếu trùng đồng tiền phương thức, giữ nguyên số tiền tương đương. Khi cần đồng tiền thứ ba, đổi qua USD rồi nhân tỷ giá Country. [trang 29](../../FRD_Package%20with%20multi%20currency.pdf#page=29), [trang 38](../../FRD_Package%20with%20multi%20currency.pdf#page=38), [trang 60](../../FRD_Package%20with%20multi%20currency.pdf#page=60), [trang 92](../../FRD_Package%20with%20multi%20currency.pdf#page=92).

- **Tùy chỉnh** — Giảm cố định bằng USD nhân r(C). Giảm theo phần trăm giữ nguyên tỷ lệ. Với 1-Phase, Fee = Initial Balance × X và Original Fee = Fee + Fee × Original Fee %. [trang 25](../../FRD_Package%20with%20multi%20currency.pdf#page=25), [trang 26](../../FRD_Package%20with%20multi%20currency.pdf#page=26).

- **Checkout** — Bảng tùy chỉnh ghi Fee − Discount Amount. Mô tả giao dịch ghi số đã trả sau giảm giá và phí xử lý. Đối chiếu Q-06 trước khi tính tiền. [trang 18](../../FRD_Package%20with%20multi%20currency.pdf#page=18), [trang 23](../../FRD_Package%20with%20multi%20currency.pdf#page=23), [trang 26](../../FRD_Package%20with%20multi%20currency.pdf#page=26), [trang 90](../../FRD_Package%20with%20multi%20currency.pdf#page=90), [trang 92](../../FRD_Package%20with%20multi%20currency.pdf#page=92).

- **Hoàn tiền** — Ở Funded 2-Phase, cộng phí hoàn theo tỷ lệ với Profit Share. Ở 1-Phase, công thức Profit Share chỉ lấy một pha. Đối chiếu Q-05 và Q-16. [trang 45](../../FRD_Package%20with%20multi%20currency.pdf#page=45), [trang 46](../../FRD_Package%20with%20multi%20currency.pdf#page=46), [trang 47](../../FRD_Package%20with%20multi%20currency.pdf#page=47), [trang 48](../../FRD_Package%20with%20multi%20currency.pdf#page=48), [trang 49](../../FRD_Package%20with%20multi%20currency.pdf#page=49).

- **Lợi nhuận** — Kiểm tra ngưỡng trước khi tính. Net Profit to Receive = Available Profit × Profit Share Rate. Đối chiếu riêng giá trị chia tỷ giá để ghi USD vào ví. [trang 53](../../FRD_Package%20with%20multi%20currency.pdf#page=53), [trang 54](../../FRD_Package%20with%20multi%20currency.pdf#page=54), [trang 83](../../FRD_Package%20with%20multi%20currency.pdf#page=83), [trang 84](../../FRD_Package%20with%20multi%20currency.pdf#page=84), [trang 85](../../FRD_Package%20with%20multi%20currency.pdf#page=85).

Năm trường hợp dưới đây giữ đúng quan hệ hàng và cột. Dấu chấm tách hàng nghìn và dấu phẩy chỉ phần thập phân. Xem bảng gốc ở [trang 92](../../FRD_Package%20with%20multi%20currency.pdf#page=92).

| Gói / phương thức | Số tiền | Tỷ giá gói | Quy USD | Tiền trả | Tỷ giá Country | Tương đương | Tiền số dư |
| --- | --- | --- | --- | --- | --- | --- | --- |
| USD / USD | 30 USD | 1 | 30 USD | USD | — | 30 USD | USD |
| EUR / USD | 30 EUR | 0,8 | 37,5 USD | USD | — | 37,5 USD | EUR |
| JPY / JPY | 4.500 JPY | 150 | 30 USD | JPY | — | 4.500 JPY | JPY |
| EUR / VND | 30 EUR | 0,8 | 37,5 USD | VND | 26.000 | 975.000 VND | EUR |
| USD / VND | 30 USD | 1 | 30 USD | VND | 26.000 | 780.000 VND | USD |

Ví dụ hàng 4. Gói 30 EUR dùng tỷ giá 0,8 nên tương ứng 37,5 USD. Thanh toán bằng VND cho ra 975.000 VND ở tỷ giá 26.000. Số dư tài khoản vẫn tính bằng EUR.

<a id="bang-chung"></a>

## Các điểm dễ đọc sai

- [trang 16](../../FRD_Package%20with%20multi%20currency.pdf#page=16), [trang 21](../../FRD_Package%20with%20multi%20currency.pdf#page=21) — Giữ phần yêu cầu hiển thị danh sách. Phân biệt phần giới hạn hai dòng và tương tác +More/Less bị gạch. [Q-13](#q-13)

- [trang 20](../../FRD_Package%20with%20multi%20currency.pdf#page=20), [trang 22](../../FRD_Package%20with%20multi%20currency.pdf#page=22), [trang 25](../../FRD_Package%20with%20multi%20currency.pdf#page=25) — Ảnh 2-Phase cho ví dụ 12,500 thành 13,000. Mục 1-Phase quy định số nguyên là bội của 1.000. Kiểm tra từng luồng. [Q-03](#q-03)

- [trang 45](../../FRD_Package%20with%20multi%20currency.pdf#page=45), [trang 46](../../FRD_Package%20with%20multi%20currency.pdf#page=46), [trang 47](../../FRD_Package%20with%20multi%20currency.pdf#page=47) — Hình trang 47 chỉ tính phần Profit Share, xấp xỉ 1.358,70 USD. Kiểm tra khoản phí hoàn trước khi kết luận tổng tiền. [Q-16](#q-16)

- [trang 51](../../FRD_Package%20with%20multi%20currency.pdf#page=51) — Tooltip dùng 88,256.65 EUR. Ví dụ Initial Balance dùng $30,000 trong ảnh và 10,000 USD ở phần chữ. [Q-15](#q-15)

- [trang 55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [trang 56](../../FRD_Package%20with%20multi%20currency.pdf#page=56), [trang 57](../../FRD_Package%20with%20multi%20currency.pdf#page=57) — Status và Active cũ bị gạch tại Currency List. Xem hai công tắc Display và kiểm tra độc lập trạng thái của từng gói. [Q-14](#q-14)

- [trang 70](../../FRD_Package%20with%20multi%20currency.pdf#page=70), [trang 74](../../FRD_Package%20with%20multi%20currency.pdf#page=74), [trang 81](../../FRD_Package%20with%20multi%20currency.pdf#page=81), [trang 82](../../FRD_Package%20with%20multi%20currency.pdf#page=82), [trang 87](../../FRD_Package%20with%20multi%20currency.pdf#page=87) — Số mục 7.22, 7.25 và 7.28 xuất hiện lệch nhóm. User story 7.25.1 nói về cấu hình gói, còn các AC cùng mục nói về Profit Request. [Q-11](#q-11)

<a id="phan-cong"></a>

## Phân công

Đọc từng AC theo thứ tự từ hành vi cần kiểm tra đến câu hỏi còn mở và nguyên văn BA. Mã AC do báo cáo đặt. Tên lớp thể hiện đề xuất theo trách nhiệm dưới đây. Khi triển khai, kiểm tra từng đề xuất bằng mã và hợp đồng trên nhánh thực tế. Câu Q-01 áp dụng cho toàn bộ 158 nhóm.

| Lớp | Phần việc dự kiến | Bằng chứng cần có |
| --- | --- | --- |
| FE | Chọn đồng tiền, biểu mẫu, đơn vị hiển thị, cảnh báo và bản nháp. | Thiết kế đã duyệt, trạng thái màn hình và dữ liệu nhận từ API. |
| Backend | Kiểm tra điều kiện, tính tiền, ghi tỷ giá giao dịch và điều phối yêu cầu. | Hợp đồng API, mô hình dữ liệu và quy tắc làm tròn. |
| Internal Service | Tài khoản giao dịch, ví, thanh toán, email, chứng chỉ hoặc hệ thống nhận dữ liệu. | Hợp đồng tích hợp và ranh giới trách nhiệm đã xác nhận. |

<a id="hoi-dap"></a>

## 16 câu hỏi

Giữ mã Q-01 đến Q-12 của báo cáo gốc. Q-13 đến Q-16 là câu hỏi bổ sung sau khi đối chiếu trực quan. Mỗi mã dưới đây là một điểm chờ. Chưa gán mã U vì chưa có ticket.

<a id="q-01"></a>

### Q-01 — Xác nhận phân công lớp

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Đội nào phụ trách FE, Backend và từng dịch vụ nội bộ cho các AC đã đánh dấu? Ranh giới API và sự kiện nằm ở đâu?

**Bằng chứng / giới hạn:** Ví dụ này giả định không có mã nguồn WeMasterTrade. Đối chiếu kiến trúc và code khi áp dụng thật.

**Rủi ro và đề xuất:** Phân công sai có thể bỏ sót hoặc trùng việc. Rà từng nhóm AC và hợp đồng với các đội liên quan.

**AC ví dụ:** [AC-01-01](#ac-01-01), [AC-13-02](#ac-13-02), [AC-31-03](#ac-31-03).

<a id="q-02"></a>

### Q-02 — Phạm vi cTrader

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Trong đợt này, trang cTrader của trader có cho chọn USD và khóa các tiền tệ khác kèm “Coming soon”, hay chỉ cần chuẩn bị tab quản trị?

**Bằng chứng / giới hạn:** FRD trang 4 loại luồng multicurrency cTrader khỏi release. Trang 19 lại mô tả hành vi hiển thị, và trang 42 liệt kê email cTrader.

**Rủi ro và đề xuất:** Hai cách hiểu làm thay đổi phạm vi giao diện và tích hợp. Xác nhận riêng phần hiển thị và phần xử lý.

**AC liên quan:** [AC-05-01](#ac-05-01), [AC-11-03](#ac-11-03).

<a id="q-03"></a>

### Q-03 — Balance nhập hay chỉ đọc

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Trader có được nhập Balance khi tùy chỉnh gói không? Nếu được, khi đổi tiền có giữ nguyên giá trị số và kiểm tra lại giới hạn không?

**Bằng chứng / giới hạn:** Các bảng trang 17, 22, 25–26 ghi read-only nhưng cũng mô tả user nhập và giữ giá trị khi đổi currency.

**Rủi ro và đề xuất:** Thiết kế ô nhập và điều kiện kiểm tra có thể lệch nhau. Đối chiếu luồng nhập thực tế với BA, kể cả ví dụ trang 20.

**AC liên quan:** [AC-04-02](#ac-04-02), [AC-06-02](#ac-06-02), [AC-07-02](#ac-07-02).

<a id="q-04"></a>

### Q-04 — Currency hiển thị và tiền payout

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Số tiền theo đồng tiền tài khoản trong tooltip chỉ là giá trị tham chiếu, còn ví thực nhận USD trong mọi trường hợp đúng không?

**Bằng chứng / giới hạn:** Trang 4, 54 quy định settlement USD. Tooltip trên trang 17, 21 và 25 dễ hiểu là payout theo currency đã chọn.

**Rủi ro và đề xuất:** Trader có thể hiểu sai số tiền thực nhận. Thống nhất cách ghi đơn vị hiển thị và đơn vị thanh toán trên tooltip.

**AC ví dụ:** [AC-04-01](#ac-04-01), [AC-16-05](#ac-16-05), [AC-25-06](#ac-25-06).

<a id="q-05"></a>

### Q-05 — Tỷ giá và làm tròn

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Hoàn tiền và yêu cầu lợi nhuận dùng tỷ giá lúc checkout, lúc lập yêu cầu hay lúc duyệt hoặc chi trả? Làm tròn ở bước nào, theo cách nào và giữ bao nhiêu số lẻ cho mỗi đồng tiền?

**Bằng chứng / giới hạn:** Trang 90, 93 yêu cầu snapshot tỷ giá tại checkout cho transaction. Trang 46, 49, 53, 83 chỉ dẫn Currency Rate và một số chỗ ghi khoảng 2 chữ số.

**Rủi ro và đề xuất:** Sai thời điểm hoặc thứ tự làm tròn làm lệch tiền. Nhờ BA và Finance chốt ví dụ cho JPY, EUR và USD.

**AC ví dụ:** [AC-08-01](#ac-08-01), [AC-10-05](#ac-10-05), [AC-29-04](#ac-29-04).

<a id="q-06"></a>

### Q-06 — Processing fee trong checkout

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Checkout Amount dùng để tính giảm giá, hoa hồng, ví và giao dịch có bao gồm processing fee không? Phí được cộng ở bước nào?

**Bằng chứng / giới hạn:** Trang 18, 23, 26 mô tả Fee – Discount. Trang 90 và 92 mô tả Checkout amount sau discount và processing fee.

**Rủi ro và đề xuất:** Cộng thiếu hoặc hai lần có thể làm lệch đối soát. Thống nhất bảng tính từng bước với một giao dịch có giảm giá và phí xử lý.

**AC ví dụ:** [AC-04-03](#ac-04-03), [AC-07-06](#ac-07-06), [AC-29-04](#ac-29-04).

<a id="q-07"></a>

### Q-07 — Hiển thị USD và dữ liệu cũ

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Khi Amount là USD, giao diện trader ghi “-” còn Back Office lặp giá trị USD có chủ đích không? Giao dịch cũ không gắn gói có Balance Currency là USD hay “—”?

**Bằng chứng / giới hạn:** Trang 29, 34, 38 khác cách hiển thị tại trang 90–91. Trang 91 đồng thời nêu fallback USD cho giao dịch cũ và “—” khi không có package.

**Rủi ro và đề xuất:** Các màn hình có thể hiển thị khác nhau sau chuyển đổi. Xác nhận riêng từng loại giao dịch và trường hiển thị.

**AC liên quan:** [AC-08-04](#ac-08-04), [AC-09-04](#ac-09-04), [AC-10-04](#ac-10-04), [AC-29-02](#ac-29-02), [AC-29-03](#ac-29-03), [AC-29-04](#ac-29-04).

<a id="q-08"></a>

### Q-08 — Vô hiệu hóa currency và giao dịch đang xử lý

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** USD có bắt buộc bật cả hai công tắc hiển thị không? Từ thời điểm nào giao dịch ở trạng thái chờ được tiếp tục khi đồng tiền bị tắt hoặc xóa?

**Bằng chứng / giới hạn:** Trang 57–59 mô tả pending vẫn dùng currency, chặn checkout mới và câu USD “cannot be deleted and Inactive 2 toggle”.

**Rủi ro và đề xuất:** Thao tác quản trị có thể làm gián đoạn giao dịch. Kiểm tra một lượt trước và một lượt sau khi tắt đồng tiền.

**AC liên quan:** [AC-17-03](#ac-17-03), [AC-17-04](#ac-17-04), [AC-17-05](#ac-17-05), [AC-17-06](#ac-17-06).

<a id="q-09"></a>

### Q-09 — Lưu Supported Currency

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Khi thêm đồng tiền vào gói, “create a record” tạo bản nháp trên FE hay ghi vào cơ sở dữ liệu ngay? Thao tác sửa chỉ ghi dữ liệu khi lưu gói đúng không?

**Bằng chứng / giới hạn:** Trang 64–66, 68–69 và 71–73 mô tả Add, Edit chỉ FE và Save package cùng lúc.

**Rủi ro và đề xuất:** Hủy hoặc lưu lỗi có thể để lại dữ liệu dở dang. Xác nhận thời điểm ghi và cách hủy bản nháp.

**AC liên quan:** [AC-19-02](#ac-19-02), [AC-19-03](#ac-19-03), [AC-19-04](#ac-19-04), [AC-20-02](#ac-20-02), [AC-20-03](#ac-20-03), [AC-20-04](#ac-20-04), [AC-21-03](#ac-21-03), [AC-21-04](#ac-21-04), [AC-21-05](#ac-21-05).

<a id="q-10"></a>

### Q-10 — Group khi nâng phase

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Nếu đồng tiền đã bị xóa khỏi cấu hình, giai đoạn tiếp theo dùng group lúc mua, group của giai đoạn trước hay group khác?

**Bằng chứng / giới hạn:** Trang 40–41, 43 ghi “stored and use this group” nhưng không xác định nơi lưu và thời điểm chốt.

**Rủi ro và đề xuất:** Có thể tạo nhầm tài khoản hoặc không tạo được. Chốt thời điểm lưu group và cách xử lý khi thiếu dữ liệu.

**AC liên quan:** [AC-11-01](#ac-11-01), [AC-12-02](#ac-12-02).

<a id="q-11"></a>

### Q-11 — Phiên bản, đánh số và tài liệu phụ thuộc

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Bản 1.0 hay 1.1 được duyệt? BA xác nhận giúp các mục 7.22, 7.25, 7.28 bị lệch số và phiên bản các tài liệu được dẫn chiếu.

**Bằng chứng / giới hạn:** Trang 1–2, 70–74, 81–82, 87. Nhiều AC tham chiếu tài liệu, Figma và spreadsheet ngoài PDF chưa được kiểm tra.

**Rủi ro và đề xuất:** Dùng nhầm phiên bản có thể bỏ sót yêu cầu. Đối chiếu bản được duyệt và phần kế thừa trước khi triển khai.

**AC ví dụ:** [AC-01-03](#ac-01-03), [AC-21-01](#ac-21-01), [AC-31-03](#ac-31-03).

<a id="q-12"></a>

### Q-12 — Clone cấu hình USD sang currency mới

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Khi sao chép cấu hình USD sang đồng tiền mới, giữ giá trị số hay quy đổi các trường tiền theo tỷ giá? Admin cần kiểm tra lại trường nào?

**Bằng chứng / giới hạn:** Trang 74, 78 và 81 yêu cầu clone cấu hình USD nhưng không quy định chuyển đổi các giá trị tiền.

**Rủi ro và đề xuất:** Giới hạn và phí có thể sai đơn vị. Nhờ BA và Finance xác định cách khởi tạo từng trường với một ví dụ cụ thể.

**AC liên quan:** [AC-22-01](#ac-22-01), [AC-23-01](#ac-23-01), [AC-24-01](#ac-24-01).

<a id="q-13"></a>

### Q-13 — Giới hạn dòng trên web

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Sau các nét gạch ở trang 16 và 21, web còn giới hạn hai dòng hoặc dùng nút “+More” và “Less” không?

**Bằng chứng / giới hạn:** Phần “Display the all currency list” còn nguyên. Nét gạch bắt đầu từ “in a maximum of”.

**Rủi ro và đề xuất:** Rủi ro ẩn mất lựa chọn. Đối chiếu thiết kế web mới và kiểm tra danh sách dài.

**AC liên quan:** [AC-04-01](#ac-04-01), [AC-06-01](#ac-06-01).

<a id="q-14"></a>

### Q-14 — Trạng thái theo màn hình và theo gói

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Khi lọc gói, cần kết hợp ACTIVE ở cấp nào với từng công tắc hiển thị của Currency List?

**Bằng chứng / giới hạn:** Trang 55–57 ghi hai công tắc thay cho Status ở Currency List. Trang 16, 21, 25 và các mục Supported Currency còn dùng ACTIVE.

**Rủi ro và đề xuất:** Rủi ro lọc nhầm gói. Yêu cầu BA duyệt bảng tổ hợp hai công tắc và trạng thái của gói.

**AC liên quan:** [AC-01-01](#ac-01-01), [AC-02-01](#ac-02-01), [AC-03-01](#ac-03-01), [AC-04-01](#ac-04-01), [AC-06-01](#ac-06-01), [AC-07-01](#ac-07-01), [AC-17-01](#ac-17-01), [AC-17-02](#ac-17-02), [AC-17-03](#ac-17-03), [AC-19-02](#ac-19-02), [AC-20-02](#ac-20-02), [AC-21-03](#ac-21-03).

<a id="q-15"></a>

### Q-15 — Định dạng Initial Balance

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** Ở Account Info, dùng ký hiệu như “$30,000” hay mã tiền sau giá trị như “10,000 USD”?

**Bằng chứng / giới hạn:** Ảnh và mô tả ở trang 51 dùng hai cách ghi. Tooltip biểu đồ dùng mã EUR.

**Rủi ro và đề xuất:** Rủi ro hai màn hình hiển thị khác nhau. Duyệt một mẫu theo từng đồng tiền cho mỗi trường.

**AC liên quan:** [AC-15-01](#ac-15-01).

<a id="q-16"></a>

### Q-16 — Thành phần tiền hoàn

**Trạng thái:** Chờ trả lời.

**Câu hỏi:** “Check amount USD” ở trang 46 có cùng nghĩa với “Checkout amount USD” ở trang 45 không? Nhãn cuối sơ đồ trang 47 chỉ phần Profit Share hay toàn bộ tiền hoàn?

**Bằng chứng / giới hạn:** Số 1.358,70 USD chỉ dùng lợi nhuận của hai pha và tỷ giá. Công thức trên trang 46 có thêm phần phí nhân tỷ lệ hoàn.

**Rủi ro và đề xuất:** Rủi ro tính thiếu hoặc cộng phí hai lần. Đối chiếu một giao dịch có phí hoàn khác 0 với BA và Finance.

**AC liên quan:** [AC-13-02](#ac-13-02).

<a id="tieu-chi"></a>

## Tra 158 AC

Các mã AC do báo cáo đặt theo 31 chủ đề để tra cứu. Một số mã giữ tiêu đề hoặc phạm vi do BA viết. Xem dòng trích gốc trước khi tách việc. Mỗi nhóm liên kết trực tiếp đến tất cả câu hỏi liên quan.

- **Trader chọn gói** · [01](#topic-1) · [02](#topic-2) · [03](#topic-3) · [04](#topic-4) · [05](#topic-5) · [06](#topic-6) · [07](#topic-7)
- **Thanh toán, lên giai đoạn và hoàn tiền** · [08](#topic-8) · [09](#topic-9) · [10](#topic-10) · [11](#topic-11) · [12](#topic-12) · [13](#topic-13) · [14](#topic-14)
- **Tài khoản và lợi nhuận** · [15](#topic-15) · [16](#topic-16)
- **Cấu hình Back Office** · [17](#topic-17) · [18](#topic-18) · [19](#topic-19) · [20](#topic-20) · [21](#topic-21) · [22](#topic-22) · [23](#topic-23) · [24](#topic-24)
- **Vận hành và đối soát** · [25](#topic-25) · [26](#topic-26) · [27](#topic-27) · [28](#topic-28) · [29](#topic-29)
- **Trading Service** · [30](#topic-30) · [31](#topic-31)

<a id="topic-1"></a>

### 01. Trading Capital · Instant

**User story 7.1.1** · [trang 5](../../FRD_Package%20with%20multi%20currency.pdf#page=5)

> As a trader, I want to view the Instant packages in my selected currency, so that I can choose a package and view its conditions and fee in the currency I understand.

<a id="ac-01-01"></a>

#### AC-01-01 — Lọc gói Instant theo đồng tiền

§7.1.4 · Trang [6](../../FRD_Package%20with%20multi%20currency.pdf#page=6), [5](../../FRD_Package%20with%20multi%20currency.pdf#page=5), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57) · **FE · Backend**

Lọc gói Instant hỗ trợ đồng tiền đã chọn. Kiểm tra trạng thái ở cấp gói và công tắc Display on Trading capital.

> **PDF** · Ảnh minh họa cách chọn đồng tiền. Đối chiếu điều kiện hiển thị với cấu hình tại Currency List và Supported Currency.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 6 ---
When user select currency, the system will get list package support for that currency (Only get
currency ACTIVE for that package):
==> Get currency has toggle ON for field Display on Trading capital on Currency List.
~~~

<a id="ac-01-02"></a>

#### AC-01-02 — Danh sách Trading Capital

§7.1.4 · Trang [6](../../FRD_Package%20with%20multi%20currency.pdf#page=6) · **FE · Backend**

Đặt mã tiền sau số dư ban đầu trên từng thẻ gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 6 ---
- Trading capital List:
o Change currency unit of each package corresponding the selected currency:
Format [Initial balance] [Currency]
~~~

<a id="ac-01-03"></a>

#### AC-01-03 — Cờ tiền tệ

§7.1.4 · Trang [6](../../FRD_Package%20with%20multi%20currency.pdf#page=6) · **FE · Backend**

Lấy cờ của từng đồng tiền từ danh sách Currency Rate.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 6 ---
- Currency Flag: Display the flag configured for each currency in the Currency Rate list.
Refer to US Currency Rate list in FRD_Package with multi currency.docx
~~~

<a id="ac-01-04"></a>

#### AC-01-04 — Popup xác nhận

§7.1.4 · Trang [6](../../FRD_Package%20with%20multi%20currency.pdf#page=6), [7](../../FRD_Package%20with%20multi%20currency.pdf#page=7), [8](../../FRD_Package%20with%20multi%20currency.pdf#page=8) · **FE · Backend**

Đổi đơn vị giới hạn lỗ và phí. Kiểm tra riêng Avg Reward của gói USD và luồng nhận gói miễn phí.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 6 ---
- Trading capital confirmation popup: Update currency for these fields based on the
selected currency:
o Max Daily Loss.
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
o Max Total Loss.
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
o Avg Reward
▪ Keep displaying the current data for USD – Package only.
o Profit Target
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
o Fee:
▪ Format: [Fee] [Currency]
▪ Value sourced from the existing fee calculation logic (Refer US: Calculate
fee for the customize package)
--- Trang 7 ---
o Discount Amount
▪ For fixed-amount discount type:
• Discount Amount = Discount Amount (USD) * Currency Rate
(Currency Rate from BO → Package → Multi-Currency →
Currency Rate)
▪ For percentage discount type displays the corresponding percentage value
directly (no conversion needed)
o Checkout Amount:
--- Trang 8 ---
▪ Format: [Checkout Amount] [Currency]
o In case for package 0 fee: Checkout Amount displays 0 [Currency]. Keep the
button Claim and the flow after claiming the free package as current.
~~~

<a id="topic-2"></a>

### 02. Trading Capital · 2-Phase

**User story 7.2.1** · [trang 8](../../FRD_Package%20with%20multi%20currency.pdf#page=8)

> As a trader, I want to view the 2-Phase Challenge packages in my selected currency, so that I can choose a package and view its conditions and fee in the currency I understand.

<a id="ac-02-01"></a>

#### AC-02-01 — Lọc gói 2-Phase theo đồng tiền

§7.2.4 · Trang [9](../../FRD_Package%20with%20multi%20currency.pdf#page=9), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57), [8](../../FRD_Package%20with%20multi%20currency.pdf#page=8) · **FE · Backend**

Lọc gói 2-Phase hỗ trợ đồng tiền đã chọn. Kiểm tra trạng thái ở cấp gói và công tắc Display on Trading capital.

> **PDF** · Ảnh minh họa cách chọn đồng tiền. Đối chiếu điều kiện hiển thị với cấu hình tại Currency List và Supported Currency.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 9 ---
When user select currency, the system will get list package support for that currency (Only get
currency ACTIVE for that package):
==> Get currency has toggle ON for field Display on Trading capital on Currency List.
~~~

<a id="ac-02-02"></a>

#### AC-02-02 — Danh sách Trading Capital

§7.2.4 · Trang [10](../../FRD_Package%20with%20multi%20currency.pdf#page=10) · **FE · Backend**

Đặt mã tiền sau số dư ban đầu trên từng thẻ gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 10 ---
- Trading capital List:
o Change currency unit of each package corresponding the selected currency:
Format [Initial balance] [Currency]
~~~

<a id="ac-02-03"></a>

#### AC-02-03 — Cờ tiền tệ

§7.2.4 · Trang [10](../../FRD_Package%20with%20multi%20currency.pdf#page=10) · **FE · Backend**

Lấy cờ của từng đồng tiền từ danh sách Currency Rate.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 10 ---
- Currency Flag: Display the flag configured for each currency in the Currency Rate list.
Refer to US Currency Rate list in FRD_Package with multi currency.docx
~~~

<a id="ac-02-04"></a>

#### AC-02-04 — Popup xác nhận

§7.2.4 · Trang [10](../../FRD_Package%20with%20multi%20currency.pdf#page=10), [11](../../FRD_Package%20with%20multi%20currency.pdf#page=11) · **FE · Backend**

Đổi đơn vị cho cả hai pha, kể cả mục tiêu lợi nhuận. Kiểm tra ngoại lệ Avg Reward của gói USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 10 ---
- Trading capital confirmation popup: Update currency for these fields based on the
selected currency – apply for 2 phase:
o Max Daily Loss.
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
o Max Total Loss.
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
o Avg Reward
▪ Keep displaying the current data for USD – Package only.
o Profit Target
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
o Fee:
▪ Format: [Fee] [Currency]
▪ Value sourced from the existing fee calculation logic (Refer US: Calculate
fee for the customize package)
o Discount Amount
▪ For fixed-amount discount type:
• Discount Amount = Discount Amount (USD) * Currency Rate
(Currency Rate from BO → Package → Multi-Currency →
Currency Rate)
▪ For percentage discount type displays the corresponding percentage value
directly (no conversion needed)
o Checkout Amount:
--- Trang 11 ---
▪ Format: [Checkout Amount] [Currency]
o In case for package 0 fee: Checkout Amount displays 0 [Currency]. Keep the
button Claim and the flow after claiming the free package as current.
~~~

<a id="topic-3"></a>

### 03. Trading Capital · 1-Phase

**User story 7.3.1** · [trang 11](../../FRD_Package%20with%20multi%20currency.pdf#page=11)

> As a trader, I want to view the 1-Phase Challenge packages in my selected currency, so that I can choose a package and view its conditions and fee in the currency I understand.

<a id="ac-03-01"></a>

#### AC-03-01 — Lọc gói 1-Phase theo đồng tiền

§7.3.4 · Trang [13](../../FRD_Package%20with%20multi%20currency.pdf#page=13), [12](../../FRD_Package%20with%20multi%20currency.pdf#page=12), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57), [11](../../FRD_Package%20with%20multi%20currency.pdf#page=11) · **FE · Backend**

Lọc gói 1-Phase hỗ trợ đồng tiền đã chọn. Kiểm tra trạng thái ở cấp gói và công tắc Display on Trading capital.

> **PDF** · Ảnh minh họa cách chọn đồng tiền. Đối chiếu điều kiện hiển thị với cấu hình tại Currency List và Supported Currency.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 13 ---
Refer to US Trading capital – Challenge tab and Challenge – Checkout Confirmation of
Challenge package in Trading capital in FRD_FO_One-Phase Package.docx
When user select currency, the system will get list package support for that currency (Only get
currency ACTIVE for that package):
==> Get currency has toggle ON for field Display on Trading capital on Currency List.
~~~

<a id="ac-03-02"></a>

#### AC-03-02 — Danh sách Trading Capital

§7.3.4 · Trang [13](../../FRD_Package%20with%20multi%20currency.pdf#page=13) · **FE · Backend**

Đặt mã tiền sau số dư ban đầu trên từng thẻ gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 13 ---
• Trading capital List (1-Phase tab):
◦ Change currency unit of each package corresponding the selected currency: Format
[Initial balance] [Currency]
~~~

<a id="ac-03-03"></a>

#### AC-03-03 — Cờ tiền tệ

§7.3.4 · Trang [13](../../FRD_Package%20with%20multi%20currency.pdf#page=13) · **FE · Backend**

Lấy cờ của từng đồng tiền từ danh sách Currency Rate.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 13 ---
• Currency Flag: Display the flag configured for each currency in the Currency Rate list.
Refer to US Currency Rate list in FRD_Package with multi currency.docx
~~~

<a id="ac-03-04"></a>

#### AC-03-04 — Popup xác nhận

§7.3.4 · Trang [13](../../FRD_Package%20with%20multi%20currency.pdf#page=13), [14](../../FRD_Package%20with%20multi%20currency.pdf#page=14) · **FE · Backend**

Hiển thị các mức giới hạn của Phase 1 và Funded. Lấy phí từ One-time Fee theo cấu hình gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 13 ---
• Trading capital confirmation popup: Update currency for these fields based on the selected
currency – apply for Phase 1 and Funded Account:
◦ Max Daily Loss.
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
◦ Max Total Loss.
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
◦ Profit Target
▪ Current: $10,000
▪ Expect new: 10,000 USD; 10,000 EUR,...
◦ Fee:
▪ Format: [Fee] [Currency]
▪ Value sourced from the One-time Fee of the package
◦ Discount Amount
▪ For fixed-amount discount type:
• Discount Amount = Discount Amount (USD) * Currency Rate (Currency Rate
from BO → Package → Multi-Currency → Currency Rate)
▪ For percentage discount type displays the corresponding percentage value directly
(no conversion needed)
--- Trang 14 ---
◦ Checkout Amount:
▪ Format: [Checkout Amount] [Currency]
◦ In case for package 0 fee: Checkout Amount displays 0 [Currency]. Keep the button
Claim and the flow after claiming the free package as current.
~~~

<a id="topic-4"></a>

### 04. Tùy chỉnh Instant

**User story 7.4.1** · [trang 15](../../FRD_Package%20with%20multi%20currency.pdf#page=15)

> As a trader, I want to select my preferred currency when customizing a trading package (MT5 Instant), so that I can view and pay for the package, and later hold my simulated/funded balance, in a currency I understand.

<a id="ac-04-01"></a>

#### AC-04-01 — Chọn currency

§7.4.4 · Trang [16](../../FRD_Package%20with%20multi%20currency.pdf#page=16), [17](../../FRD_Package%20with%20multi%20currency.pdf#page=17), [15](../../FRD_Package%20with%20multi%20currency.pdf#page=15), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [56](../../FRD_Package%20with%20multi%20currency.pdf#page=56), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57) · **FE · Backend**

Chọn một đồng tiền. Sắp theo No. của Back Office, chọn mặc định mục đầu và dùng cờ đã cấu hình.

> **PDF** · Giữ “Display the all currency list”. Phần bị gạch bắt đầu ở “in a maximum of” và kết thúc ở “exceeds 2 lines.”, gồm cả “+More” và “Less”. Quy tắc hiển thị toàn bộ trên di động vẫn còn. Chưa lấy giới hạn hai dòng làm điều kiện nghiệm thu. Đối chiếu riêng chữ ACTIVE với hai công tắc hiển thị.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-11](#q-11) Bản FRD nào? · [Q-13](#q-13) Giới hạn dòng? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 16 ---
Field
Name
Type Required - Description
Currency Radio button Yes
- Lists all ACTIVE currencies in BO →
Customize Package Configuration →
Currency List
==> Get currency has toggle ON for field Display on
Customized package? on Currency List.
- Display the all currency list in a maximum of
2 lines by default.
o If the currency list contains more than
2 lines, display the “+More” button at
the end of the second line.
o When the user clicks “+More”:
Display the full currency list.
▪ Replace “+More” with a
“Less” button.
o When the user clicks “Less”:
▪ Collapse the currency list back
to 2 lines.
▪ Display the “+More” button
again if the currency list still
exceeds 2 lines.
o For mobile view, show all currency.
- By default, the first currency in the list is
selected.
- Sort currencies according to the No. order
configured in BO.
--- Trang 17 ---
- Tooltips: "The currency you choose here
applies to your package of payment, initial
balance and payouts."
- Currency Flag: Display the flag configured
for each currency in the Currency Rate list.
Refer to US Currency Rate list in
FRD_Package with multi currency.docx
~~~

<a id="ac-04-02"></a>

#### AC-04-02 — Số dư ban đầu

§7.4.4 · Trang [17](../../FRD_Package%20with%20multi%20currency.pdf#page=17) · **FE · Backend**

Khi đổi tiền, giữ số đã nhập và kiểm tra giới hạn của đơn vị mới. Cần xác nhận quyền nhập.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-03](#q-03) Nhập hay chỉ đọc?

~~~text
--- Trang 17 ---
Balance
Number (read-only
display, currency-
dependent)
Yes
- Updates its displayed currency unit
immediately when Currency selection
changes
- Allowed range: depend on each currency. If
out of range, display error message: “The
balance must be within [Minimum initial
balance] [Currency] and [Maximum initial
balance] [Currency]”
- If user enters a Balance value first, then
changes Currency: the entered numeric
amount is retained; only the currency unit
updates
- Format: [Balance] [Currency]
~~~

<a id="ac-04-03"></a>

#### AC-04-03 — Phí

§7.4.4 · Trang [17](../../FRD_Package%20with%20multi%20currency.pdf#page=17) · **FE · Backend**

Hiển thị Fee chỉ đọc theo đơn vị đã chọn, dùng cách tính phí được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 17 ---
Fee Read-only —
- Format: [Fee] [Currency]
- Value sourced from the existing fee
calculation logic (Refer US: Calculate fee for
the customize package)
~~~

<a id="ac-04-04"></a>

#### AC-04-04 — Phí gốc

§7.4.4 · Trang [17](../../FRD_Package%20with%20multi%20currency.pdf#page=17) · **FE · Backend**

Hiển thị Original Fee chỉ đọc và gắn mã tiền của gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 17 ---
Original
Fee
Read-only —
- Format: [Original Fee] [Currency]
- Value sourced from the existing fee
calculation logic (Refer US: Calculate fee for
the customize package)
~~~

<a id="ac-04-05"></a>

#### AC-04-05 — Giảm giá

§7.4.4 · Trang [17](../../FRD_Package%20with%20multi%20currency.pdf#page=17), [18](../../FRD_Package%20with%20multi%20currency.pdf#page=18) · **FE · Backend**

Nhân mức giảm cố định bằng USD với tỷ giá của gói. Giữ nguyên mức giảm theo phần trăm.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 17 ---
Discount
Amount
Read-only — - For fixed-amount discount type:
--- Trang 18 ---
o Discount Amount = Discount Amount
(USD) * Currency Rate (Currency
Rate from BO → Package → Multi-
Currency → Currency Rate)
- For percentage discount type displays the
corresponding percentage value directly (no
conversion needed)
~~~

<a id="ac-04-06"></a>

#### AC-04-06 — Số tiền checkout

§7.4.4 · Trang [18](../../FRD_Package%20with%20multi%20currency.pdf#page=18) · **FE · Backend**

Trường Checkout Amount trong bảng tùy chỉnh bằng Fee trừ Discount Amount. Cần xác định thời điểm cộng phí xử lý.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 18 ---
Checkout
Amount
Read-only - - Format: [Fee – Discount Amount] [Currency]
~~~

<a id="ac-04-07"></a>

#### AC-04-07 — Bảng mục tiêu challenge

§7.4.4 · Trang [18](../../FRD_Package%20with%20multi%20currency.pdf#page=18) · **FE · Backend**

Đổi đơn vị của các mức lỗ và mục tiêu lợi nhuận trong bảng điều kiện cho từng giai đoạn áp dụng.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 18 ---
• Section 2: Challenge table – update currency for these fields based on the selected currency
(apply for Phase 1 and Funded Account):
◦ Max daily loss certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
◦ Max total loss certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
◦ Profit target certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
~~~

<a id="ac-04-08"></a>

#### AC-04-08 — Popup xác nhận customize

§7.4.4 · Trang [18](../../FRD_Package%20with%20multi%20currency.pdf#page=18) · **FE · Backend**

Hộp xác nhận phải dùng cùng đơn vị và cách tính cho bốn trường tiền như bảng tùy chỉnh.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 18 ---
• Checkout Confirmation of Customize Challenge popup: Fee, Original Fee, Discount
Amount, Checkout Amount apply the same format and logic as the table above.
~~~

<a id="topic-5"></a>

### 05. cTrader · Phạm vi hiển thị

**User story 7.5.1** · [trang 19](../../FRD_Package%20with%20multi%20currency.pdf#page=19)

> I want to view the available currency options for a cTrader package, so that I can select the currency for my package.

<a id="ac-05-01"></a>

#### AC-05-01 — Tiền tệ khả dụng trên cTrader

§7.5.4 · Trang [19](../../FRD_Package%20with%20multi%20currency.pdf#page=19), [4](../../FRD_Package%20with%20multi%20currency.pdf#page=4) · **FE · Backend**

Theo mục 7.5, chỉ chọn được USD. Đồng tiền khác bị khóa và có tooltip “Coming soon”.

> **PDF** · Trang 4 loại luồng mua và thanh toán đa tiền tệ cho cTrader khỏi đợt này. Cần xác nhận phạm vi chỉ hiển thị tại trang 19.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-02](#q-02) cTrader đến đâu? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 19 ---
− Display currency setup
o Display all currency configurations set up for the cTrader tab.
o Refer to US Currency List in FRD_Package with FRD_Package with multi
currency.docx)
− Currency availability
o USD: Enabled and selectable.
o Other currencies: Displayed but disabled.
▪ When the user hovers over a disabled currency, display the tooltip:
“Coming soon”.
− Apply for 1-Phase challenge, 2-Phase Challenge and instant of cTrader
~~~

<a id="topic-6"></a>

### 06. Tùy chỉnh 2-Phase

**User story 7.6.1** · [trang 20](../../FRD_Package%20with%20multi%20currency.pdf#page=20)

> As a trader, I want to select my preferred currency when customizing a trading package (MT5 Instant & Challenge), so that I can view and pay for the package, and later hold my simulated/funded balance, in a currency I understand.

<a id="ac-06-01"></a>

#### AC-06-01 — Chọn currency

§7.6.4 · Trang [21](../../FRD_Package%20with%20multi%20currency.pdf#page=21), [22](../../FRD_Package%20with%20multi%20currency.pdf#page=22), [20](../../FRD_Package%20with%20multi%20currency.pdf#page=20), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [56](../../FRD_Package%20with%20multi%20currency.pdf#page=56), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57) · **FE · Backend**

Chọn một đồng tiền. Sắp theo No. của Back Office, chọn mặc định mục đầu và dùng cờ đã cấu hình.

> **PDF** · Giữ “Display the all currency list”. Phần bị gạch bắt đầu ở “in a maximum of” và kết thúc ở “exceeds 2 lines.”, gồm cả “+More” và “Less”. Quy tắc hiển thị toàn bộ trên di động vẫn còn. Chưa lấy giới hạn hai dòng làm điều kiện nghiệm thu. Đối chiếu riêng chữ ACTIVE với hai công tắc hiển thị.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-11](#q-11) Bản FRD nào? · [Q-13](#q-13) Giới hạn dòng? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 21 ---
Field
Name
Type Required - Description
Currency Radio button Yes
- Lists all ACTIVE currencies in BO →
Customize Package Configuration →
Currency List
==> Get currency has toggle ON for field Display on
Customized package? on Currency List.
- Display the all currency list in a maximum of
2 lines by default.
o If the currency list contains more than
2 lines, display the “+More” button at
the end of the second line.
o When the user clicks “+More”:
Display the full currency list.
▪ Replace “+More” with a
“Less” button.
o When the user clicks “Less”:
▪ Collapse the currency list back
to 2 lines.
▪ Display the “+More” button
again if the currency list still
exceeds 2 lines.
- By default, the first currency in the list is
selected.
- Sort currencies according to the No. order
configured in BO.
- Tooltips: "The currency you choose here
applies to your package of payment, initial
balance and payouts."
--- Trang 22 ---
- Currency Flag: Display the flag configured
for each currency in the Currency Rate list.
Refer to US Currency Rate list in
FRD_Package with multi currency.docx
~~~

<a id="ac-06-02"></a>

#### AC-06-02 — Số dư ban đầu

§7.6.4 · Trang [22](../../FRD_Package%20with%20multi%20currency.pdf#page=22), [20](../../FRD_Package%20with%20multi%20currency.pdf#page=20) · **FE · Backend**

Khi đổi tiền, giữ số đã nhập và kiểm tra giới hạn của đơn vị mới. Cần xác nhận quyền nhập.

> **PDF** · Hình 2-Phase ở trang 20 ghi 12,500 USD và “Your initial balance is 13,000”. Bảng trang 22 vừa ghi read-only, vừa nói người dùng nhập giá trị. Chưa thể áp dụng phép làm tròn này cho mọi gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-03](#q-03) Nhập hay chỉ đọc?

~~~text
--- Trang 22 ---
Balance
Number (read-only
display, currency-
dependent)
Yes
- Updates its displayed currency unit
immediately when Currency selection
changes
- Allowed range: depend on each currency. If
out of range, display error message: “The
balance must be within [Minimum initial
balance] [Currency] and [Maximum initial
balance] [Currency]”
- If user enters a Balance value first, then
changes Currency: the entered numeric
amount is retained; only the currency unit
updates
- Format: [Balance] [Currency]
~~~

<a id="ac-06-03"></a>

#### AC-06-03 — Phí

§7.6.4 · Trang [22](../../FRD_Package%20with%20multi%20currency.pdf#page=22) · **FE · Backend**

Hiển thị Fee chỉ đọc theo đơn vị đã chọn, dùng cách tính phí được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 22 ---
Fee Read-only —
- Format: [Fee] [Currency]
- Value sourced from the existing fee
calculation logic (Refer US: Calculate fee for
the customize package)
~~~

<a id="ac-06-04"></a>

#### AC-06-04 — Phí gốc

§7.6.4 · Trang [22](../../FRD_Package%20with%20multi%20currency.pdf#page=22) · **FE · Backend**

Hiển thị Original Fee chỉ đọc và gắn mã tiền của gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 22 ---
Original
Fee
Read-only —
- Format: [Original Fee] [Currency]
- Value sourced from the existing fee
calculation logic (Refer US: Calculate fee for
the customize package)
~~~

<a id="ac-06-05"></a>

#### AC-06-05 — Giảm giá

§7.6.4 · Trang [22](../../FRD_Package%20with%20multi%20currency.pdf#page=22), [23](../../FRD_Package%20with%20multi%20currency.pdf#page=23) · **FE · Backend**

Nhân mức giảm cố định bằng USD với tỷ giá của gói. Giữ nguyên mức giảm theo phần trăm.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 22 ---
Discount
Amount
Read-only —
- For fixed-amount discount type:
o Discount Amount = Discount Amount
(USD) * Currency Rate (Currency
Rate from BO → Package → Multi-
Currency → Currency Rate)
--- Trang 23 ---
- For percentage discount type displays the
corresponding percentage value directly (no
conversion needed)
~~~

<a id="ac-06-06"></a>

#### AC-06-06 — Số tiền checkout

§7.6.4 · Trang [23](../../FRD_Package%20with%20multi%20currency.pdf#page=23) · **FE · Backend**

Trường Checkout Amount trong bảng tùy chỉnh bằng Fee trừ Discount Amount. Cần xác định thời điểm cộng phí xử lý.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 23 ---
Checkout
Amount
Read-only - - Format: [Fee – Discount Amount] [Currency]
~~~

<a id="ac-06-07"></a>

#### AC-06-07 — Bảng mục tiêu challenge

§7.6.4 · Trang [23](../../FRD_Package%20with%20multi%20currency.pdf#page=23) · **FE · Backend**

Đổi đơn vị của các mức lỗ và mục tiêu lợi nhuận trong bảng điều kiện cho từng giai đoạn áp dụng.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 23 ---
• Section 2: Challenge table – update currency for these fields based on the selected currency
(apply for Phase 1 and Funded Account):
◦ Max daily loss certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
◦ Max total loss certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
◦ Profit target certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
~~~

<a id="ac-06-08"></a>

#### AC-06-08 — Popup xác nhận customize

§7.6.4 · Trang [23](../../FRD_Package%20with%20multi%20currency.pdf#page=23) · **FE · Backend**

Hộp xác nhận phải dùng cùng đơn vị và cách tính cho bốn trường tiền như bảng tùy chỉnh.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 23 ---
• Checkout Confirmation of Customize Challenge popup: Fee, Original Fee, Discount
Amount, Checkout Amount apply the same format and logic as the table above.
~~~

<a id="ac-06-09"></a>

#### AC-06-09 — Danh sách thông báo lỗi

§7.6.4 · Trang [23](../../FRD_Package%20with%20multi%20currency.pdf#page=23) · **FE · Backend**

Hiển thị thông báo bắt buộc nhập theo mã MCR_ERR_001.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 23 ---
Error Message Summary
Error Code Error Message
MCR_ERR_001 Please fill out this field
~~~

<a id="topic-7"></a>

### 07. Tùy chỉnh 1-Phase

**User story 7.7.1** · [trang 24](../../FRD_Package%20with%20multi%20currency.pdf#page=24)

> As a trader, I want to select my preferred currency when customizing a 1-Phase Challenge package (MT5), so that I can view and pay for the package, and later hold my simulated/funded balance, in a currency I understand.

<a id="ac-07-01"></a>

#### AC-07-01 — Chọn currency

§7.7.4 · Trang [25](../../FRD_Package%20with%20multi%20currency.pdf#page=25), [24](../../FRD_Package%20with%20multi%20currency.pdf#page=24), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57) · **FE · Backend**

Chọn một đồng tiền. Sắp theo No. của Back Office, chọn mặc định mục đầu và dùng cờ đã cấu hình.

> **PDF** · Đọc theo bảng 1-Phase. Không suy rộng phần gạch ở hai luồng khác sang mục này.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-11](#q-11) Bản FRD nào? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 25 ---
Refer to US Customize Challenge Plan and Challenge – Checkout Confirmation of
Customize Challenge in FRD_FO_One-Phase Package.docx
Field
Name
Type Required • Description
Currency Radio
button
Yes • Lists all ACTIVE currencies in BO → Customize
Package Configuration → Currency List
==> Get currency has toggle ON for field Display on
Customized package? on Currency List.
◦ For mobile/web view, show all currency.
• By default, the first currency in the list is selected.
• Sort currencies according to the No. order configured in
BO.
• Tooltips: "The currency you choose here applies to your
package of payment, initial balance and payouts."
• Currency Flag: Display the flag configured for each
currency in the Currency Rate list. Refer to US Currency
Rate list in FRD_Package with multi currency.docx
~~~

<a id="ac-07-02"></a>

#### AC-07-02 — Số dư ban đầu

§7.7.4 · Trang [25](../../FRD_Package%20with%20multi%20currency.pdf#page=25), [26](../../FRD_Package%20with%20multi%20currency.pdf#page=26), [24](../../FRD_Package%20with%20multi%20currency.pdf#page=24) · **FE · Backend**

Kiểm tra giới hạn theo đồng tiền và bội số nguyên của 1.000. Xác nhận cách xử lý khi đổi tiền sau khi nhập.

> **PDF** · Xác minh riêng quy tắc từ chối giá trị sai bội số ở 1-Phase. Ví dụ làm tròn của 2-Phase không đủ để quyết định hành vi ở đây.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-03](#q-03) Nhập hay chỉ đọc?

~~~text
--- Trang 25 ---
Balance Number
(read-only
display,
currency-
dependent)
Yes • Updates its displayed currency unit immediately when
Currency selection changes
• Allowed range: depend on each currency (BO → 1-
Phase Challenge → Customize 1-Phase Challenge →
Initial Balance of the selected currency). If out of range,
display error message: "The balance must be within
[Minimum initial balance] [Currency] and [Maximum
initial balance] [Currency]"
• Keep the current validation: only accept integers,
multiple of 1000 ("The initial balance must be a multiple
of 1000")
• If user enters a Balance value first, then changes
--- Trang 26 ---
Currency: the entered numeric amount is retained; only
the currency unit updates
• Format: [Balance] [Currency]
• Tooltip: "Starting a trading account with virtual fund of
[Minimum initial balance] [Currency] and scale up to
[Maximum initial balance] [Currency] to trade"
~~~

<a id="ac-07-03"></a>

#### AC-07-03 — Phí

§7.7.4 · Trang [26](../../FRD_Package%20with%20multi%20currency.pdf#page=26) · **FE · Backend**

Tính Fee bằng Initial Balance × X. Lấy X trong cấu hình 1-Phase của đồng tiền đã chọn.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 26 ---
Fee Read-only — • Format: [Fee] [Currency]
• Value sourced from the existing fee calculation logic:
Fee = Initial Balance * X, X is configured for the selected
currency in BO → 1-Phase Challenge → Customize 1-
Phase Challenge → Fee
~~~

<a id="ac-07-04"></a>

#### AC-07-04 — Phí gốc

§7.7.4 · Trang [26](../../FRD_Package%20with%20multi%20currency.pdf#page=26) · **FE · Backend**

Tính Original Fee bằng Fee cộng Fee nhân tỷ lệ Original Fee theo cấu hình.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 26 ---
Original
Fee
Read-only — • Format: [Original Fee] [Currency]
• Value sourced from the existing fee calculation logic:
Original fee = [(Fee) + (Fee * Original fee %)], Original
fee % is configured for the selected currency in BO → 1-
Phase Challenge → Customize 1-Phase Challenge → Fee
~~~

<a id="ac-07-05"></a>

#### AC-07-05 — Giảm giá

§7.7.4 · Trang [26](../../FRD_Package%20with%20multi%20currency.pdf#page=26) · **FE · Backend**

Nhân mức giảm cố định bằng USD với tỷ giá của gói. Giữ nguyên mức giảm theo phần trăm.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 26 ---
Discount
Amount
Read-only — • For fixed-amount discount type:
◦ Discount Amount = Discount Amount (USD) *
Currency Rate (Currency Rate from BO → Package →
Multi-Currency → Currency Rate)
• For percentage discount type displays the corresponding
percentage value directly (no conversion needed)
~~~

<a id="ac-07-06"></a>

#### AC-07-06 — Số tiền checkout

§7.7.4 · Trang [26](../../FRD_Package%20with%20multi%20currency.pdf#page=26) · **FE · Backend**

Trường Checkout Amount trong bảng tùy chỉnh bằng Fee trừ Discount Amount. Cần xác định thời điểm cộng phí xử lý.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 26 ---
Checkout
Amount
Read-only - • Format: [Fee – Discount Amount] [Currency]
~~~

<a id="ac-07-07"></a>

#### AC-07-07 — Bảng mục tiêu challenge

§7.7.4 · Trang [26](../../FRD_Package%20with%20multi%20currency.pdf#page=26), [27](../../FRD_Package%20with%20multi%20currency.pdf#page=27) · **FE · Backend**

Đổi đơn vị của các mức lỗ và mục tiêu lợi nhuận trong bảng điều kiện cho từng giai đoạn áp dụng.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 26 ---
• Section 2: Challenge table – update currency for these fields based on the selected currency
(apply for Phase 1 and Funded Account):
◦ Max daily loss certain value:
--- Trang 27 ---
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
◦ Max total loss certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
◦ Profit target certain value:
▪ Current: 5% ($500)
▪ Expect new: 5% (500 USD); 5% (500 EUR),...
~~~

<a id="ac-07-08"></a>

#### AC-07-08 — Popup xác nhận customize

§7.7.4 · Trang [27](../../FRD_Package%20with%20multi%20currency.pdf#page=27) · **FE · Backend**

Hộp xác nhận phải dùng cùng đơn vị và cách tính cho bốn trường tiền như bảng tùy chỉnh.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 27 ---
• Checkout Confirmation of Customize Challenge popup: Fee, Original Fee, Discount
Amount, Checkout Amount apply the same format and logic as the table above.
~~~

<a id="ac-07-09"></a>

#### AC-07-09 — Danh sách thông báo lỗi

§7.7.4 · Trang [27](../../FRD_Package%20with%20multi%20currency.pdf#page=27) · **FE · Backend**

Hiển thị thông báo bắt buộc nhập theo mã MCR_ERR_001.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 27 ---
Error Message Summary
Error Code Error Message
MCR_ERR_001 Please fill out this field
~~~

<a id="topic-8"></a>

### 08. Thanh toán Instant

**User story 7.8.1** · [trang 28](../../FRD_Package%20with%20multi%20currency.pdf#page=28)

> As a customer, I want to check out an Instant package using a supported currency, so that I can purchase the package in my preferred currency.

<a id="ac-08-01"></a>

#### AC-08-01 — Đơn vị phí và giảm giá của Instant

§7.8.4 · Trang [28](../../FRD_Package%20with%20multi%20currency.pdf#page=28) · **FE · Backend**

Gắn đơn vị đã chọn vào số dư và số tiền thanh toán. Phân biệt giảm giá cố định với giảm theo tỷ lệ.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 28 ---
• In check out screen:
◦ At Initial Balance field of the package information:
▪ Format: [Initial Balance] [Currency]. Example: 10,000 USD
◦ Currency of Checkout amount is selected currency
◦ Discount amount: Currency of discount amount is selected currency
▪ For fixed-amount discount type:
• Discount Amount = Discount Amount (USD) * Currency Rate
(Currency Rate from BO → Package → Multi-Currency →
Currency Rate)
▪ For percentage discount type displays the corresponding percentage value
directly (no conversion needed)
~~~

<a id="ac-08-02"></a>

#### AC-08-02 — Phí xử lý

§7.8.4 · Trang [29](../../FRD_Package%20with%20multi%20currency.pdf#page=29) · **FE · Backend · Internal Service**

Đổi phí xử lý sang đồng tiền đã chọn bằng Currency Rate trong Back Office.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 29 ---
◦ Processing Fee: convert to the selected currency (use Currency Rate from Currency
Rate from BO → Package → Multi-Currency → Currency Rate)
~~~

<a id="ac-08-03"></a>

#### AC-08-03 — Quy đổi sang tiền tệ phương thức thanh toán

§7.8.4 · Trang [29](../../FRD_Package%20with%20multi%20currency.pdf#page=29) · **FE · Backend · Internal Service**

Giữ số tiền nếu trùng đơn vị. Nếu khác, đổi về USD rồi dùng tỷ giá của phương thức khi cần.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 29 ---
◦ Equivalent amount: convert to payment method currency:
▪ If the selected currency is the same with payment method currency, do not
convert anything.
• Example: package 30 JPY, do not use convert from Country to
convert equivalent amount, keep that value for payment method.
• Note: still convert to USD (use Currency Rate from Currency Rate
from BO → Package → Multi-Currency → Currency Rate) to
display value by USD for Wallet Transaction
▪ If the payment method requires currency USD and user checkout with
multicurrency # USD => use Currency Rate from Currency Rate from BO
→ Package → Multi-Currency → Currency Rate.
• Equivalent amount = Checkout amount [Currency] / Currency Rate
▪ If the payment method currency is not USD and the selected currency
(Checkout amount) is also not USD.
• Convert layer 1: Convert checkout amount to USD:
o Use Currency Rate from Currency Rate from BO →
Package → Multi-Currency → Currency Rate: Formula =
Checkout amount / Currency Rate
• Convert layer 2: Convert USD to payment method currency:
o Use Currency Rate from BO > Country > Currency:
Formula Equivalent amount = Convert to USD amount *
Rate.
~~~

<a id="ac-08-04"></a>

#### AC-08-04 — Lịch sử giao dịch

§7.8.4 · Trang [29](../../FRD_Package%20with%20multi%20currency.pdf#page=29) · **FE · Backend**

Lưu hoặc hiển thị tiền gốc, giá trị USD và số tiền tương đương theo quy tắc Transaction History.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-07](#q-07) Hiển thị USD ra sao?

~~~text
--- Trang 29 ---
• Transaction History:
◦ Amount: Format [Checkout amount] [Currency]
◦ Convert to USD: Format: [Checkout amount] USD. Convert the Checkout Amount to
USD based on the stored conversion rate. (this is new column next to Amount field)
▪ When the amount field is USD, display “-” in this field.
◦ Equivalent amount: [Equivalent amount] [Payment method currency]
~~~

<a id="ac-08-05"></a>

#### AC-08-05 — Tạo trading account

§7.8.4 · Trang [29](../../FRD_Package%20with%20multi%20currency.pdf#page=29), [30](../../FRD_Package%20with%20multi%20currency.pdf#page=30) · **Backend · Internal Service**

Khi checkout thành công, lưu đồng tiền vừa chọn vào tài khoản giao dịch.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 29 ---
• Create trading account:
--- Trang 30 ---
◦ When Trader completed checkout with the selected currency, The trading account
creation process runs:
▪ The trading account record stores Currency = the selected currency
~~~

<a id="ac-08-06"></a>

#### AC-08-06 — Hoa hồng affiliate

§7.8.4 · Trang [30](../../FRD_Package%20with%20multi%20currency.pdf#page=30) · **Backend · Internal Service**

Quy đổi Checkout Amount về USD trước khi tính hoa hồng Affiliate Partner.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 30 ---
• Affiliate:
◦ For the AP commission calculation, convert Checkout amount to USD (in case the
selected currency # USD)
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
◦ Email:
▪ For field Checkout Amount: [Checkout Amount] USD in Email: apply
value after converting to USD of checkout amount.
• Example: Checkout amount = 30 EUR => 34.84 USD ==> Display
34.84 in email and keep unit USD.
▪ Email applies:
• AF4 - Inform AP has new commission transaction: WMT_Email
& Notification.xlsx
• AF8 - Reject Commission Transaction: WMT_Email &
Notification.xlsx
~~~

<a id="ac-08-07"></a>

#### AC-08-07 — Bring a Friend

§7.8.4 · Trang [30](../../FRD_Package%20with%20multi%20currency.pdf#page=30) · **Backend · Internal Service**

Dùng giá trị thanh toán của người được giới thiệu sau quy đổi USD cho Bring a Friend.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 30 ---
• Bring a Friend:
◦ For the BAF calculation, convert Checkout amount of Referrals to USD (in case the
selected currency # USD)
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
~~~

<a id="ac-08-08"></a>

#### AC-08-08 — Ví USD

§7.8.4 · Trang [30](../../FRD_Package%20with%20multi%20currency.pdf#page=30) · **Backend · Internal Service**

Ghi số tiền giao dịch Purchase vào ví bằng USD theo cách đổi tại checkout.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 30 ---
• Wallet:
◦ For the type Purchase: Amount must convert to USD: refer to above checkout AC.
~~~

<a id="ac-08-09"></a>

#### AC-08-09 — E-contract DocuSeal

§7.8.4 · Trang [30](../../FRD_Package%20with%20multi%20currency.pdf#page=30) · **Backend · Internal Service**

Truyền phí một lần và số dư ban đầu kèm mã tiền vào hợp đồng DocuSeal.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 30 ---
• Docuseal
◦ One time Fee: [Checkout amount] [Currency]
◦ Initial balance: [Initial balance] [Currency]
~~~

<a id="ac-08-10"></a>

#### AC-08-10 — HubSpot

§7.8.4 · Trang [30](../../FRD_Package%20with%20multi%20currency.pdf#page=30), [31](../../FRD_Package%20with%20multi%20currency.pdf#page=31) · **Backend · Internal Service**

Gửi Amount đã đổi sang USD cho HubSpot. One-time Fee và Initial Balance giữ đơn vị theo FRD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 30 ---
• Hubspot
--- Trang 31 ---
◦ Amount: USD
◦ Get amount convert to USD to hubspot
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
◦ One time Fee: [Checkout amount] [Currency]
◦ Initial balance: [Initial balance] [Currency]
~~~

<a id="ac-08-11"></a>

#### AC-08-11 — Email

§7.8.4 · Trang [32](../../FRD_Package%20with%20multi%20currency.pdf#page=32) · **Backend · Internal Service**

Gửi email có số dư ban đầu và các khoản thanh toán kèm mã tiền. Đối chiếu từng mẫu được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 32 ---
- Update Email:
◦ Require:
▪ Change unit of Initial balance to the selected currency: Format: [Initial
balance] [Currency].
• Example: 10,000 EUR
▪ Payment detail: Change unit of amount to the selected currency for these
fields: Onetime Fee, Discount Amount, Checkout Amount.
• Example: 10,000 EUR
◦ Apply for these emails:
▪ Email 45 – ID: E000029: Check out successful (One-time payment -
Forex/Crypto/Stock) WMT_Email & Notification.xlsx
▪ Email 60 – ID: E000045: Check out successful (One-time payment -
Forex/Crypto/Stock) - for country do not send E-contract WMT_Email &
Notification.xlsx
▪ Email 23 – ID: E000011: Announcement of user’s successful payment
WMT_Email & Notification.xlsx
▪ Email 48 – ID: E000032: Checkout with Bank Transfer - VietLocalPay
WMT_Email & Notification.xlsx
▪ Email 30 – ID: E000018: Checkout with Bank Transfer WMT_Email &
Notification.xlsx
~~~

<a id="topic-9"></a>

### 09. Thanh toán 2-Phase

**User story 7.9.1** · [trang 32](../../FRD_Package%20with%20multi%20currency.pdf#page=32)

> As a customer, I want to check out a Challenge package using my preferred supported currency, so that I can purchase the package in the currency that is most convenient for me.

<a id="ac-09-01"></a>

#### AC-09-01 — Đơn vị phí và giảm giá của 2-Phase

§7.9.3 · Trang [32](../../FRD_Package%20with%20multi%20currency.pdf#page=32), [33](../../FRD_Package%20with%20multi%20currency.pdf#page=33) · **FE · Backend**

Gắn đơn vị đã chọn vào số dư và số tiền thanh toán. Phân biệt giảm giá cố định với giảm theo tỷ lệ.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 32 ---
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=39251-172126&t=p5giHIQRuvK1ZqDD-4
--- Trang 33 ---
• In check out screen (as the same [Instant] Checkout with multicurrency package)
◦ At Initial Balance field of the package information:
▪ Format: [Initial Balance] [Currency]. Example: 10,000 USD
◦ Currency of Checkout amount is selected currency
◦ Discount amount: Currency of discount amount is selected currency
▪ For fixed-amount discount type:
• Discount Amount = Discount Amount (USD) * Currency Rate
(Currency Rate from BO → Package → Multi-Currency →
Currency Rate)
▪ For percentage discount type displays the corresponding percentage value
directly (no conversion needed)
~~~

<a id="ac-09-02"></a>

#### AC-09-02 — Phí xử lý

§7.9.3 · Trang [34](../../FRD_Package%20with%20multi%20currency.pdf#page=34) · **FE · Backend · Internal Service**

Đổi phí xử lý sang đồng tiền đã chọn bằng Currency Rate trong Back Office.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 34 ---
◦ Processing Fee: convert to the selected currency (use Currency Rate from Currency
Rate from BO → Package → Multi-Currency → Currency Rate)
~~~

<a id="ac-09-03"></a>

#### AC-09-03 — Quy đổi sang tiền tệ phương thức thanh toán

§7.9.3 · Trang [34](../../FRD_Package%20with%20multi%20currency.pdf#page=34) · **FE · Backend · Internal Service**

Giữ số tiền nếu trùng đơn vị. Nếu khác, đổi về USD rồi dùng tỷ giá của phương thức khi cần.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 34 ---
◦ Equivalent amount: convert to payment method currency:
▪ If the selected currency is the same with payment method currency, do not
convert anything.
• Example: package 30 JPY, do not use convert from Country to
convert equivalent amount, keep that value for payment method.
• Note: still convert to USD (use Currency Rate from Currency Rate
from BO → Package → Multi-Currency → Currency Rate) to
display value by USD for Wallet Transaction
▪ If the payment method requires currency USD and user checkout with
multicurrency # USD => use Currency Rate from Currency Rate from BO
→ Package → Multi-Currency → Currency Rate.
• Equivalent amount = Checkout amount [Currency] / Currency Rate
▪ If the payment method currency is not USD and the selected currency
(Checkout amount) is also not USD.
• Convert layer 1: Convert checkout amount to USD:
o Use Currency Rate from Currency Rate from BO →
Package → Multi-Currency → Currency Rate: Formula =
Checkout amount / Currency Rate
• Convert layer 2: Convert USD to payment method currency:
o Use Currency Rate from BO > Country > Currency:
Formula Equivalent amount = Convert to USD amount *
Rate.
~~~

<a id="ac-09-04"></a>

#### AC-09-04 — Lịch sử giao dịch

§7.9.3 · Trang [34](../../FRD_Package%20with%20multi%20currency.pdf#page=34) · **FE · Backend**

Lưu hoặc hiển thị tiền gốc, giá trị USD và số tiền tương đương theo quy tắc Transaction History.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-07](#q-07) Hiển thị USD ra sao?

~~~text
--- Trang 34 ---
• Transaction History: (as the same [Instant] Checkout with multicurrency package)
◦ Amount: Format [Checkout amount] [Currency]
◦ Convert to USD: Format: [Checkout amount] USD. Convert the Checkout Amount to
USD based on the stored conversion rate. (this is new column next to Amount field)
▪ When the amount field is USD, display “-” in this field.
◦ Equivalent amount: [Equivalent amount] [Payment method currency]
~~~

<a id="ac-09-05"></a>

#### AC-09-05 — Hoa hồng affiliate

§7.9.3 · Trang [34](../../FRD_Package%20with%20multi%20currency.pdf#page=34), [35](../../FRD_Package%20with%20multi%20currency.pdf#page=35) · **Backend · Internal Service**

Quy đổi Checkout Amount về USD trước khi tính hoa hồng Affiliate Partner.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 34 ---
• Affiliate: (as the same [Instant] Checkout with multicurrency package)
--- Trang 35 ---
◦ For the AP commission calculation, convert Checkout amount to USD (in case the
selected currency # USD)
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
◦ Email:
▪ For field Checkout Amount: [Checkout Amount] USD in Email: apply
value after converting to USD of checkout amount.
• Example: Checkout amount = 30 EUR => 34.84 USD ==> Display
34.84 in email and keep unit USD.
▪ Email applies:
• AF4 - Inform AP has new commission transaction: WMT_Email
& Notification.xlsx
• AF8 - Reject Commission Transaction: WMT_Email &
Notification.xlsx
~~~

<a id="ac-09-06"></a>

#### AC-09-06 — Bring a Friend

§7.9.3 · Trang [35](../../FRD_Package%20with%20multi%20currency.pdf#page=35) · **Backend · Internal Service**

Dùng giá trị thanh toán của người được giới thiệu sau quy đổi USD cho Bring a Friend.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 35 ---
• Bring a Friend: (as the same [Instant] Checkout with multicurrency package)
◦ For the BAF calculation, convert Checkout amount of Referrals to USD (in case the
selected currency # USD)
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
~~~

<a id="ac-09-07"></a>

#### AC-09-07 — Ví USD

§7.9.3 · Trang [35](../../FRD_Package%20with%20multi%20currency.pdf#page=35) · **Backend · Internal Service**

Ghi số tiền giao dịch Purchase vào ví bằng USD theo cách đổi tại checkout.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 35 ---
• Wallet: (as the same [Instant] Checkout with multicurrency package)
◦ For the type Purchase: Amount must convert to USD: refer to above checkout AC.
~~~

<a id="ac-09-08"></a>

#### AC-09-08 — Tạo trading account

§7.9.3 · Trang [35](../../FRD_Package%20with%20multi%20currency.pdf#page=35) · **Backend · Internal Service**

Lưu đồng tiền khi tạo tài khoản Phase 1 sau checkout thành công.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 35 ---
• Create trading account:
◦ For phase 1:
▪ When Trader completed checkout with the selected currency, The trading
account creation process runs:
• The trading account of phase 1 stores Currency = the selected
currency
~~~

<a id="ac-09-09"></a>

#### AC-09-09 — Email

§7.9.3 · Trang [36](../../FRD_Package%20with%20multi%20currency.pdf#page=36) · **Backend · Internal Service**

Gửi email có số dư ban đầu và các khoản thanh toán kèm mã tiền. Đối chiếu từng mẫu được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 36 ---
- Update Email:
◦ Require:
▪ Change unit of Initial balance to the selected currency: Format: [Initial
balance] [Currency].
• Example: 10,000 EUR
▪ Payment detail: Change unit of amount to the selected currency for these
fields: Onetime Fee, Discount Amount, Checkout Amount.
• Example: 10,000 EUR
◦ Apply for these emails:
▪ Email ID TSE0000016: Create Trading account for phase 1 - MT5
WCT_Email, notification, tooltips template.xlsx
▪ Email CL6 Announcement of user’s successful payment WMT_Email &
Notification.xlsx
▪ Email 48 – ID: E000032: Checkout with Bank Transfer - VietLocalPay
WMT_Email & Notification.xlsx
▪ Email 30 – ID: E000018: Checkout with Bank Transfer WMT_Email &
Notification.xlsx
~~~

<a id="ac-09-10"></a>

#### AC-09-10 — HubSpot

§7.9.3 · Trang [36](../../FRD_Package%20with%20multi%20currency.pdf#page=36) · **Backend · Internal Service**

Gửi Amount đã đổi sang USD cho HubSpot. One-time Fee và Initial Balance giữ đơn vị theo FRD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 36 ---
• Hubspot:
◦ Amount: USD
◦ Get amount convert to USD to hubspot
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
◦ One time Fee: [Checkout amount] [Currency]
◦ Initial balance: [Initial balance] [Currency
~~~

<a id="topic-10"></a>

### 10. Thanh toán 1-Phase

**User story 7.10.1** · [trang 37](../../FRD_Package%20with%20multi%20currency.pdf#page=37)

> As a customer, I want to check out a 1-Phase Challenge package using my preferred supported currency, so that I can purchase the package in the currency that is most convenient for me.

<a id="ac-10-01"></a>

#### AC-10-01 — Đơn vị phí và giảm giá của 1-Phase

§7.10.3 · Trang [37](../../FRD_Package%20with%20multi%20currency.pdf#page=37) · **FE · Backend**

Gắn đơn vị đã chọn vào số dư và số tiền thanh toán. Phân biệt giảm giá cố định với giảm theo tỷ lệ.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 37 ---
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=39251-172126&t=p5giHIQRuvK1ZqDD-4
• In check out screen (as the same [2-Phase Challenge] Checkout with multicurrency package)
◦ At Initial Balance field of the package information:
▪ Format: [Initial Balance] [Currency]. Example: 10,000 USD
◦ Currency of Checkout amount is selected currency
◦ Discount amount: Currency of discount amount is selected currency
▪ For fixed-amount discount type:
• Discount Amount = Discount Amount (USD) * Currency Rate (Currency Rate
from BO → Package → Multi-Currency → Currency Rate)
▪ For percentage discount type displays the corresponding percentage value
directly (no conversion needed)
~~~

<a id="ac-10-02"></a>

#### AC-10-02 — Phí xử lý

§7.10.3 · Trang [37](../../FRD_Package%20with%20multi%20currency.pdf#page=37) · **FE · Backend · Internal Service**

Đổi phí xử lý sang đồng tiền đã chọn bằng Currency Rate trong Back Office.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 37 ---
◦ Processing Fee: convert to the selected currency (use Currency Rate from Currency
Rate from BO → Package → Multi-Currency → Currency Rate)
~~~

<a id="ac-10-03"></a>

#### AC-10-03 — Quy đổi sang tiền tệ phương thức thanh toán

§7.10.3 · Trang [37](../../FRD_Package%20with%20multi%20currency.pdf#page=37), [38](../../FRD_Package%20with%20multi%20currency.pdf#page=38) · **FE · Backend · Internal Service**

Giữ số tiền nếu trùng đơn vị. Nếu khác, đổi về USD rồi dùng tỷ giá của phương thức khi cần.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý?

~~~text
--- Trang 37 ---
◦ Equivalent amount: convert to payment method currency:
▪ If the selected currency is the same with payment method currency, do not
convert anything.
• Example: package 30 JPY, do not use convert from Country to convert
equivalent amount, keep that value for payment method.
• Note: still convert to USD (use Currency Rate from Currency Rate from BO →
Package → Multi-Currency → Currency Rate) to display value by USD for
Wallet Transaction
--- Trang 38 ---
▪ If the payment method requires currency USD and user checkout with
multicurrency # USD => use Currency Rate from Currency Rate from BO
→ Package → Multi-Currency → Currency Rate.
• Equivalent amount = Checkout amount [Currency] / Currency Rate
▪ If the payment method currency is not USD and the selected currency
(Checkout amount) is also not USD.
• Convert layer 1: Convert checkout amount to USD:
◦ Use Currency Rate from Currency Rate from BO → Package → Multi-
Currency → Currency Rate: Formula = Checkout amount / Currency Rate
• Convert layer 2: Convert USD to payment method currency:
◦ Use Currency Rate from BO > Country > Currency: Formula Equivalent
amount = Convert to USD amount * Rate.
~~~

<a id="ac-10-04"></a>

#### AC-10-04 — Lịch sử giao dịch

§7.10.3 · Trang [38](../../FRD_Package%20with%20multi%20currency.pdf#page=38) · **FE · Backend**

Lưu hoặc hiển thị tiền gốc, giá trị USD và số tiền tương đương theo quy tắc Transaction History.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-07](#q-07) Hiển thị USD ra sao?

~~~text
--- Trang 38 ---
• Transaction History: (as the same [2-Phase Challenge] Checkout with multicurrency
package)
◦ Amount: Format [Checkout amount] [Currency]
◦ Convert to USD: Format: [Checkout amount] USD. Convert the Checkout Amount to
USD based on the stored conversion rate. (this is new column next to Amount field)
▪ When the amount field is USD, display "-" in this field.
◦ Equivalent amount: [Equivalent amount] [Payment method currency]
~~~

<a id="ac-10-05"></a>

#### AC-10-05 — Hoa hồng affiliate

§7.10.3 · Trang [38](../../FRD_Package%20with%20multi%20currency.pdf#page=38) · **Backend · Internal Service**

Quy đổi Checkout Amount về USD trước khi tính hoa hồng Affiliate Partner.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 38 ---
• Affiliate: (as the same [2-Phase Challenge] Checkout with multicurrency package)
◦ For the AP commission calculation, convert Checkout amount to USD (in case the
selected currency # USD)
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
◦ Email: For field Checkout Amount: [Checkout Amount] USD in Email: apply value
after converting to USD of checkout amount. Email applies: AF4, AF8
~~~

<a id="ac-10-06"></a>

#### AC-10-06 — Bring a Friend

§7.10.3 · Trang [38](../../FRD_Package%20with%20multi%20currency.pdf#page=38), [39](../../FRD_Package%20with%20multi%20currency.pdf#page=39) · **Backend · Internal Service**

Dùng giá trị thanh toán của người được giới thiệu sau quy đổi USD cho Bring a Friend.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 38 ---
• Bring a Friend: (as the same [2-Phase Challenge] Checkout with multicurrency package)
◦ For the BAF calculation, convert Checkout amount of Referrals to USD (in case the
selected currency # USD)
--- Trang 39 ---
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
~~~

<a id="ac-10-07"></a>

#### AC-10-07 — Ví USD

§7.10.3 · Trang [39](../../FRD_Package%20with%20multi%20currency.pdf#page=39) · **Backend · Internal Service**

Ghi số tiền giao dịch Purchase vào ví bằng USD theo cách đổi tại checkout.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 39 ---
• Wallet: (as the same [2-Phase Challenge] Checkout with multicurrency package)
◦ For the type Purchase: Amount must convert to USD: refer to above checkout AC.
~~~

<a id="ac-10-08"></a>

#### AC-10-08 — Tạo trading account

§7.10.3 · Trang [39](../../FRD_Package%20with%20multi%20currency.pdf#page=39) · **Backend · Internal Service**

Tạo tài khoản Phase 1 với đồng tiền đã chọn và group tương ứng của gói hoặc cấu hình tùy chỉnh.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 39 ---
• Create trading account:
◦ For phase 1: refer to US Create trading account for phase 1 when user check out
successfully FRD_FO_One-Phase Package.docx
▪ When Trader completed checkout with the selected currency, The trading
account creation process runs:
• The trading account of phase 1 stores Currency = the selected currency
• Group: the group configured for the selected currency (Supported Currency of
the package, or Customize 1-Phase Challenge → Groups of the selected
currency)
~~~

<a id="ac-10-09"></a>

#### AC-10-09 — HubSpot

§7.10.3 · Trang [39](../../FRD_Package%20with%20multi%20currency.pdf#page=39) · **Backend · Internal Service**

Gửi Amount đã đổi sang USD cho HubSpot. One-time Fee và Initial Balance giữ đơn vị theo FRD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 39 ---
• Hubspot:
◦ Amount: USD
◦ Get amount convert to USD to hubspot
▪ Formula = Checkout amount (Currency) / Currency Rate (Get Currency
Rate from BO > Package Management > Multicurrency > Currency Rate
management)
◦ One time Fee: [Checkout amount] [Currency]
◦ Initial balance: [Initial balance] [Currency
~~~

<a id="ac-10-10"></a>

#### AC-10-10 — Email

§7.10.3 · Trang [39](../../FRD_Package%20with%20multi%20currency.pdf#page=39), [40](../../FRD_Package%20with%20multi%20currency.pdf#page=40) · **Backend · Internal Service**

Gửi email có số dư ban đầu và các khoản thanh toán kèm mã tiền. Đối chiếu từng mẫu được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 39 ---
• Update Email:
◦ Require:
▪ Change unit of Initial balance to the selected currency: Format: [Initial
balance] [Currency].
• Example: 10,000 EUR
▪ Payment detail: Change unit of amount to the selected currency for these
fields: Onetime Fee, Discount Amount, Checkout Amount.
• Example: 10,000 EUR
--- Trang 40 ---
◦ Apply for these emails:
▪ Email ID TSE0000016: Create Trading account for phase 1 - MT5
WCT_Email, notification, tooltips template.xlsx
▪ Email CL6 Announcement of user's successful payment WMT_Email &
Notification.xlsx
▪ Email 48 – ID: E000032: Checkout with Bank Transfer - VietLocalPay
WMT_Email & Notification.xlsx
▪ Email 30 – ID: E000018: Checkout with Bank Transfer WMT_Email &
Notification.xlsx
~~~

<a id="topic-11"></a>

### 11. Chuyển giai đoạn 2-Phase

**User story 7.11.1** · [trang 40](../../FRD_Package%20with%20multi%20currency.pdf#page=40)

> As a customer, I want to upgrade to the next phase of my 2-Phase Challenge package, so that I can continue progressing through the 2-Phase Challenge after meeting the requirements of the current phase.

<a id="ac-11-01"></a>

#### AC-11-01 — Tạo tài khoản giai đoạn tiếp theo

§7.11.4 · Trang [40](../../FRD_Package%20with%20multi%20currency.pdf#page=40), [41](../../FRD_Package%20with%20multi%20currency.pdf#page=41) · **Backend · Internal Service**

Phase 2 và Funded kế thừa đồng tiền từ Phase 1. Cần xác định group dự phòng nếu cấu hình bị xóa.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-10](#q-10) Group nào? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 40 ---
• Create trading account:
◦ Phase 2: refer to Upgrading from Phase 1 to Phase 2 in the Challenge Plan
FRD_WMT_Challenge_FE-1.0.docx
▪ The currency of phase 2 is the same as phase 1.
▪ In case that currency is deleted for this balance, stored and use this group
for this phase.
◦ Funded Stage: refer to Upgrading from Phases 2 to Funded Account
FRD_WMT_Challenge_FE-1.0.docx
--- Trang 41 ---
▪ The currency of a funded account is the same as in phase 1.
▪ In case that currency is deleted for this balance, stored and use this group
for funded phase.
~~~

<a id="ac-11-02"></a>

#### AC-11-02 — Chứng chỉ

§7.11.4 · Trang [41](../../FRD_Package%20with%20multi%20currency.pdf#page=41) · **Backend · Internal Service**

Gắn đơn vị tiền vào số dư ban đầu trên chứng chỉ ở các mốc được liệt kê.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 41 ---
• Certificate:
◦ Phase 1: Format of initial balance: [Initial balance] [Currency]
▪ Refer to US: Automatically generate a certificate of challenge when pass
the phase 1   FRD_WMT_Certificates_1.0.docx
◦ Phase 2: Format of initial balance: [Initial balance] [Currency]
▪ Refer to US: Automatically generate a certificate of challenge when pass
the phase 2  FRD_WMT_Certificates_1.0.docx
◦ Funded account: Format of initial balance: [Initial balance] [Currency]
▪ Refer to US: Automatically generate a certificate of challenge when user
confirms to Funded Account  FRD_WMT_Certificates_1.0.docx
~~~

<a id="ac-11-03"></a>

#### AC-11-03 — Email

§7.11.4 · Trang [41](../../FRD_Package%20with%20multi%20currency.pdf#page=41), [42](../../FRD_Package%20with%20multi%20currency.pdf#page=42), [43](../../FRD_Package%20with%20multi%20currency.pdf#page=43) · **Backend · Internal Service**

Giữ đơn vị tiền của số dư trong từng mẫu email nâng giai đoạn.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-02](#q-02) cTrader đến đâu?

~~~text
--- Trang 41 ---
• Update Email:
◦ Require:
▪ Change unit of Initial balance to the selected currency: Format: [Initial
balance] [Currency].
• Example: 10,000 EUR
◦ Apply for these emails:
▪ Scope for MT5
• TSE0000017 Create trading account for phase 2 WCT_Email,
notification, tooltips template.xlsx
• TSE0000018 Create trading account for Funded Account
WCT_Email, notification, tooltips template.xlsx
• TSE000005, Reach Rish Consistency [RC value of Option 1]%
first time (Current balance ≥ Initial balance)
• TSE000006, Reach Rish Consistency [RC value of Option 1]%
second time
• TSE000007, Reach Rish Consistency [RC value of Option 2]%
first time (Current balance ≥ Initial balance)
--- Trang 42 ---
• TSE000008, Reach Rish Consistency second time  (For [RC value
of Option 2])
• TSE000009, Create demo trading account
• TSE000010, Reach Rish Consistency  [RC value of Option 1]%
first time (Current balance < Initial balance)
• TSE0000011, Reach Rish Consistency [RC value of Option 2]%
first time (Current balance < Initial balance)
• TSE0000012, Trading account is breaching RC in phase 1
• TSE0000013, Trading account is disabled trading function due to
breaching RC 1st
• TSE0000014, Trading account is terminated due to breaching RC
2nd
• TSE0000015, Trading account is terminated due to breaching RC-
Funded Account
• TSE0000016, Create Trading account for phase 1
• TSE0000017, Create trading account for phase 2
• TSE0000018, Create trading account for Funded Account
• TSE0000019, Failed a Challenge
• TSE0000021, Reach Max Total Loss
▪ Scope for CTrader
• TSE0000020, Trading account is terminated due to breaching RC
(RCT)
• TSE0000022, Create master account
• TSE0000023, Create demo trading account for Match Trader /
cTrader
• TSE0000024, Create Trading account for phase 1 (Match
Trader/cTrader)
• TSE0000025, Create trading account for phase 2 (Match
Trader/ctrader)
--- Trang 43 ---
• TSE0000026, Create trading account for Funded Account (Match
Trader/ctrader)
~~~

<a id="topic-12"></a>

### 12. Lên Funded từ 1-Phase

**User story 7.12.1** · [trang 43](../../FRD_Package%20with%20multi%20currency.pdf#page=43)

> As a customer, I want to upgrade to the Funded Account of my 1-Phase Challenge package, so that I can continue progressing through the 1-Phase Challenge after meeting the requirements of Phase 1.

<a id="ac-12-01"></a>

#### AC-12-01 — Yêu cầu lên funded

§7.12.4 · Trang [43](../../FRD_Package%20with%20multi%20currency.pdf#page=43) · **Backend · Internal Service**

Ghi đồng tiền của tài khoản Phase 1 trong yêu cầu lên Funded.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 43 ---
• Request a move to the funded account round: refer to US Request a move to the funded
account round FRD_FO_One-Phase Package.docx
◦ The upgrade request created in BO keeps the currency of the trading account of phase 1.
~~~

<a id="ac-12-02"></a>

#### AC-12-02 — Tạo tài khoản giai đoạn tiếp theo

§7.12.4 · Trang [43](../../FRD_Package%20with%20multi%20currency.pdf#page=43) · **Backend · Internal Service**

Tạo tài khoản Funded với đồng tiền của Phase 1. Làm rõ group cần dùng khi mất cấu hình.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-10](#q-10) Group nào? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 43 ---
• Create trading account:
◦ Funded Account: refer to Confirm the terms and conditions to Upgrading from
Phases 1 to Funded Account FRD_FO_One-Phase Package.docx
▪ The currency of a funded account is the same as in phase 1.
▪ In case that currency is deleted for this balance, stored and use this group for
funded phase.
~~~

<a id="ac-12-03"></a>

#### AC-12-03 — Chứng chỉ

§7.12.4 · Trang [43](../../FRD_Package%20with%20multi%20currency.pdf#page=43), [44](../../FRD_Package%20with%20multi%20currency.pdf#page=44) · **Backend · Internal Service**

Đưa đơn vị số dư vào chứng chỉ Phase 1 và Funded.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 43 ---
• Certificate:
◦ Phase 1: Format of initial balance: [Initial balance] [Currency]
▪ Refer to US: Automatically generate a certificate of challenge when passing phase
1 FRD_WMT_Certificates_1.0.docx
◦ Funded account: Format of initial balance: [Initial balance] [Currency]
--- Trang 44 ---
▪ Refer to US: Automatically generate a certificate when user created funded account
successfully FRD_WMT_Certificates_1.0.docx
~~~

<a id="ac-12-04"></a>

#### AC-12-04 — E-contract DocuSeal

§7.12.4 · Trang [44](../../FRD_Package%20with%20multi%20currency.pdf#page=44) · **Backend · Internal Service**

Ghi One-time Fee và Initial Balance kèm mã tiền trong hợp đồng Funded.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 44 ---
• E-contract (Docuseal): Create an e-contract – Funded (One-phase Challenge)
FRD_DocuSeal-1.0.
◦ One time Fee: [Checkout amount] [Currency]
◦ Initial balance: [Initial balance] [Currency]
~~~

<a id="ac-12-05"></a>

#### AC-12-05 — Email

§7.12.4 · Trang [44](../../FRD_Package%20with%20multi%20currency.pdf#page=44) · **Backend · Internal Service**

Đối chiếu đơn vị của số dư ban đầu trong từng mẫu email 1-Phase được nêu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 44 ---
• Update Email:
◦ Require:
▪ Change unit of Initial balance to the selected currency: Format: [Initial balance]
[Currency].
• Example: 10,000 EUR
◦ Apply for these emails:
▪ Scope for MT5
• TSE0000030 Create trading account for Funded Account (One Phase)
WCT_Email, notification, tooltips template.xlsx
• The emails of the MT5 scope in [2-Phase Challenge] Upgrade to phase in 2-
Phase Challenge package that are sent for the 1-Phase Challenge trading
accounts (TSE000005 – TSE0000015, TSE0000019, TSE0000021)
~~~

<a id="topic-13"></a>

### 13. Hoàn tiền 2-Phase

**User story 7.13.1** · [trang 45](../../FRD_Package%20with%20multi%20currency.pdf#page=45)

> As a customer, I want to request a refund for my 2-Phase Challenge package, so that I can recover my payment when I meet the refund eligibility requirements.

<a id="ac-13-01"></a>

#### AC-13-01 — Request a refund for phase 2

§7.13.4.1 · Trang [45](../../FRD_Package%20with%20multi%20currency.pdf#page=45) · **FE · Backend · Internal Service**

Phí hoàn cho Phase 2 bằng Checkout amount USD nhân tỷ lệ hoàn của tài khoản.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 45 ---
7.13.4.1. Request a refund for phase 2
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=11829-313255&t=xXvrjCBTL3FMnkcP-4
Refer to US Request a Refund for phase 2  FRD_WMT_Challenge_FE-1.0.docx
− Challenge Fee (Label): Display challenge fee of this account
o Formula: Challenge Fee = Checkout amount USD of this challenge * Refund ratio
of this trading account
o Checkout amount USD of this challenge – refer to field Convert checkout amount
to USD in User story [Challenge] Checkout with multicurrency package
o Unit: USD
~~~

<a id="ac-13-02"></a>

#### AC-13-02 — Request a refund for funded account

§7.13.4.2 · Trang [45](../../FRD_Package%20with%20multi%20currency.pdf#page=45), [46](../../FRD_Package%20with%20multi%20currency.pdf#page=46), [47](../../FRD_Package%20with%20multi%20currency.pdf#page=47) · **FE · Backend · Internal Service**

Tổng hoàn có hai thành phần. Phần lợi nhuận của hai pha được cộng trước khi đổi sang USD.

> **PDF** · Trang 47 chỉ có hình. Hai pha đóng góp 80% × 1.000 EUR và 90% × 500 EUR. Tổng 1.250 EUR ÷ 0,92 ≈ 1.358,70 USD là Profit Share. Chú thích “Final amount refunded” có thể khiến người đọc bỏ sót phí hoàn tại trang 46. Đối chiếu “Check amount USD” với “Checkout amount USD” ở trang 45.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào? · [Q-16](#q-16) Hoàn khoản nào?

~~~text
--- Trang 45 ---
7.13.4.2. Request a refund for funded account
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=11829-313255&t=xXvrjCBTL3FMnkcP-4
Refer to US View Challenge Refund Information and Request A Refund for funded account
stage
--- Trang 46 ---
• Refund Amount: Formula: Refund amount = Check amount USD of this challenge
package * Refund ratio% + Profit Share
o Profit Share = (Profit Share - Phase 1 of this trading account * Closed Net Profit
of trading account for phase 1 + Profit Share - Phase 2 of this trading account *
Closed Net Profit of trading account for phase 2) / Currency Rate (Currency Rate
from BO → Package → Multi-Currency → Currency Rate)
o If currency of trading account is USD, Currency rate = 1
o Unit: USD
• Profit Share (Label): Display Profit Share of this account
o Formula: Profit Share = (Profit Share - Phase 1 of this trading account * Closed
Net Profit of trading account for phase 1 + Profit Share - Phase 2 of this trading
account * Closed Net Profit of trading account for phase 2) / Currency Rate
o If currency of trading account is USD, Currency rate = 1
o Unit: USD
~~~

<a id="topic-14"></a>

### 14. Hoàn tiền 1-Phase

**User story 7.14.1** · [trang 48](../../FRD_Package%20with%20multi%20currency.pdf#page=48)

> As a customer, I want to request a refund for my 1-Phase Challenge package, so that I can recover my payment when I meet the refund eligibility requirements.

<a id="ac-14-01"></a>

#### AC-14-01 — Request a refund for phase 1

§7.14.5 · Trang [48](../../FRD_Package%20with%20multi%20currency.pdf#page=48) · **FE · Backend · Internal Service**

Tiền hoàn ở Phase 1 chỉ gồm Challenge Fee tính theo USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 48 ---
7.14.5. Request a refund for phase 1
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=11829-313255&t=xXvrjCBTL3FMnkcP-4
Refer to US Request A Refund for phase 1 FRD_FO_One-Phase Package.docx
• Challenge Fee (Label): Display challenge fee of this account
◦ Formula: Challenge Fee = Checkout amount USD of this challenge * Refund ratio of
this trading account
◦ Checkout amount USD of this challenge – refer to field Convert checkout amount to
USD in User story [1-Phase Challenge] Checkout with multicurrency package
◦ Unit: USD
• Total Refund Amount (Label): Formula: Total Refund Amount = Challenge Fee
◦ Unit: USD
~~~

<a id="ac-14-02"></a>

#### AC-14-02 — View Challenge Refund Information

§7.14.6 · Trang [48](../../FRD_Package%20with%20multi%20currency.pdf#page=48), [49](../../FRD_Package%20with%20multi%20currency.pdf#page=49) · **FE · Backend · Internal Service**

Đọc ngưỡng và kết quả theo đồng tiền tài khoản. Phần phí và lợi nhuận hoàn dùng USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 48 ---
7.14.6. View Challenge Refund Information
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=11829-313255&t=xXvrjCBTL3FMnkcP-4
--- Trang 49 ---
Refer to US View Challenge Refund Information FRD_FO_One-Phase Package.docx
• Refund Amount: Formula: Refund amount = Check amount USD of this challenge package
* Refund ratio% + Profit Share
◦ Profit Share = (Profit Share - Phase 1 of this trading account * Closed Net Profit of
trading account for phase 1) / Currency Rate (Currency Rate from BO → Package →
Multi-Currency → Currency Rate)
◦ If currency of trading account is USD, Currency rate = 1
◦ Unit: USD
• Refund objectives:
◦ Total payout amount >= [Initial Balance of this trading account * Minimum Profit to
Withdraw Refund %] [Currency]
◦ Current Result – Total payout amount: [Total payout amount] [Currency]. Total payout
amount is calculated in the currency of the trading account.
~~~

<a id="ac-14-03"></a>

#### AC-14-03 — Request a refund for funded account

§7.14.7 · Trang [49](../../FRD_Package%20with%20multi%20currency.pdf#page=49) · **FE · Backend · Internal Service**

Khi lên Funded, cộng Challenge Fee với Profit Share của một pha, cùng đơn vị USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 49 ---
7.14.7. Request a refund for funded account
Refer to US Request A Refund for funded account stage FRD_FO_One-Phase Package.docx
• Challenge Fee (Label): Display challenge fee of this account
◦ Formula: Challenge Fee = Checkout amount USD of this challenge * Refund ratio of
this trading account
◦ Unit: USD
• Profit Share (Label): Display Profit Share of this account
◦ Formula: Profit Share = (Profit Share - Phase 1 of this trading account * Closed Net
Profit of trading account for phase 1) / Currency Rate
◦ If currency of trading account is USD, Currency rate = 1
◦ Unit: USD
• Total Refund Amount (Label): Formula: Total Refund Amount = Challenge Fee + Profit
Share
◦ Unit: USD
~~~

<a id="topic-15"></a>

### 15. WeTrader · Chi tiết tài khoản

**User story 7.15.1** · [trang 50](../../FRD_Package%20with%20multi%20currency.pdf#page=50)

> As an Admin, I want to view the WeTrader account details for each supported currency, so that I can manage and review account information accurately across multiple currencies.

<a id="ac-15-01"></a>

#### AC-15-01 — Số dư, biểu đồ và lịch sử WeTrader

§7.15.4 · Trang [50](../../FRD_Package%20with%20multi%20currency.pdf#page=50), [51](../../FRD_Package%20with%20multi%20currency.pdf#page=51) · **FE · Backend**

Cập nhật số dư, biểu đồ, mục tiêu, lịch sử và thống kê theo đồng tiền của tài khoản WeTrader.

> **PDF** · Trang 51 minh họa tooltip “Balance: 88,256.65 EUR”. Ảnh Initial Balance dùng “$30,000” trong khi mô tả yêu cầu [Initial Balance] [Currency], ví dụ 10,000 USD. Chưa chốt cách hiển thị ký hiệu hay mã.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-15](#q-15) Định dạng số dư?

~~~text
--- Trang 50 ---
• In We Traders List > Instant screen: At Initial Balance field of the trading information:
◦ Format: [Initial Balance] [Currency]. Example: 10,000 USD
• In We Traders List > 2-Phase Challenge screen: At Initial Balance field of the trading
information:
◦ Format: [Initial Balance] [Currency]. Example: 10,000 USD
• In We Traders List > 1-Phase screen: At Initial Balance field of the trading information:
◦ Format: [Initial Balance] [Currency]. Example: 10,000 USD
--- Trang 51 ---
• In Account Details - We Traders screen:
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=46056-286834&t=xXvrjCBTL3FMnkcP-4
◦ Balance Chart:
▪ In title: Balance (Currency)
▪ Vertical axis: Remove USD, display 0
▪ Point hover content: Balance: [Balance] [Currency]
◦ Initial Balance section: Format: [Initial Balance] [Currency]. Example: 10,000 USD
◦ Trading Objectives:
▪ Update currency based on the initial balance unit in these field:
• Daily Loss
• Total Loss
◦ In trading history tab:
▪ Remove USD in table and trading history details, replace the selected
currency of this trading account.
◦ Statistics tab:
▪ Remove USD, replace the selected currency of this trading account.
◦ Apply the Account Details changes above for the trading accounts of 1-Phase Challenge
(Phase 1 and Funded Account).
~~~

<a id="topic-16"></a>

### 16. Yêu cầu lợi nhuận của trader

**User story 7.16.1** · [trang 52](../../FRD_Package%20with%20multi%20currency.pdf#page=52)

> As a customer, I want to submit a Profit Request in the currency of my trading account, so that I can receive my profit based on the supported currency of my account.

<a id="ac-16-01"></a>

#### AC-16-01 — Phạm vi tài khoản yêu cầu lợi nhuận

§7.16.4 · Trang [52](../../FRD_Package%20with%20multi%20currency.pdf#page=52) · **FE · Backend · Internal Service**

Phạm vi áp dụng gồm tài khoản 1-Phase theo cùng cách xử lý với 2-Phase.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì?

~~~text
--- Trang 52 ---
Apply for the trading accounts of 1-Phase Challenge the same as 2-Phase Challenge.
~~~

<a id="ac-16-02"></a>

#### AC-16-02 — Profit request > Profit Request list

§7.16.4.1 · Trang [53](../../FRD_Package%20with%20multi%20currency.pdf#page=53) · **FE · Backend · Internal Service**

Bỏ USD cố định ở tiêu đề. Gắn đơn vị tiền vào số tiền và lợi nhuận ròng của từng dòng.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì?

~~~text
--- Trang 53 ---
7.16.4.1. Profit request > Profit Request list
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=27553-140488&t=xXvrjCBTL3FMnkcP-4
− Header title row of profit request list:
− Amount (USD) ==> Amount
o Data change from [Amount] to [Amount] [Currency]
− Net Profit to Receive (USD) ==> Net Profit to Receive
o Data change from [Net Profit to Receive] to [Net Profit to Receive]
[Currency]
~~~

<a id="ac-16-03"></a>

#### AC-16-03 — Profit request > Quest

§7.16.4.2 · Trang [53](../../FRD_Package%20with%20multi%20currency.pdf#page=53) · **FE · Backend · Internal Service**

Đổi nhãn Net Profit to Receive và hiển thị đơn vị trong danh sách Quest.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì?

~~~text
--- Trang 53 ---
7.16.4.2. Profit request > Quest
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=35890-174827&t=xXvrjCBTL3FMnkcP-4
− Header title row of quest list: Net Profit to Receive (USD) ==> Net Profit to Receive
o Data change from [Net Profit to Receive] to [Net Profit to Receive]
[Currency]
~~~

<a id="ac-16-04"></a>

#### AC-16-04 — Submit profit request

§7.16.4.3 · Trang [53](../../FRD_Package%20with%20multi%20currency.pdf#page=53), [54](../../FRD_Package%20with%20multi%20currency.pdf#page=54) · **FE · Backend · Internal Service**

Kiểm tra ngưỡng trước khi hiển thị lợi nhuận. Tính phần được nhận và đối chiếu số quy đổi USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 53 ---
7.16.4.3. Submit profit request
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=27553-175155&t=xXvrjCBTL3FMnkcP-4
When user submits a profit request, in the profit request details:
• Available Profit to Request: Read only field.
o If Account Profit Ratio < [minimum of profit ratio]: Display “-”
o If Account Profit Ratio >= [minimum of profit ratio]: Available Profit to Request
= Closed Net to Profit. Format: [Closed Net to Profit] [Currency]
• Convert to USD: Read only field
o Formula: Convert to USD = Available Profit to Request / Currency rate
corresponding to the currency of the trading account (Refer to Config Currency
Rate)
o Unit: USD
o Around 2 decimals
--- Trang 54 ---
o Display tooltip: Currently, the system uses USD as the standard payout currency
to ensure consistency and better fund management. Your profit will be converted
to USD before being deposited into the wallet
• Update email submit profit request:
o Email E000006 Submit Profit request WMT_Email & Notification.xlsx
▪ Update format Available Profit to Request: [Available Profit to Withdraw]
[Currency]
▪ Add new field: Convert to USD: [Convert to USD amount] USD (only
display this field when currency of trading account # USD)
~~~

<a id="ac-16-05"></a>

#### AC-16-05 — Confirm the Net Profit receive

§7.16.4.4 · Trang [54](../../FRD_Package%20with%20multi%20currency.pdf#page=54) · **FE · Backend · Internal Service**

Xác nhận Net Profit cùng số quy đổi USD nếu tài khoản dùng đồng tiền khác.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 54 ---
7.16.4.4. Confirm the Net Profit receive
Refer to US Confirm the Net Profit received FRD_PROFIT REQUEST.docx
https://www.figma.com/design/UiqMA8LpajKAj7jAsDknjf/-FO--WEMASTERTRADE--
2024-?node-id=27553-175076&t=xXvrjCBTL3FMnkcP-4
- Change the content of popup confirm:
• New Content for Multicurrency:
▪ If the currency of account # USD: “The profit you can request is [Net
Profit to Receive] [Currency], equivalent to [Convert to USD for Net
Profit to Receive] USD. Do you agree with this Net profit?”
▪ If the currency of account = USD: “The profit you can request is [Net
Profit to Receive] USD. Do you agree with this Net profit?”
~~~

<a id="topic-17"></a>

### 17. Danh sách tiền tệ

**User story 7.17.1** · [trang 54](../../FRD_Package%20with%20multi%20currency.pdf#page=54)

> As an administrator, I want to view currency so that I can adjust currency that trading account can use

<a id="ac-17-01"></a>

#### AC-17-01 — Display Currency List

§7.17.5.1 · Trang [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [56](../../FRD_Package%20with%20multi%20currency.pdf#page=56), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57), [54](../../FRD_Package%20with%20multi%20currency.pdf#page=54) · **FE · Backend**

Hiển thị mã, tên, thứ tự và hai tùy chọn hiển thị trên MT5 và cTrader. Lưu thứ tự khi kéo thả.

> **PDF** · Trang 55 gạch dòng “Status: Displays a toggle to enable or disable the currency.” Hai dòng kế tiếp là Display on Trading capital và Display on Customized package.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 55 ---
7.17.5.1. Display Currency List
- When Admin accesses Multi-Currency > Currency List, the system displays the list of
configured currencies.
- This functionality applies to both MT5 and cTrader tabs.
- The currency list contains the following columns:
o No.
o Currency: Displays the currency code (e.g., USD, EUR, GBP).
o Name: Displays the full name of the currency (e.g., US Dollar, Euro, British
Pound).
o Status: Displays a toggle to enable or disable the currency.
o Display on Trading capital?: Display Yes/No option toggle
o Display on Customized package?: Display Yes/No option toggle
o Delete: hide in USD currency. Refer to AC Delete currency
- Reorder:
o Admin can reorder currencies using the drag-and-drop scroll.
o The No. is automatically updated based on the new order after reordering.
o The currency order is saved and displayed consistently according to the updated
No. Order.
~~~

<a id="ac-17-02"></a>

#### AC-17-02 — Add new currency

§7.17.5.2 · Trang [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [56](../../FRD_Package%20with%20multi%20currency.pdf#page=56), [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57) · **FE · Backend**

Thêm đồng tiền chưa có trong danh sách. Kiểm tra tỷ giá với đồng tiền khác USD và giá trị của từng công tắc.

> **PDF** · “Active check box: Default Check” cuối trang 55 và câu điều kiện “If the currency is active status, it will be displayed in the currency list of the customized package on the client page” đầu trang 56 bị gạch. Hai công tắc hiển thị được mô tả mặc định ON. Kiểm tra riêng Active ở cấp gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 55 ---
7.17.5.2. Add new currency
UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---BO---
New?node-id=26279-61278&t=q33ezT5o3zSk35oo-4
• Admin can click Add new to add a new currency. The popup displays:
o Active check box: Default Check
--- Trang 56 ---
▪ If the currency is active status, it will be displayed in the currency list of
the customized package on the client page
o Display on Trading capital?: Toggle – default ON
▪ Meaning:
• ON: Display this currency on field Currency so that user select.
• OFF: Hide this currency on field Currency.
o Display on Customized package?: Toggle – default ON
▪ Meaning:
• ON: Display this currency on field Currency so that user select.
• OFF: Hide this currency on field Currency.
o Currency: Dropdown list – Required field - Support search for dropdown
▪ Call API to get the currency list. Format: [Currency]. Ex:  USD
▪ List Currency here
https://docs.google.com/spreadsheets/d/1q22sy77Cw3HWSom8AnjmjSeq3
uYcWrhS/edit?usp=sharing&ouid=105428219028242803744&rtpof=true
&sd=true
▪ Placeholder: Select currency
o Name: read-only, auto filled based on the selected currency.
o Text note: “When a new currency is added, Admin can access the Customized
Package configuration to set up the conditions for that currency by selecting the
currency and adjusting the corresponding configuration.”
o For required fields, If the value is null, display an error message: “Please fill out
this field”
o Add button: Click on this button, the system executes:
▪ If user adds a currency that already exists in the list, display an error:
[Currency] has been already added
▪ If the user adds a currency (Excluding USD) without a configured
currency rate, display the error message: “Please add the currency rate
first.”
▪ If there are no error: Create a record in the currency list
o Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-17-03"></a>

#### AC-17-03 — Enable/Disable Currency

§7.17.5.3 · Trang [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55), [56](../../FRD_Package%20with%20multi%20currency.pdf#page=56) · **FE · Backend**

Đối chiếu luồng xác nhận và hủy thay đổi theo từng màn hình được chọn.

> **PDF** · Phần “New update” nêu hai công tắc hiển thị. Phần “Old content” mô tả một Status toggle. Tránh triển khai đồng thời cả hai phiên bản.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-08](#q-08) Giao dịch dở dang? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 57 ---
7.17.5.3. Enable/Disable Currency
Apply this change for 2 new fields: Toggle Display on Trading capital and Display on
Customized package.
New update:
- Admin can enable or disable a currency using the toggle.
- The popup displays:
o Title: Change Currency Status?
o Message: Are you sure you want to enable/disable [Currency] for Trading
capital/Customized package?
▪ Enable or disable depend on the status of currency.
o If Admin clicks Confirm:
▪ The system updates the currency status.
▪ The toggle changes to the new status.
o If Admin clicks Cancel:
▪ The currency status remains unchanged.
The toggle returns/remains at its previous status.
Old content:
- Admin can enable or disable a currency using the Status toggle.
- The popup displays:
o Title: Change Currency Status?
o Message: Are you sure you want to enable/disable [Currency]?
▪ Enable or disable depend on the status of currency.
o If Admin clicks Confirm:
▪ The system updates the currency status.
▪ The toggle changes to the new status.
o If Admin clicks Cancel:
▪ The currency status remains unchanged.
▪ The toggle returns/remains at its previous status.
~~~

<a id="ac-17-04"></a>

#### AC-17-04 — Currency in Use

§7.17.5.4 · Trang [57](../../FRD_Package%20with%20multi%20currency.pdf#page=57), [58](../../FRD_Package%20with%20multi%20currency.pdf#page=58) · **FE · Backend**

Phân biệt giao dịch đang chờ với lượt checkout mới sau khi tắt hoặc xóa một đồng tiền.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-08](#q-08) Giao dịch dở dang?

~~~text
--- Trang 57 ---
7.17.5.4. Currency in Use
- In case pending transaction using currency, it still applies for that currency.
--- Trang 58 ---
- In case user before checkout step and select currency done, that currency is disable and
delete, display error message when checkout: “The selected currency for this package is
currently unavailable, please reload page to update your selection”
~~~

<a id="ac-17-05"></a>

#### AC-17-05 — Default / Required Currency

§7.17.5.4.1 · Trang [59](../../FRD_Package%20with%20multi%20currency.pdf#page=59) · **FE · Backend**

Chặn thao tác với đồng tiền bắt buộc. Câu mô tả về hai công tắc USD cần BA làm rõ.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-08](#q-08) Giao dịch dở dang?

~~~text
--- Trang 59 ---
7.17.5.4.1. Default / Required Currency
- The system must prevent Admin from disabling or deleting a currency if it is configured
as a required/default currency (by Delete AC below)
- USD cannot be deleted and Inactive 2 toggle Display on Trading capital and Display on
Customized package.
~~~

<a id="ac-17-06"></a>

#### AC-17-06 — Delete currency

§7.17.5.5 · Trang [59](../../FRD_Package%20with%20multi%20currency.pdf#page=59) · **FE · Backend**

Xác nhận trước khi xóa. Kiểm tra đồng tiền có còn trong Supported Currency của gói hay không.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-08](#q-08) Giao dịch dở dang?

~~~text
--- Trang 59 ---
7.17.5.5. Delete currency
UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---BO---
New?node-id=26357-88281&t=q33ezT5o3zSk35oo-4
- Delete: button, when user clicks on the button, the confirmation popup will be displayed
as above:
o Title: Delete Currency
o Content:
▪ “Are you sure you want to delete this currency?
All configurations associated with this currency in customized packages
will be permanently deleted. We recommend deactivating the currency
instead of deleting it.”
o Cancel: Button, on click, discard delete currency action and close popup
o Confirm: Button, on click the system will execute:
▪ Check: If at least 1 package has this currency (any status), show error
message: “Cannot delete [EUR]. This currency is currently used in
Supported Currency of: [Package ID A], [Package ID B]. We recommend
deactivating the currency instead of deleting it.”
▪ If pass:
• Delete the country from the configured currency list
▪ Display the toast message: "The currency has been deleted successfully”
~~~

<a id="topic-18"></a>

### 18. Quản lý tỷ giá

**User story 7.18.1** · [trang 59](../../FRD_Package%20with%20multi%20currency.pdf#page=59)

> As an Admin, I want to view and manage the currency rate list, so that I can maintain accurate exchange rates for supported currencies.

<a id="ac-18-01"></a>

#### AC-18-01 — Display Currency Rate list

§7.18.4.1 · Trang [60](../../FRD_Package%20with%20multi%20currency.pdf#page=60), [59](../../FRD_Package%20with%20multi%20currency.pdf#page=59) · **FE · Backend**

Hiển thị danh sách tỷ giá. Quy đổi từ USD bằng cách nhân tỷ giá của đồng tiền đích.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 60 ---
7.18.4.1. Display Currency Rate list
− System displays the Currency Rate page under Multi-Currency > Currency Rate.
− Display the following columns:
o Currency
o Currency Name
o Currency Rate
o Updated Date
o Updated By
o Detail: Each record has a Detail button. Click button to navigate to detail popup –
edit view.
− Sort by Updated date – newest to oldest
− Display 20 items per page
− Currency Rate is used to convert an amount from USD to the selected currency.
o Conversion formula:
▪ Converted Amount = Currency Rate × Amount in USD
~~~

<a id="ac-18-02"></a>

#### AC-18-02 — Search and filter

§7.18.4.2 · Trang [60](../../FRD_Package%20with%20multi%20currency.pdf#page=60), [61](../../FRD_Package%20with%20multi%20currency.pdf#page=61) · **FE · Backend**

Tìm theo mã, tên hoặc tỷ giá và lọc theo ngày cập nhật.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 60 ---
7.18.4.2.  Search and filter
- Search field:
o Currency
o Currency Name
o Currency Rate
--- Trang 61 ---
- Filter by date:
o Updated Date
Apply the standard Search & Filter rules as defined here: Search & Filter
~~~

<a id="ac-18-03"></a>

#### AC-18-03 — Add New Currency Rate

§7.18.4.3 · Trang [61](../../FRD_Package%20with%20multi%20currency.pdf#page=61), [62](../../FRD_Package%20with%20multi%20currency.pdf#page=62) · **FE · Backend**

Ẩn USD khi thêm mới. Kiểm tra cờ SVG tối đa 5 MB và tỷ giá lớn hơn 0, tối đa 100.000 với tối đa bốn số lẻ.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 61 ---
7.18.4.3. Add New Currency Rate
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---BO---New?node-
id=26270-58613&t=q33ezT5o3zSk35oo-4
- When user clicks Add new, system navigates to the Add Currency Rate popup.
- The add new popup displays:
o Currency:
▪ Dropdown list – Required field - Support search for dropdown
▪ Call API to get the currency list. Format: [Currency]. Ex:  USD
• List Currency here
https://docs.google.com/spreadsheets/d/1q22sy77Cw3HWSom8Anj
mjSeq3uYcWrhS/edit?usp=sharing&ouid=1054282190282428037
44&rtpof=true&sd=true
• Hide USD in the selection list.
▪ Placeholder: Select currency
o Name: read-only, auto filled based on the selected currency.
o Flag: Upload file field.
▪ Required field
▪ Size file accepted: svg
▪ User can upload one flag image for the currency.
▪ Maximum file size: 5 MB.
• The system must validate the uploaded file size.
• If the uploaded file exceeds 5 MB, the system must prevent the
upload and display an appropriate error message “File size cannot
exceed 5 MB.”
• File name: Logo_[Currency]_Timestamp
▪ After uploading successfully, the uploaded flag is displayed in the Flag
field.
--- Trang 62 ---
▪ The uploaded flag is saved and associated with the corresponding
currency.
▪ Tooltip: The selected flag will be displayed as the currency logo on the
Client site for both Customized Package and Trading Capital.
▪ Textnote: “Image dimensions: 18 × 18 px.”
o Currency Rate:
▪ Required field, textbox
▪ Placeholder: Enter currency rate
▪ Accept numeric values only.
▪ Allow up to 4 decimal places.
▪ Accepted range: (0, 100,000].
▪ Text note: “Formula: Converted Amount = Currency Rate × Amount in
USD”
o For required fields, If the value is null, display an error message: “Please fill out
this field”
o Add button: Click on this button, the system executes:
▪ If user adds a currency that already exists in the list, display an error:
[Currency] has been already added
▪ If there are no error: Create a record in the currency list
o Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-18-04"></a>

#### AC-18-04 — View/Edit Currency Rate Detail

§7.18.4.4 · Trang [62](../../FRD_Package%20with%20multi%20currency.pdf#page=62), [63](../../FRD_Package%20with%20multi%20currency.pdf#page=63) · **FE · Backend**

Lưu người và thời điểm cập nhật. Riêng USD chỉ cho sửa cờ và giữ tỷ giá bằng 1.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 62 ---
7.18.4.4. View/Edit Currency Rate Detail
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---BO---New?node-
id=26270-58792&t=q33ezT5o3zSk35oo-4
− When user clicks Detail, system opens the detail page of the selected currency.
− The detail page displays the configured:
o Currency
o Name
o Flag
o Currency Rate
− User can update the Currency Rate/Flag
--- Trang 63 ---
− When the rate is updated successfully:
o System saves the new rate.
o Updated Date is updated to the current date/time.
o Updated By is updated to the account that performed the update.
− For record of currency USD, only edit field Flag, hard code Currency Rate = 1
~~~

<a id="topic-19"></a>

### 19. Tiền tệ của gói Instant

**User story 7.19.1** · [trang 63](../../FRD_Package%20with%20multi%20currency.pdf#page=63)

> As an Admin, I want to view and manage the list of supported currencies for Instant Packages, so that I can configure which currencies are available for Instant Package transactions.

<a id="ac-19-01"></a>

#### AC-19-01 — View supported currency

§7.19.4.1 · Trang [63](../../FRD_Package%20with%20multi%20currency.pdf#page=63), [64](../../FRD_Package%20with%20multi%20currency.pdf#page=64) · **FE · Backend**

Hiển thị Supported Currency khi thêm hoặc sửa gói. Đặt mục mới thêm lên trước.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 63 ---
7.19.4.1.   View supported currency
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=8075-246859&t=mmakhlW40VDrpi8x-4
− In Package Detail (both Add Package and Edit Package views), display the Supported
Currency section with the following information:
• No. : from 1 to N
• Currency
• Currency Name
• Group Name
• Status
• Detail: click to open popup Detail – Edit view
− Display 10 items per page
--- Trang 64 ---
− Sort by added date – Newest to oldest
~~~

<a id="ac-19-02"></a>

#### AC-19-02 — Add new currency for package

§7.19.4.2 · Trang [64](../../FRD_Package%20with%20multi%20currency.pdf#page=64), [65](../../FRD_Package%20with%20multi%20currency.pdf#page=65), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55) · **FE · Backend**

Chọn đồng tiền, group tương ứng và trạng thái tại cấp gói. Làm rõ thời điểm tạo bản ghi.

> **PDF** · Active ở cấp Supported Currency có phạm vi riêng. Phần bị gạch tại Currency List trên trang 55 không đủ căn cứ để bỏ trường này.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào? · [Q-11](#q-11) Bản FRD nào? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 64 ---
7.19.4.2. Add new currency for package
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---BO---New?node-
id=26240-13165&t=q33ezT5o3zSk35oo-4
− Admin can click Add Currency to add a new currency to the package.
− Admin can click Add Currency to add a new currency. The popup displays:
o Active check box: Default Check
▪ If the currency is active status, it will be displayed in the currency list of
the package on the client page
o Currency: Dropdown list – Required field - Support search for dropdown
▪ Call API to get the currency list. Format: [Currency]. Ex:  USD
▪ Get List currency configured on list Currency List
▪ Placeholder: Select currency
o Name: read-only, auto filled based on the selected currency.
o Group:
▪ Dropdown field.
▪ Required field.
▪ Placeholder: Select Group.
▪ The dropdown displays the groups associated with the selected currency
(refer to US Group name configuration FRD_Package with multi
currency.
▪ If no currency is selected, the Group field remains empty, and no group
options are available.
--- Trang 65 ---
o For required fields, If the value is null, display an error message: “Please fill out
this field”
o Add button: Click on this button, the system executes:
▪ If user adds a currency that already exists in the list, display an error:
[Currency] has been already added
▪ If the user adds a currency (Excluding USD) without a configured
currency rate, display the error message: “Please add the currency rate
first.”
▪ If there are no error: Create a record in the currency list
o Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-19-03"></a>

#### AC-19-03 — Edit currency for package

§7.19.4.3 · Trang [65](../../FRD_Package%20with%20multi%20currency.pdf#page=65) · **FE**

Giữ phần sửa ở FE theo mô tả. Kiểm tra dữ liệu được ghi khi lưu gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào?

~~~text
--- Trang 65 ---
7.19.4.3. Edit currency for package
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---BO---New?node-
id=26357-99502&t=q33ezT5o3zSk35oo-4
o Admin can click Detail to view and edit the selected currency configuration.
o Admin can update the applicable currency information.
o All validation is the same as adding new.
o Save button: Click on this button, the system executes:
▪ If user adds a currency that already exists in the list, display an error:
[Currency] has been already added
▪ If the user adds a currency (Excluding USD) without a configured
currency rate, display the error message: “Please add the currency rate
first.”
▪ If no errors occur: The system saves the selected currency on the FE only.
It is not saved to the database.
o Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-19-04"></a>

#### AC-19-04 — Save the package

§7.19.4.4 · Trang [65](../../FRD_Package%20with%20multi%20currency.pdf#page=65), [66](../../FRD_Package%20with%20multi%20currency.pdf#page=66) · **FE · Backend**

Yêu cầu ít nhất một đồng tiền ACTIVE trước khi ghi cấu hình cùng gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào?

~~~text
--- Trang 65 ---
7.19.4.4. Save the package
− When Admin clicks Save, the system validates the Supported Currency configuration.
o If no currency ACTIVE is configured, the system displays the error message: “At
least 1 currency setup for a package”.
--- Trang 66 ---
o If the validation passes, the system saves the package together with its Supported
Currency configuration.
~~~

<a id="ac-19-05"></a>

#### AC-19-05 — Default

§7.19.4.5 · Trang [66](../../FRD_Package%20with%20multi%20currency.pdf#page=66) · **FE · Backend**

Gói mới có bảng trống. Gói có sẵn nhận USD, group hiện tại và trạng thái Active theo điều kiện chuyển đổi.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 66 ---
7.19.4.5. Default
− When Admin adds a new package, the Supported Currency list will be empty (keep
display header row of table).
− Existing packages (before release)
o Each existing package is automatically assigned 1 Supported Currency record:
Currency = USD, Group = the current Group Name of the package, Status =
Active.
o Initial Balance and One-time Fee of existing packages are kept as is and are
treated as USD values.
o Existing packages keep displaying on the Client site with USD, and Admin can
edit them without the "At least 1 currency setup for a package" error
~~~

<a id="ac-19-06"></a>

#### AC-19-06 — Related impact

§7.19.5 · Trang [67](../../FRD_Package%20with%20multi%20currency.pdf#page=67) · **FE**

Ẩn trường Group chung trong màn hình thêm và sửa gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 67 ---
7.19.5. Related impact
- Hide field Group in Package detail (both Add Package and Edit Package views)
~~~

<a id="topic-20"></a>

### 20. Tiền tệ của gói 2-Phase

**User story 7.20.1** · [trang 67](../../FRD_Package%20with%20multi%20currency.pdf#page=67)

> As an Admin, I want to view and manage the list of supported currencies for 2-Phase Challenge Packages, so that I can configure which currencies are available for 2-Phase Challenge Package transactions.

<a id="ac-20-01"></a>

#### AC-20-01 — View supported currency

§7.20.4.1 · Trang [67](../../FRD_Package%20with%20multi%20currency.pdf#page=67) · **FE · Backend**

Hiển thị Supported Currency khi thêm hoặc sửa gói. Đặt mục mới thêm lên trước.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 67 ---
7.20.4.1.  View supported currency
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=27333-37774&t=mmakhlW40VDrpi8x-4
− In Package Detail (both Add Package and Edit Package views), display the Supported
Currency section with the following information:
• No. : from 1 to N
• Currency
• Currency Name
• Group Name
• Status
• Detail: click to open popup Detail – Edit view
− Display 10 items per page
− Sort by added date – Newest to oldest
~~~

<a id="ac-20-02"></a>

#### AC-20-02 — Add new currency for package

§7.20.4.2 · Trang [68](../../FRD_Package%20with%20multi%20currency.pdf#page=68), [69](../../FRD_Package%20with%20multi%20currency.pdf#page=69), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55) · **FE · Backend**

Chọn đồng tiền, group tương ứng và trạng thái tại cấp gói. Làm rõ thời điểm tạo bản ghi.

> **PDF** · Active ở cấp Supported Currency có phạm vi riêng. Phần bị gạch tại Currency List trên trang 55 không đủ căn cứ để bỏ trường này.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào? · [Q-11](#q-11) Bản FRD nào? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 68 ---
7.20.4.2. Add new currency for package
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=27333-37997&t=mmakhlW40VDrpi8x-4
− Admin can click Add Currency to add a new currency to the package.
− Admin can click Add Currency to add a new currency. The popup displays:
o Active check box: Default Check
▪ If the currency is active status, it will be displayed in the currency list of
the package on the client page
o Currency: Dropdown list – Required field - Support search for dropdown
▪ Call API to get the currency list. Format: [Currency]. Ex:  USD
▪ Get List currency configured on list Currency List
▪ Placeholder: Select currency
o Name: read-only, auto filled based on the selected currency.
o Group:
▪ Dropdown field.
▪ Required field.
▪ Placeholder: Select Group.
▪ The dropdown displays the groups associated with the selected currency
(refer to US Group name configuration FRD_Package with multi
currency.
▪ If no currency is selected, the Group field remains empty, and no group
options are available.
--- Trang 69 ---
o For required fields, If the value is null, display an error message: “Please fill out
this field”
o Add button: Click on this button, the system executes:
▪ If user adds a currency that already exists in the list, display an error:
[Currency] has been already added
▪ If the user adds a currency (Excluding USD) without a configured
currency rate, display the error message: “Please add the currency rate
first.”
▪ If there are no error: Create a record in the currency list
o Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-20-03"></a>

#### AC-20-03 — Edit currency for package

§7.20.4.3 · Trang [69](../../FRD_Package%20with%20multi%20currency.pdf#page=69) · **FE**

Giữ phần sửa ở FE theo mô tả. Kiểm tra dữ liệu được ghi khi lưu gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào?

~~~text
--- Trang 69 ---
7.20.4.3. Edit currency for package
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=27333-38003&t=mmakhlW40VDrpi8x-4
o Admin can click Detail to view and edit the selected currency configuration.
o Admin can update the applicable currency information.
o All validation is the same as adding new.
o Save button: Click on this button, the system executes:
▪ If user adds a currency that already exists in the list, display an error:
[Currency] has been already added
▪ If no errors occur: The system saves the selected currency on the FE only.
It is not saved to the database.
o Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-20-04"></a>

#### AC-20-04 — Save the package

§7.20.4.4 · Trang [69](../../FRD_Package%20with%20multi%20currency.pdf#page=69) · **FE · Backend**

Yêu cầu ít nhất một đồng tiền ACTIVE trước khi ghi cấu hình cùng gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào?

~~~text
--- Trang 69 ---
7.20.4.4. Save the package
− When Admin clicks Save, the system validates the Supported Currency configuration.
o If no currency ACTIVE is configured, the system displays the error message: “At
least 1 currency setup for a package”.
o If the validation passes, the system saves the package together with its Supported
Currency configuration.
~~~

<a id="ac-20-05"></a>

#### AC-20-05 — Default

§7.20.4.5 · Trang [70](../../FRD_Package%20with%20multi%20currency.pdf#page=70) · **FE · Backend**

Gói mới có bảng trống. Gói có sẵn nhận USD, group hiện tại và trạng thái Active theo điều kiện chuyển đổi.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 70 ---
7.20.4.5. Default
− When Admin adds a new package, the Supported Currency list will be empty (keep
display header row of table).
− Existing packages (before release)
o Each existing package is automatically assigned 1 Supported Currency
record: Currency = USD, Group = the current Group Name of the package,
Status = Active.
o Initial Balance and One-time Fee of existing packages are kept as is and are
treated as USD values.
o Existing packages keep displaying on the Client site with USD, and Admin
can edit them without the "At least 1 currency setup for a package" error
~~~

<a id="ac-20-06"></a>

#### AC-20-06 — Related impact

§7.20.5 · Trang [70](../../FRD_Package%20with%20multi%20currency.pdf#page=70) · **FE**

Ẩn trường Group chung trong màn hình thêm và sửa gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 70 ---
7.20.5. Related impact
- Hide field Group in Package detail (both Add Package and Edit Package views)
~~~

<a id="topic-21"></a>

### 21. Tiền tệ của gói 1-Phase

**User story 7.21.1** · [trang 70](../../FRD_Package%20with%20multi%20currency.pdf#page=70)

> As an Admin, I want to view and manage the list of supported currencies for 1-Phase Challenge Packages, so that I can configure which currencies are available for 1-Phase Challenge Package transactions.

<a id="ac-21-01"></a>

#### AC-21-01 — Tham chiếu cấu hình 1-Phase

§7.21.4 · Trang [70](../../FRD_Package%20with%20multi%20currency.pdf#page=70) · **FE · Backend**

Mục này dẫn tới tài liệu 1-Phase khác. Cần bản được duyệt trước khi bổ sung tiêu chí từ tài liệu đó.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 70 ---
Refer to US 1-Phase Challenge Package – Add new/Edit 1-Phase Challenge Package
FRD_BO_One-Phase Package.docx
~~~

<a id="ac-21-02"></a>

#### AC-21-02 — View supported currency

§7.22.4.1 · Trang [71](../../FRD_Package%20with%20multi%20currency.pdf#page=71) · **FE · Backend**

Hiển thị Supported Currency khi thêm hoặc sửa gói. Đặt mục mới thêm lên trước.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 71 ---
7.22.4.1. View supported currency
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=4540-27489&t=mmakhlW40VDrpi8x-4
• In Package Detail (both Add Package and Edit Package views), display the Supported
Currency section with the following information:
• No. : from 1 to N
• Currency
• Currency Name
• Group Name
• Status
• Detail: click to open popup Detail – Edit view
• Display 10 items per page
• Sort by added date – Newest to oldest
~~~

<a id="ac-21-03"></a>

#### AC-21-03 — Add new currency for package

§7.22.4.2 · Trang [71](../../FRD_Package%20with%20multi%20currency.pdf#page=71), [72](../../FRD_Package%20with%20multi%20currency.pdf#page=72), [55](../../FRD_Package%20with%20multi%20currency.pdf#page=55) · **FE · Backend**

Chọn đồng tiền, group tương ứng và trạng thái tại cấp gói. Làm rõ thời điểm tạo bản ghi.

> **PDF** · Active ở cấp Supported Currency có phạm vi riêng. Phần bị gạch tại Currency List trên trang 55 không đủ căn cứ để bỏ trường này.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào? · [Q-11](#q-11) Bản FRD nào? · [Q-14](#q-14) ACTIVE cấp nào?

~~~text
--- Trang 71 ---
7.22.4.2. Add new currency for package
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=28213-130479&t=mmakhlW40VDrpi8x-4
• Admin can click Add Currency to add a new currency to the package.
• Admin can click Add new to add a new currency. The popup displays:
◦ Active check box: Default Check
▪ If the currency is active status, it will be displayed in the currency list of the
package on the client page
◦ Currency: Dropdown list – Required field - Support search for dropdown
▪ Call API to get the currency list. Format: [Currency]. Ex: USD
▪ Get List currency configured on list Currency List
▪ Placeholder: Select currency
◦ Name: read-only, auto filled based on the selected currency.
◦ Group:
▪ Dropdown field.
▪ Required field.
--- Trang 72 ---
▪ Placeholder: Select Group.
▪ The dropdown displays the groups associated with the selected currency (refer to
US Group name configuration FRD_Package with multi currency.
▪ If no currency is selected, the Group field remains empty, and no group options are
available.
◦ For required fields, If the value is null, display an error message: "Please fill out this
field"
◦ Add button: Click on this button, the system executes:
▪ If user adds a currency that already exists in the list, display an error: [Currency]
has been already added
▪ If the user adds a currency (Excluding USD) without a configured currency rate,
display the error message: "Please add the currency rate first."
▪ If there are no error: Create a record in the currency list
◦ Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-21-04"></a>

#### AC-21-04 — Edit currency for package

§7.22.4.3 · Trang [72](../../FRD_Package%20with%20multi%20currency.pdf#page=72) · **FE**

Giữ phần sửa ở FE theo mô tả. Kiểm tra dữ liệu được ghi khi lưu gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 72 ---
7.22.4.3. Edit currency for package
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=28213-130485&t=mmakhlW40VDrpi8x-4
• Admin can click Detail to view and edit the selected currency configuration.
• Admin can update the applicable currency information.
• All validation is the same as adding new.
• Save button: Click on this button, the system executes:
◦ If user adds a currency that already exists in the list, display an error: [Currency] has
been already added
◦ If no errors occur: The system saves the selected currency on the FE only. It is not saved
to the database.
• Cancel button: Click on this button to cancel the addition
~~~

<a id="ac-21-05"></a>

#### AC-21-05 — Save the package

§7.22.4.4 · Trang [72](../../FRD_Package%20with%20multi%20currency.pdf#page=72), [73](../../FRD_Package%20with%20multi%20currency.pdf#page=73) · **FE · Backend**

Yêu cầu ít nhất một đồng tiền ACTIVE trước khi ghi cấu hình cùng gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-09](#q-09) Lưu khi nào? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 72 ---
7.22.4.4. Save the package
• When Admin clicks Add/Save, the system validates the Supported Currency configuration.
--- Trang 73 ---
◦ If no currency ACTIVE is configured, the system displays the error message: "At least
1 currency setup for a package".
◦ If the validation passes, the system saves the package together with its Supported
Currency configuration.
~~~

<a id="ac-21-06"></a>

#### AC-21-06 — Default

§7.22.4.5 · Trang [73](../../FRD_Package%20with%20multi%20currency.pdf#page=73) · **FE · Backend**

Gói mới có bảng trống. Gói có sẵn nhận USD, group hiện tại và trạng thái Active theo điều kiện chuyển đổi.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 73 ---
7.22.4.5. Default
• When Admin adds a new package, the Supported Currency list will be empty (keep
display header row of table).
• Existing packages (before release)
◦ Each existing package is automatically assigned 1 Supported Currency record:
Currency = USD, Group = the current Group Name of the package, Status = Active.
◦ Initial Balance and One-time Fee of existing packages are kept as is and are
treated as USD values.
◦ Existing packages keep displaying on the Client site with USD, and Admin can edit
them without the "At least 1 currency setup for a package" error
~~~

<a id="ac-21-07"></a>

#### AC-21-07 — Related impact

§7.22.5 · Trang [73](../../FRD_Package%20with%20multi%20currency.pdf#page=73) · **FE**

Ẩn trường Group chung trong màn hình thêm và sửa gói.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 73 ---
7.22.5. Related impact
• Hide field Group Name in Package detail (both Add Package and Edit Package views)
• Initial Balance, One-time Fee: remove "Unit: USD". The value is displayed on the Client
site with the currency selected by the user (refer to US [1-Phase Challenge_Trading capital]
View multi-currency package)
~~~

<a id="topic-22"></a>

### 22. Cấu hình tùy chỉnh Instant

**User story 7.22.1** · [trang 74](../../FRD_Package%20with%20multi%20currency.pdf#page=74)

> As an Admin, I want to set up customized packages for each supported currency, so that I can configure different package conditions based on the selected currency.

<a id="ac-22-01"></a>

#### AC-22-01 — Chọn và lưu cấu hình Instant

§7.22.5 · Trang [74](../../FRD_Package%20with%20multi%20currency.pdf#page=74), [75](../../FRD_Package%20with%20multi%20currency.pdf#page=75) · **FE · Backend**

Mặc định USD. Khởi tạo cấu hình Instant theo USD cho đồng tiền mới. Rà soát xác nhận khi đổi lựa chọn và hậu quả khi xóa.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-12](#q-12) Sao chép hay quy đổi?

~~~text
--- Trang 74 ---
- Display a Currency dropdown.
o Default value: USD.
o The dropdown list is populated based on the configured Currency List (BO >
Package management > Currency List – both Active and Inactive)
o When a new currency is added to the Currency List, the system automatically
adds that currency to the dropdown and clones the configuration data from USD
for the newly added currency.
- When a currency is deleted from the Currency List:
o The currency is removed from the dropdown.
o All configuration data associated with that currency are permanently deleted.
- When Admin selects a specific currency from the dropdown:
o The system displays the configuration data for the selected currency.
o Any changes made are applied only to the selected currency.
--- Trang 75 ---
o The Save Changes button saves the configuration for the currently selected
currency.
- When Admin makes any changes to the currency configuration, the system marks the
configuration as unsaved.
- When Admin attempts to switch to another currency while there are unsaved changes, the
system displays a confirmation popup:
o Title: “You have unsaved changes”
o Message: “Your changes have not been saved. Do you want to save them before
leaving?”
o Save Changes: Save the current currency configuration, then switch to the
selected currency.
o Discard Changes: Discard all unsaved changes, then switch to the selected
currency.
o Cancel: Close the popup and remain in the current currency without losing any
changes.
o If there are no unsaved changes, Admin can switch between currencies without
displaying the confirmation popup.
~~~

<a id="ac-22-02"></a>

#### AC-22-02 — Tab 1 – Initial balance

§7.22.5.1 · Trang [76](../../FRD_Package%20with%20multi%20currency.pdf#page=76) · **FE · Backend**

Áp dụng cấu hình số dư của đồng tiền đang chọn và đối chiếu các điều kiện kiểm tra đã có.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 76 ---
7.22.5.1. Tab 1 – Initial balance
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--
WeMasterTrade--New-?node-id=26251-16360&t=mmakhlW40VDrpi8x-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="ac-22-03"></a>

#### AC-22-03 — Tab 2 – Group

§7.22.5.2 · Trang [76](../../FRD_Package%20with%20multi%20currency.pdf#page=76) · **FE · Backend**

Lọc group theo đồng tiền được chọn. Đối chiếu với cấu hình Group trước khi lưu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 76 ---
7.22.5.2. Tab 2 – Group
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26251-15506&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
- Get list group based on the selected currency (refer to US Group name configuration
FRD_Package with multi currency.
- The validation flow remains the same as the current flow.
~~~

<a id="ac-22-04"></a>

#### AC-22-04 — Tab 3 – Add-Ons

§7.22.5.3 · Trang [76](../../FRD_Package%20with%20multi%20currency.pdf#page=76) · **FE · Backend**

Đây là tiêu đề nhóm Add-Ons. Hành vi nằm trong các mục con.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 76 ---
7.22.5.3. Tab 3 – Add-Ons
~~~

<a id="ac-22-05"></a>

#### AC-22-05 — Expert Advisor

§7.22.5.3.1 · Trang [76](../../FRD_Package%20with%20multi%20currency.pdf#page=76) · **FE · Backend**

Dùng cấu hình Expert Advisor của đồng tiền đang chọn. Đối chiếu điều kiện kiểm tra với user story được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 76 ---
7.22.5.3.1. Expert Advisor
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26251-13127&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="ac-22-06"></a>

#### AC-22-06 — Max daily loss option

§7.22.5.3.2 · Trang [76](../../FRD_Package%20with%20multi%20currency.pdf#page=76) · **FE · Backend**

Dùng cấu hình Max Daily Loss của đồng tiền đang chọn. Đối chiếu điều kiện kiểm tra với user story được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 76 ---
7.22.5.3.2. Max daily loss option
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26251-11945&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="ac-22-07"></a>

#### AC-22-07 — Max total loss option

§7.22.5.3.3 · Trang [76](../../FRD_Package%20with%20multi%20currency.pdf#page=76), [77](../../FRD_Package%20with%20multi%20currency.pdf#page=77) · **FE · Backend**

Dùng cấu hình Max Total Loss của đồng tiền đang chọn. Đối chiếu điều kiện kiểm tra với user story được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 76 ---
7.22.5.3.3. Max total loss option
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26251-11308&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
--- Trang 77 ---
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="ac-22-08"></a>

#### AC-22-08 — Tab 4 – Risk Consistency

§7.22.5.4 · Trang [77](../../FRD_Package%20with%20multi%20currency.pdf#page=77) · **FE · Backend**

Dùng cấu hình Risk Consistency của đồng tiền đang chọn. Đối chiếu điều kiện kiểm tra với user story được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 77 ---
7.22.5.4. Tab 4 – Risk Consistency
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26240-14688&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="ac-22-09"></a>

#### AC-22-09 — Tab 5 – Profit Consistency

§7.22.5.5 · Trang [77](../../FRD_Package%20with%20multi%20currency.pdf#page=77) · **FE · Backend**

Dùng cấu hình Profit Consistency của đồng tiền đang chọn. Đối chiếu điều kiện kiểm tra với user story được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 77 ---
7.22.5.5. Tab 5 – Profit Consistency
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26248-14979&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="ac-22-10"></a>

#### AC-22-10 — Tab 6 – Profit Target

§7.22.5.6 · Trang [77](../../FRD_Package%20with%20multi%20currency.pdf#page=77) · **FE · Backend**

Dùng cấu hình Profit Target của đồng tiền đang chọn. Đối chiếu điều kiện kiểm tra với user story được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 77 ---
7.22.5.6. Tab 6 – Profit Target
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26248-16247&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="ac-22-11"></a>

#### AC-22-11 — Tab 7 – Leverage

§7.22.5.7 · Trang [77](../../FRD_Package%20with%20multi%20currency.pdf#page=77) · **FE · Backend**

Dùng cấu hình Leverage của đồng tiền đang chọn. Đối chiếu điều kiện kiểm tra với user story được dẫn chiếu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 77 ---
7.22.5.7. Tab 7 – Leverage
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/WMT---
BO---New?node-id=26248-15655&t=q33ezT5o3zSk35oo-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US).
~~~

<a id="topic-23"></a>

### 23. Cấu hình tùy chỉnh 2-Phase

**User story 7.23.1** · [trang 78](../../FRD_Package%20with%20multi%20currency.pdf#page=78)

> As an Admin, I want to set up customized 2-Phase Challenge packages for each supported currency, so that I can configure different package conditions based on the selected currency.

<a id="ac-23-01"></a>

#### AC-23-01 — Chọn và lưu cấu hình 2-Phase

§7.23.4 · Trang [78](../../FRD_Package%20with%20multi%20currency.pdf#page=78), [79](../../FRD_Package%20with%20multi%20currency.pdf#page=79) · **FE · Backend**

Mặc định USD. Khởi tạo cấu hình 2-Phase theo USD cho đồng tiền mới. Rà soát xác nhận khi đổi lựa chọn và hậu quả khi xóa.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-12](#q-12) Sao chép hay quy đổi?

~~~text
--- Trang 78 ---
- Display a Currency dropdown.
o Default value: USD.
o The dropdown list is populated based on the configured Currency List (BO >
Package management > Currency List – both Active and Inactive)
o When a new currency is added to the Currency List, the system automatically
adds that currency to the dropdown and clones the configuration data from USD
for the newly added currency.
- When a currency is deleted from the Currency List:
o The currency is removed from the dropdown.
o All configuration data associated with that currency are permanently deleted.
- When Admin selects a specific currency from the dropdown:
o The system displays the configuration data for the selected currency.
o Any changes made are applied only to the selected currency.
o The Save Changes button saves the configuration for the currently selected
currency.
- When Admin makes any changes to the currency configuration, the system marks the
configuration as unsaved.
- When Admin attempts to switch to another currency while there are unsaved changes, the
system displays a confirmation popup:
--- Trang 79 ---
o Title: “You have unsaved changes”
o Message: “Your changes have not been saved. Do you want to save them before
leaving?”
o Save Changes: Save the current currency configuration, then switch to the
selected currency.
o Discard Changes: Discard all unsaved changes, then switch to the selected
currency.
o Cancel: Close the popup and remain in the current currency without losing any
changes.
o If there are no unsaved changes, Admin can switch between currencies without
displaying the confirmation popup.
~~~

<a id="ac-23-02"></a>

#### AC-23-02 — Tab 1 – Initial balance

§7.23.4.1 · Trang [80](../../FRD_Package%20with%20multi%20currency.pdf#page=80) · **FE · Backend**

Áp dụng cấu hình số dư của đồng tiền đang chọn và đối chiếu các điều kiện kiểm tra đã có.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 80 ---
7.23.4.1. Tab 1 – Initial balance
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--
WeMasterTrade--New-?node-id=27333-38450&t=mmakhlW40VDrpi8x-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US Configure Initial Balance for 2-phase of the Challenge  FRD_WMT_Challenge_BO-
1.0.docx).
~~~

<a id="ac-23-03"></a>

#### AC-23-03 — Tab 2 – Group

§7.23.4.2 · Trang [80](../../FRD_Package%20with%20multi%20currency.pdf#page=80) · **FE · Backend**

Lọc group theo đồng tiền được chọn. Đối chiếu với cấu hình Group trước khi lưu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 80 ---
7.23.4.2. Tab 2 – Group
- View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--
WeMasterTrade--New-?node-id=27333-38467&t=mmakhlW40VDrpi8x-4
- Based on the above general AC.
- The validation flow remains the same as the current flow. Refer to the existing User Story
(US Configure Groups for 2-phase of the Challenge FRD_WMT_Challenge_BO-
1.0.docx).
- Get list group based on the selected currency (refer to US Group name configuration
FRD_Package with multi currency.
~~~

<a id="topic-24"></a>

### 24. Cấu hình tùy chỉnh 1-Phase

**User story 7.24.1** · [trang 80](../../FRD_Package%20with%20multi%20currency.pdf#page=80)

> As an Admin, I want to set up customized 1-Phase Challenge packages for each supported currency, so that I can configure different package conditions based on the selected currency.

<a id="ac-24-01"></a>

#### AC-24-01 — Chọn và lưu cấu hình 1-Phase

§7.24.4 · Trang [80](../../FRD_Package%20with%20multi%20currency.pdf#page=80), [81](../../FRD_Package%20with%20multi%20currency.pdf#page=81) · **FE · Backend**

Mặc định USD. Khởi tạo cấu hình 1-Phase theo USD cho đồng tiền mới. Rà soát xác nhận khi đổi lựa chọn và hậu quả khi xóa.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào? · [Q-12](#q-12) Sao chép hay quy đổi?

~~~text
--- Trang 80 ---
• Display a Currency dropdown.
--- Trang 81 ---
◦ Default value: USD.
◦ The dropdown list is populated based on the configured Currency List (BO > Package
management > Currency List – both Active and Inactive)
◦ When a new currency is added to the Currency List, the system automatically adds that
currency to the dropdown and clones the configuration data from USD for the newly
added currency.
• When a currency is deleted from the Currency List:
◦ The currency is removed from the dropdown.
◦ All configuration data associated with that currency are permanently deleted.
• When Admin selects a specific currency from the dropdown:
◦ The system displays the configuration data for the selected currency.
◦ Any changes made are applied only to the selected currency.
◦ The Save Changes button saves the configuration for the currently selected currency.
• When Admin makes any changes to the currency configuration, the system marks the
configuration as unsaved.
• When Admin attempts to switch to another currency while there are unsaved changes, the
system displays a confirmation popup:
◦ Title: "You have unsaved changes"
◦ Message: "Your changes have not been saved. Do you want to save them before
leaving?"
◦ Save Changes: Save the current currency configuration, then switch to the selected
currency.
◦ Discard Changes: Discard all unsaved changes, then switch to the selected currency.
◦ Cancel: Close the popup and remain in the current currency without losing any
changes.
◦ If there are no unsaved changes, Admin can switch between currencies without
displaying the confirmation popup.
~~~

<a id="ac-24-02"></a>

#### AC-24-02 — Tab 1 – Initial balance

§7.25.4.1 · Trang [81](../../FRD_Package%20with%20multi%20currency.pdf#page=81), [82](../../FRD_Package%20with%20multi%20currency.pdf#page=82) · **FE · Backend**

Dùng mã tiền đã chọn cho số dư tối thiểu và tối đa. Kiểm tra giới hạn theo tài liệu 1-Phase.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 81 ---
7.25.4.1. Tab 1 – Initial balance
• View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--
WeMasterTrade--New-?node-id=4623-103387&t=mmakhlW40VDrpi8x-4
--- Trang 82 ---
• Based on the above general AC.
• The validation flow remains the same as the current flow. Refer to the existing User Story
(US Configure Initial Balance for 1-Phase Challenge package FRD_BO_One-Phase
Package.docx).
• Unit of Minimum initial balance and Maximum initial balance: the selected currency
(replace USD).
~~~

<a id="ac-24-03"></a>

#### AC-24-03 — Tab 4 – Group

§7.25.4.2 · Trang [82](../../FRD_Package%20with%20multi%20currency.pdf#page=82) · **FE · Backend**

Lọc group theo đồng tiền được chọn. Đối chiếu với cấu hình Group trước khi lưu.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 82 ---
7.25.4.2. Tab 4 – Group
• View UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--
WeMasterTrade--New-?node-id=8312-58542&t=mmakhlW40VDrpi8x-4
• Based on the above general AC.
• The validation flow remains the same as the current flow. Refer to the existing User Story
(US Configure Group for 1-Phase Challenge package FRD_BO_One-Phase Package.docx).
• Get list group based on the selected currency (refer to US Group name configuration
FRD_Package with multi currency.
~~~

<a id="topic-25"></a>

### 25. Duyệt yêu cầu lợi nhuận

**User story 7.25.1** · [trang 82](../../FRD_Package%20with%20multi%20currency.pdf#page=82)

> As an Admin, I want to set up customized Challenge packages for each supported currency, so that I can configure different package conditions based on the selected currency.

<a id="ac-25-01"></a>

#### AC-25-01 — Phạm vi duyệt lợi nhuận

§7.25.4 · Trang [82](../../FRD_Package%20with%20multi%20currency.pdf#page=82), [83](../../FRD_Package%20with%20multi%20currency.pdf#page=83) · **FE · Backend · Internal Service**

Mở rộng xử lý lợi nhuận của 2-Phase sang tài khoản 1-Phase.

> **PDF** · Tên mục 7.25 và các AC bên dưới nói về Profit Request. Câu chuyện người dùng ở 7.25.1 lại mô tả cấu hình gói. Đề nghị BA xác nhận phạm vi.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 82 ---
Apply for the trading accounts of 1-Phase Challenge the same as 2-Phase Challenge.
~~~

<a id="ac-25-02"></a>

#### AC-25-02 — Profit request > Profit Request list

§7.25.4.1 · Trang [83](../../FRD_Package%20with%20multi%20currency.pdf#page=83) · **FE · Backend · Internal Service**

Ghi mã tiền của tài khoản vào danh sách. Giá trị quy đổi USD là trường chỉ đọc.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 83 ---
7.25.4.1. Profit request > Profit Request list
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=8039-209851&t=mmakhlW40VDrpi8x-4
- In the profit request list in BO: Display Available Profit to Request and Convert to USD field.
− Header title row of profit request list:  Amount (USD) ==> Amount
o Data change from [Amount] to [Amount] [Currency]
− Convert to USD: Read only field (new field)
o Formula: Convert to USD = Available Profit to Withdraw / Currency rate
corresponding to the currency of the trading account
o Unit: USD
~~~

<a id="ac-25-03"></a>

#### AC-25-03 — Profit request > Profit request details

§7.25.4.2 · Trang [83](../../FRD_Package%20with%20multi%20currency.pdf#page=83) · **FE · Backend · Internal Service**

Tính số quy đổi và phần chia theo tỷ lệ. Khi thiếu tỷ lệ, hiển thị dấu gạch ở các trường liên quan.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 83 ---
7.25.4.2. Profit request > Profit request details
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=8039-209845&t=mmakhlW40VDrpi8x-4
• Available Profit to Withdraw: Format: [Available Profit to Withdraw] [Currency]
• Convert to USD: Read-only field.
o Formula: Convert to USD = Available Profit to Withdraw / Currency Rate
corresponding to the trading account's currency.
o Unit: USD
• Net Profit to Receive:
o Formula: Net Profit to Receive = (Available Profit to Withdraw × Profit Share
Rate)
o If Profit Share Rate has not been entered: Display “-”
o Format: [Net Profit to Receive] [Currency]
• Convert to USD for Net Profit to Receive:
o Formula: Convert to USD for Net Profit to Receive = (Convert to USD × Profit
Share Rate)
o Around 2 decimals
o If Profit Share Rate has not been entered: Display “-”
o Unit: USD
~~~

<a id="ac-25-04"></a>

#### AC-25-04 — Profit request > Send Net Profit to receive

§7.25.4.3 · Trang [84](../../FRD_Package%20with%20multi%20currency.pdf#page=84) · **FE · Backend · Internal Service**

Cập nhật email và thông báo xác nhận theo số tiền đề xuất và đồng tiền của tài khoản.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-05](#q-05) Tỷ giá, làm tròn?

~~~text
--- Trang 84 ---
7.25.4.3. Profit request > Send Net Profit to receive
- Update email content:
o Email E000025 Confirm the Net Profit WMT_Email & Notification.xlsx
▪ Add new field: Convert to USD: [Convert to USD amount] USD (only
display this field when currency of trading account # USD)
▪ Update format Net Profit to Receive: [Net Profit to Receive] [Currency]
▪ Add new field: Convert to USD amount for Net Profit to Receive:
[Convert to USD amount for Net Profit to Receive] USD (only display this
field when currency of trading account # USD)
- Update notification:
o Notification ID N00024 Confirm the proposed Net Profit amount WMT_Email &
Notification.xlsx
▪ New content: The Net profit you can request is [Net Profit to Receive]
[Currency]. Please confirm if you would like to the proposed net profit
amount
~~~

<a id="ac-25-05"></a>

#### AC-25-05 — Profit request > Approve profit request

§7.25.4.4 · Trang [84](../../FRD_Package%20with%20multi%20currency.pdf#page=84), [85](../../FRD_Package%20with%20multi%20currency.pdf#page=85) · **FE · Backend · Internal Service**

Hiển thị USD cho giao dịch ví được duyệt. Kiểm tra mẫu email tương ứng với loại tài khoản.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 84 ---
7.25.4.4. Profit request > Approve profit request
- For wallet flow:
o Amount: display the Convert to USD for Net Profit to Receive
▪ Apply change for both BO and FO Wallet Transaction.
o Refer to US Approve profit request FRD_PROFIT REQUEST.docx
- For email update:
o Update:
▪ Update field Available Profit to Request
• Format: [Available Profit to Request] [Currency]
▪ Update field Net Profit to Receive: [Net Profit to Receive] [Currency]
▪ Add new field Convert to USD: [Convert to USD amount for Net Profit to
Receive] USD
o Email applies:
▪ Email 32 – ID: E000019 - Submit Withdrawal request Approved
- trading account belonging to the one-time withdraw package
WMT_Email & Notification.xlsx
--- Trang 85 ---
▪ Email 38 – ID: E000023 - Submit Withdrawal Request Approved
- trading account not belonging to the one-time withdrawal package
WMT_Email & Notification.xlsx
~~~

<a id="ac-25-06"></a>

#### AC-25-06 — Profit request > Approve profit request > Certificate

§7.25.4.5 · Trang [85](../../FRD_Package%20with%20multi%20currency.pdf#page=85) · **Backend · Internal Service**

Đưa Available Profit to Request kèm mã tiền lên chứng chỉ chia lợi nhuận.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-04](#q-04) Payout dùng tiền gì?

~~~text
--- Trang 85 ---
7.25.4.5. Profit request > Approve profit request > Certificate
o In the profit split certificate: Amount to Request = [Available Profit to Request]
[Currency]
▪ Ref US: Automatically generate a certificate of profit split when a
withdrawal request has been completed
~~~

<a id="topic-26"></a>

### 26. Theo dõi 2-Phase

**User story 7.26.1** · [trang 86](../../FRD_Package%20with%20multi%20currency.pdf#page=86)

> As an Admin, I want to view and manage the list of 2-Phase Challenge packages, so that I can easily monitor and maintain 2-Phase Challenge package configurations.

<a id="ac-26-01"></a>

#### AC-26-01 — Cột tiền tệ của danh sách 2-Phase

§7.26.4 · Trang [86](../../FRD_Package%20with%20multi%20currency.pdf#page=86) · **FE · Backend**

Thêm cột tiền tệ và bộ lọc cho danh sách 2-Phase.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 86 ---
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=27333-38086&t=mmakhlW40VDrpi8x-4
- Add new field “Currency” in the 2-Phase challenge list
- Display the currency of all 2-Phase challenge
- Apply filter select for this column
~~~

<a id="ac-26-02"></a>

#### AC-26-02 — View 2-Phase challenge detail

§7.26.4.1 · Trang [86](../../FRD_Package%20with%20multi%20currency.pdf#page=86) · **FE · Backend**

Gắn đơn vị của gói vào Initial Balance. Hiển thị Total Payment theo số tiền checkout đã đổi sang USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 86 ---
7.26.4.1. View 2-Phase challenge detail
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=27333-38099&t=mmakhlW40VDrpi8x-4
- Field Initial balance update format: [Initial balance] [Currency]
- Field Total Payment: display checkout amount converts to USD (refer to US [Challenge]
Checkout with multicurrency package)
~~~

<a id="topic-27"></a>

### 27. Theo dõi 1-Phase

**User story 7.27.1** · [trang 86](../../FRD_Package%20with%20multi%20currency.pdf#page=86)

> As an Admin, I want to view and manage the list of 1-Phase Challenges with their currency, so that I can easily monitor them across multiple currencies.

<a id="ac-27-01"></a>

#### AC-27-01 — Cột tiền tệ của danh sách 1-Phase

§7.27.4 · Trang [87](../../FRD_Package%20with%20multi%20currency.pdf#page=87), [86](../../FRD_Package%20with%20multi%20currency.pdf#page=86) · **FE · Backend**

Thêm cột tiền tệ và bộ lọc cho danh sách 1-Phase.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 87 ---
Refer to US 1-Phase Challenge List – View 1-Phase Challenge List and 1-Phase Challenge
List – Search and Filter FRD_BO_One-Phase Package.docx
• Field "Currency" in the 1-Phase Challenge list: display the currency of all 1-Phase Challenge
• Apply filter select for this column
~~~

<a id="ac-27-02"></a>

#### AC-27-02 — View 1-Phase Challenge detail

§7.28.4.1 · Trang [87](../../FRD_Package%20with%20multi%20currency.pdf#page=87) · **FE · Backend**

Gắn đơn vị của gói vào Initial Balance. Hiển thị Total Payment theo số tiền checkout đã đổi sang USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 87 ---
7.28.4.1. View 1-Phase Challenge detail
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=8172-298704&t=mmakhlW40VDrpi8x-4
Refer to US 1-Phase Challenge List – View Details of 1-Phase Challenge FRD_BO_One-
Phase Package.docx
• Field Initial balance update format: [Initial balance] [Currency]
• Field Total Payment: display checkout amount converts to USD (refer to US [1-Phase
Challenge] Checkout with multicurrency package)
~~~

<a id="topic-28"></a>

### 28. Nhóm giao dịch

**User story 7.28.1** · [trang 88](../../FRD_Package%20with%20multi%20currency.pdf#page=88)

> As an Admin, I want to view and manage the group name configurations, so that I can easily maintain and organize groups within the system.

<a id="ac-28-01"></a>

#### AC-28-01 — Tham chiếu cấu hình group

§7.28.4 · Trang [88](../../FRD_Package%20with%20multi%20currency.pdf#page=88) · **FE · Backend**

Mục này chỉ dẫn tới một FRD khác. Chưa có điều kiện chi tiết từ tài liệu đó.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 88 ---
The currency AC: FRD_BO_Phase 2-1.0.docx
~~~

<a id="ac-28-02"></a>

#### AC-28-02 — View group list

§7.28.4.1 · Trang [88](../../FRD_Package%20with%20multi%20currency.pdf#page=88) · **FE · Backend**

Thêm cột, bộ lọc và thông tin đồng tiền của group đã chọn.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 88 ---
7.28.4.1. View group list
UI here: https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=4127-76328&t=b5iwLdMUPLGnOkKW-4
- Add new field “Currency” in the group list
- Display the currency of all group
- Apply a select filter to this column. The filter options should include only the currencies
configured for the selected group.
~~~

<a id="ac-28-03"></a>

#### AC-28-03 — Add new group

§7.28.4.2 · Trang [88](../../FRD_Package%20with%20multi%20currency.pdf#page=88), [89](../../FRD_Package%20with%20multi%20currency.pdf#page=89) · **FE · Backend**

Chọn đồng tiền khi thêm group. Kiểm tra ràng buộc với gói và cấu hình tùy chỉnh trước khi xóa.

> **PDF** · Trang 89 đặt trường Currency trước Group Name trong cửa sổ thêm group. Cả hai có dấu bắt buộc.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 88 ---
7.28.4.2. Add new group
https://www.figma.com/design/fUZXGX8d0X2CkvF3tOComc/-BO--WeMasterTrade--
New-?node-id=27078-24290&t=mmakhlW40VDrpi8x-4
--- Trang 89 ---
- Add new field “Currency” in the add new group
- Display the list of currency configured in BO > Currency List
- Placeholder: Select currency
Update flow when delete group: based on this US Group Name Configuration – Delete group
name
- If there is a package created with this group name, the system displays an error message:
"This group name is being used for the package. Therefore, you cannot delete it”
Apply for the group names used in the 1-Phase Challenge package (Supported Currency of the
package and Customize 1-Phase Challenge → Groups).
~~~

<a id="topic-29"></a>

### 29. Đối soát giao dịch

**User story 7.29.1** · [trang 89](../../FRD_Package%20with%20multi%20currency.pdf#page=89)

> As an Admin, I want to view the transactions of multi-currency packages with their original currency and the amount converted to USD, so that I can track and reconcile payments correctly.

<a id="ac-29-01"></a>

#### AC-29-01 — Loại gói cần đối soát

§7.29.4 · Trang [90](../../FRD_Package%20with%20multi%20currency.pdf#page=90), [89](../../FRD_Package%20with%20multi%20currency.pdf#page=89) · **FE · Backend · Internal Service**

Áp dụng cho giao dịch của cả Instant, 2-Phase và 1-Phase.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 90 ---
Apply for the transactions of Instant, 2-Phase Challenge and 1-Phase Challenge packages.
~~~

<a id="ac-29-02"></a>

#### AC-29-02 — Danh sách giao dịch

§7.29.4 · Trang [90](../../FRD_Package%20with%20multi%20currency.pdf#page=90), [91](../../FRD_Package%20with%20multi%20currency.pdf#page=91) · **FE · Backend · Internal Service**

Đối chiếu số tiền đã trả, USD quy đổi, tiền theo phương thức và đồng tiền của số dư. Xác định tỷ giá tại checkout.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý? · [Q-07](#q-07) Hiển thị USD ra sao?

~~~text
--- Trang 90 ---
− Transaction List:
o Amount: Format [Checkout amount] [Currency]
▪ Checkout amount: the amount the trader paid for the package, in the
currency selected at checkout (after discount and processing fee).
▪ Currency: the currency selected at checkout (3-character currency code, e.g.
USD, EUR, JPY).
▪ Example: 30 EUR
o Convert to USD: Format: [Checkout amount] USD. Convert the Checkout Amount
to USD based on the stored conversion rate. (this is new column next to Amount
field)
▪ Position: new column, placed right after the Amount column.
▪ Formula: Convert to USD = Checkout amount / Currency Rate
• Currency Rate: the rate of the selected currency stored in the
transaction at the time of checkout (Currency Rate from BO →
Package → Multi-Currency → Currency Rate).
• The value is not recalculated when Admin updates the Currency Rate
after the transaction was created.
• The value is the same as the field Convert checkout amount to USD
in User story [Instant] / [2-Phase Challenge] / [1-Phase Challenge]
Checkout with multicurrency package.
▪ When the amount field is USD, display amount by USD.
• Example: Amount = 30 USD → Convert to USD = 30 USD
▪ Example: Amount = 30 EUR, Currency Rate EUR = 0.8 → Convert to USD
= 37.5 USD
--- Trang 91 ---
o Equivalent amount: [Equivalent amount]
▪ Format: [Equivalent amount]
▪ The amount actually charged by the payment method, in the currency of the
payment method.
▪ Formula: follow the Equivalent amount rules of User story [Instant]
Checkout with multicurrency package:
• Selected currency = payment method currency: Equivalent amount =
Checkout amount (no conversion).
• Payment method currency = USD and selected currency # USD:
Equivalent amount = Checkout amount / Currency Rate.
• Payment method currency # USD and selected currency # USD:
Equivalent amount = (Checkout amount / Currency Rate) * Rate of
BO → Country → Currency.
o Update currency current to Method Currency
▪ Rename the current column "Currency" to "Method Currency".
▪ Display the currency of the payment method used for the transaction (3-
character currency code).
▪ The value and logic of the column are unchanged; only the label changes.
o Add column Balance Currency: display currency of initial balance
▪ Display the currency of the initial balance of the purchased package (= the
currency of the trading account created from this transaction).
▪ Format: 3-character currency code (e.g. USD, EUR).
▪ If the transaction is not linked to a package (no initial balance), display "—".
~~~

<a id="ac-29-03"></a>

#### AC-29-03 — Giao dịch cũ

§7.29.4 · Trang [91](../../FRD_Package%20with%20multi%20currency.pdf#page=91), [92](../../FRD_Package%20with%20multi%20currency.pdf#page=92) · **FE · Backend · Internal Service**

Đọc riêng quy tắc dữ liệu trước phát hành và bảng ví dụ đa tiền tệ. Cần xác nhận trường hợp không gắn gói.

> **PDF** · Bảng trang 92 có 8 cột và 5 trường hợp. Ở dòng 4, 30 EUR ÷ 0,8 = 37,5 USD. Nhân với 26.000 được 975.000 VND. Balance Currency vẫn là EUR.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-07](#q-07) Hiển thị USD ra sao?

~~~text
--- Trang 91 ---
− Transactions created before release
o Amount: keep the current value, currency = USD.
o Convert to USD: display the same value as Amount (USD).
o Equivalent amount and Method Currency: keep the current values.
o Balance Currency: USD.
Example:
--- Trang 92 ---
Case
Amoun
t
Currenc
y Rate
(Package
)
Conver
t to
USD
Method
Currenc
y
Rate
(Country
)
Equivalen
t amount
Balance
Currenc
y
1. USD
package
, USD
method
30 USD 1 30 USD USD — 30 USD USD
2. EUR
package
, USD
method
30 EUR 0.8
37.5
USD
USD — 37.5 USD EUR
3. JPY
package
, JPY
method
4,500
JPY
150 30 USD JPY — 4,500 JPY JPY
4. EUR
package
, VND
method
30 EUR 0.8
37.5
USD
VND 26,000
975,000
VND
EUR
5. USD
package
, VND
method
30 USD 1 30 USD VND 26,000
780,000
VND
USD
~~~

<a id="ac-29-04"></a>

#### AC-29-04 — Chi tiết giao dịch

§7.29.4 · Trang [92](../../FRD_Package%20with%20multi%20currency.pdf#page=92), [93](../../FRD_Package%20with%20multi%20currency.pdf#page=93), [94](../../FRD_Package%20with%20multi%20currency.pdf#page=94), [90](../../FRD_Package%20with%20multi%20currency.pdf#page=90) · **FE · Backend · Internal Service**

Kiểm tra các trường tiền, tỷ giá và số dư của tài khoản được tạo từ giao dịch trong màn hình chi tiết.

> **PDF** · Trang 92 bắt đầu mô tả Transaction Detail ngay sau bảng. Các trường giao dịch phải dùng đúng loại tiền và nguồn tỷ giá của từng trường.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-05](#q-05) Tỷ giá, làm tròn? · [Q-06](#q-06) Phí xử lý? · [Q-07](#q-07) Hiển thị USD ra sao?

~~~text
--- Trang 92 ---
− Transaction Detail: Display these field:
o Amount: Format [Checkout amount] [Currency]
▪ Checkout amount: the amount the trader paid for the package, in the
currency selected at checkout (after discount and processing fee).
--- Trang 93 ---
▪ Currency: the currency selected at checkout (3-character currency code, e.g.
USD, EUR, JPY).
▪ Example: 30 EUR
o Convert to USD: Format: [Checkout amount] USD. Convert the Checkout Amount
to USD based on the stored conversion rate. (this is new column next to Amount
field)
▪ Position: new column, placed right after the Amount column.
▪ Formula: Convert to USD = Checkout amount / Currency Rate
• Currency Rate: the rate of the selected currency stored in the
transaction at the time of checkout (Currency Rate from BO →
Package → Multi-Currency → Currency Rate).
• The value is not recalculated when Admin updates the Currency Rate
after the transaction was created.
• The value is the same as the field Convert checkout amount to USD
in User story [Instant] / [2-Phase Challenge] / [1-Phase Challenge]
Checkout with multicurrency package.
▪ When the amount field is USD, display amount by USD.
• Example: Amount = 30 USD → Convert to USD = 30 USD
▪ Example: Amount = 30 EUR, Currency Rate EUR = 0.8 → Convert to USD
= 37.5 USD
o Equivalent amount: [Equivalent amount]
▪ Format: [Equivalent amount]
▪ The amount actually charged by the payment method, in the currency of the
payment method.
▪ Formula: follow the Equivalent amount rules of User story [Instant]
Checkout with multicurrency package:
• Selected currency = payment method currency: Equivalent amount =
Checkout amount (no conversion).
• Payment method currency = USD and selected currency # USD:
Equivalent amount = Checkout amount / Currency Rate.
--- Trang 94 ---
• Payment method currency # USD and selected currency # USD:
Equivalent amount = (Checkout amount / Currency Rate) * Rate of
BO → Country → Currency.
▪ In case equivalent amount is null, return Equivalent amount = Amount
o Update currency current to Method Currency
▪ Rename the current column "Currency" to "Method Currency".
▪ Display the currency of the payment method used for the transaction (3-
character currency code).
▪ The value and logic of the column are unchanged; only the label changes.
o Balance Currency: display currency of initial balance
▪ Display the currency of the initial balance of the purchased package (= the
currency of the trading account created from this transaction).
~~~

<a id="topic-30"></a>

### 30. Quản lý tài khoản

**User story 7.30.1** · [trang 94](../../FRD_Package%20with%20multi%20currency.pdf#page=94)

> As an Admin, I want to view and manage customer accounts, so that I can monitor and maintain account information effectively.

<a id="ac-30-01"></a>

#### AC-30-01 — Tài khoản thuộc phạm vi quản lý

§7.30.4 · Trang [94](../../FRD_Package%20with%20multi%20currency.pdf#page=94) · **FE · Backend · Internal Service**

Bao gồm Phase 1 và Funded Account của gói 1-Phase.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 94 ---
Apply for the trading accounts of 1-Phase Challenge (Phase 1 and Funded Account).
~~~

<a id="ac-30-02"></a>

#### AC-30-02 — Account management list

§7.30.4.1 · Trang [95](../../FRD_Package%20with%20multi%20currency.pdf#page=95) · **FE · Backend · Internal Service**

Đặt Currency giữa Initial Balance và Account Status. Đánh dấu tài khoản trước phát hành bằng USD.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 95 ---
7.30.4.1. Account management list
https://www.figma.com/design/Jt8JHwiLpZIE08gyMDCoSK/-WMT----UI-draft?node-
id=11174-8651&t=cbpoZliTm15sxUGK-4
- Add new field “Currency” (Between field Initial Balance and Account Status)
- Display the currency of any trading account.
- For the trading account before release, mark it currency “USD”
~~~

<a id="ac-30-03"></a>

#### AC-30-03 — View Account detail

§7.30.4.2 · Trang [95](../../FRD_Package%20with%20multi%20currency.pdf#page=95) · **FE · Backend · Internal Service**

Hiển thị số dư với mã tiền. Đặt mã ba ký tự ở cuối trường Max Daily Loss và Max Total Loss.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 95 ---
7.30.4.2. View Account detail
https://www.figma.com/design/Jt8JHwiLpZIE08gyMDCoSK/-WMT----UI-draft?node-
id=11579-12373&t=cbpoZliTm15sxUGK-4
- Field Initial balance update format: [Initial balance] [Currency]
- Field Max Daily Loss: Update the display format to [Max Daily Loss value] [Currency].
o The currency must be displayed as a 3-character currency code (e.g., USD, EUR).
o The currency code is fixed at the right end of the field.
- Field Max Total Loss: Update the display format to [Max Total Loss value] [Currency].
o The currency must be displayed as a 3-character currency code (e.g., USD, EUR).
o The currency code is fixed at the right end of the field.
~~~

<a id="topic-31"></a>

### 31. Tổng quan rủi ro

**User story 7.31.1** · [trang 95](../../FRD_Package%20with%20multi%20currency.pdf#page=95)

> As an Admin, I want to view an overview of trading accounts and their risk information, so that I can monitor account performance and identify potential risk issues.

<a id="ac-31-01"></a>

#### AC-31-01 — Tài khoản thuộc phạm vi rủi ro

§7.31.4 · Trang [95](../../FRD_Package%20with%20multi%20currency.pdf#page=95) · **FE · Backend · Internal Service**

Bao gồm Phase 1 và Funded Account của gói 1-Phase.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách?

~~~text
--- Trang 95 ---
Apply for the trading accounts of 1-Phase Challenge (Phase 1 and Funded Account).
~~~

<a id="ac-31-02"></a>

#### AC-31-02 — Filter section

§7.31.4.1 · Trang [96](../../FRD_Package%20with%20multi%20currency.pdf#page=96) · **FE · Backend · Internal Service**

Bỏ USD cố định khỏi nhãn. Bộ lọc Currency mặc định chọn tất cả và lấy giá trị từ kết quả.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 96 ---
7.31.4.1. Filter section
Refer to US Filter Section  Account Overview .docx
https://www.figma.com/design/Jt8JHwiLpZIE08gyMDCoSK/-WMT----UI-draft?node-
id=27572-12896&t=cbpoZliTm15sxUGK-4
- Change label of field:
o Initial Balance (USD) --> Initial Balance
o Total PnL (USD) --> Total PnL
o Highest Daily PnL (USD) --> Highest Daily PnL
- Add new filter: Currency
o Default: all currency
o Placeholder: Select
o Get list currency existed from Result Account overview list
o Position: Above the Initial Balance field.
~~~

<a id="ac-31-03"></a>

#### AC-31-03 — Result list

§7.31.4.2 · Trang [96](../../FRD_Package%20with%20multi%20currency.pdf#page=96) · **FE · Backend · Internal Service**

Đặt cột Currency giữa Initial Balance và Total PnL. Các nhãn chỉ tiêu bỏ USD cố định.

**Cần User xác nhận** · [Q-01](#q-01) Ai phụ trách? · [Q-11](#q-11) Bản FRD nào?

~~~text
--- Trang 96 ---
7.31.4.2. Result list
Refer to US View account overview  Account Overview .docx
https://www.figma.com/design/Jt8JHwiLpZIE08gyMDCoSK/-WMT----UI-draft?node-
id=27572-12896&t=cbpoZliTm15sxUGK-4
- Change label of field:
o Initial Balance (USD) --> Initial Balance
o Total PnL (USD) --> Total PnL
o Highest Daily PnL (USD) --> Highest Daily PnL
- Add new column: Currency
o Display currency of trading account
o Position: between field Initial Balance and Total PnL
~~~

<a id="phuong-phap"></a>

## Cách đối chiếu

Bản cập nhật dựa trên hai báo cáo của cùng FRD. Đã chạy lại MarkItDown 0.1.10 trên PDF tại cae65fe để tra cứu và kiểm tra 31 user story. Công cụ prd_evidence.py dùng pypdf và pdfplumber để đối chiếu 97 trang, phát hiện rủi ro bố cục và xác minh trích dẫn. Giữ mã AC, phân công đề xuất và 205 đoạn BA đã đối chiếu từ bản gốc.

Có 135 trong 158 nhóm khớp trực tiếp với MarkItDown khi bỏ khoảng trắng và chuẩn hóa ba ký hiệu đầu dòng. Với 23 nhóm còn lại, ưu tiên thứ tự của PDF. Bản này giữ dấu câu, toán tử và nội dung bị gạch trong khối trích. Phần nhận xét bên cạnh xác định chỗ cần hỏi lại.

Hai trang không có lớp chữ. Trang 47 có sơ đồ và trang 97 để trắng. Đã đối chiếu các ảnh quan trọng, bảng chuyển đổi, phần sửa đổi và dòng tiếp trang. Dữ liệu từ tài liệu liên kết ngoài chưa được xác minh.

Tổng cộng 336 liên kết từ AC tới 16 câu hỏi. Các mục hỏi đáp chỉ đưa một số liên kết ngược khi danh sách dài. Liên kết tại từng AC xác định phạm vi cần xử lý.

Trình kiểm tra đối chiếu trích dẫn với trang nguồn. Chưa có ticket.md hoặc DoD để kiểm tra câu hỏi với danh sách công việc. Khi nhận ticket chính thức, đối chiếu 16 câu hỏi với BA và cập nhật từng AC liên quan.

[Về mục lục AC](#tieu-chi)
