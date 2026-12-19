# MarkItDown giúp trích xuất FRD nhưng chưa thể thay báo cáo phân tích yêu cầu

**Khuyến nghị cho Harness 2.0.0 — Pilot.** Dùng [Microsoft MarkItDown 0.1.10](https://github.com/microsoft/markitdown/releases/tag/v0.1.10) để tìm thông tin trong lớp chữ. Khi lập trình, ưu tiên phần liên quan trong [báo cáo `prd-research`](../../../docs-harness/tickets/active/01-sample-ticket/docs/prd-research/frd-package-with-multi-currency-research.md). Mở [PDF gốc](../../../docs-harness/tickets/active/01-sample-ticket/FRD_Package%20with%20multi%20currency.pdf) để chốt bảng, hình và nội dung bị gạch. **Cả hai bản Markdown đều có thể khiến Agent hiểu sai một yêu cầu đã bị gạch ngang.**

| Công việc | Nên đọc | Bằng chứng trên tài liệu này |
| --- | --- | --- |
| Tra nguyên văn user story hoặc tìm bối cảnh bị lược | MarkItDown | Giữ đủ chuỗi từ của 31/31 user story. Báo cáo cũ diễn giải thay vì chép trọn 31 đoạn. |
| Ước lượng công việc, đọc điều kiện và câu hỏi còn mở | Báo cáo cũ theo mã AC | Có 158 nhóm, 12 câu hỏi và liên kết về 88 trang nguồn. |
| Đối chiếu bảng quy đổi tiền | Bảng tổng hợp trong báo cáo cũ, rồi trang 92 | Đủ 5 trường hợp. Bản chuyển đổi tách nhãn và số tiền thành nhiều dòng. |
| Quyết định quy tắc còn hiệu lực hay kiểm tra dữ liệu trong ảnh | PDF và xác nhận từ BA nếu còn mâu thuẫn | Trang 16, 21, 55, 56 có chữ bị gạch. Ví dụ trang 47 nằm hoàn toàn trong ảnh. |

Đo ngày **17/12/2026, UTC+7** trên Windows. Kết quả áp dụng cho một FRD xuất từ Word, 97 trang. Nguồn đo gồm [hash và môi trường](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/evidence/run.json), [số liệu](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/evidence/metrics.json), [bản đồ trang](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/evidence/page-map.csv) và [bản đồ AC](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/evidence/ac-map.csv). Bản chuyển đổi nguyên gốc được lưu riêng trên máy với tên `frd-package-with-multi-currency.markitdown-0.1.10.md` vì chứa liên kết nội bộ.

## Khi đọc toàn tệp, MarkItDown giảm 64,4% token so với báo cáo cũ

| Cách đo | MarkItDown | Báo cáo cũ | Chênh lệch |
| --- | ---: | ---: | ---: |
| Dung lượng UTF-8, byte | 117.491 | 334.025 | 216.534 byte |
| `o200k_base`, giữ nguyên CRLF | 30.843 | 86.583 | 55.740 token, giảm 64,4% |
| `cl100k_base`, giữ nguyên CRLF | 31.420 | 108.132 | 76.712 token, giảm 70,9% |
| `o200k_base`, chuẩn hóa LF | 30.675 | 85.957 | 55.282 token |
| Chỉ phần bảng trang 92, `o200k_base`, LF | 673 | 269 | Báo cáo cũ dùng ít hơn 60,0% |

Tính bằng [tiktoken 0.14.0](https://pypi.org/project/tiktoken/0.14.0/), hàm `encode_ordinary`. Hai bộ mã hóa là hai phép đo tham chiếu. Thư viện này chưa có ánh xạ cho GPT-6. Số liệu không gồm ảnh, khung tin nhắn, lượt gọi công cụ hay công tạo báo cáo. Không thể suy ra hóa đơn hoặc số token khi tải trực tiếp PDF lên một dịch vụ.

**Vì sao chênh lệch lớn?** Báo cáo cũ thêm tiếng Việt, diễn giải, phân lớp FE/Backend/Internal Service, liên kết và câu hỏi lặp lại theo từng AC. Riêng các trích đoạn BA đã bỏ dấu mốc trang cần 21.429 token `o200k_base`. Khi cùng đọc lớp chữ với LF, `pypdf` cần 30.065 token và MarkItDown cần 30.675, cao hơn khoảng 2,0%. Con số 64,4% chỉ so hai sản phẩm có mục đích khác nhau. Tuyên bố về hiệu quả token trong [README Microsoft](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#why-markdown) không bảo đảm mức tiết kiệm này cho tài liệu khác.

**Khi chỉ làm một ticket, đọc theo phạm vi còn tiết kiệm hơn.** Mỗi nhóm AC trong báo cáo cũ dùng 272–1.033 token, trung vị 460,5 token. Ví dụ `AC-13-02` chỉ cần 898 token cho dòng 2589–2629, gồm cả ví dụ trong hình. Đọc phần đầu và câu hỏi, dòng 1–70 cùng 5410–hết, cần 6.981 token. Thêm đúng nhóm AC cần giải quyết. Những con số này dùng LF và chưa bao gồm chi phí truy xuất.

## MarkItDown giữ nhiều chữ hơn, còn báo cáo cũ giữ các nhóm AC liền mạch hơn

Dùng hai cách đọc độc lập với MarkItDown là `pypdf` và PDFium. Sau chuẩn hóa, hai cách cho cùng chuỗi từ ở từng trang. Bộ so sánh dùng NFKC, không phân biệt hoa thường, tách chữ và số, bỏ dấu câu. Mỗi chuỗi lặp chỉ được tính tối đa bằng số lần xuất hiện trong nguồn. [Cách đo và giới hạn](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/measurement.md) · [mã đo](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/compare_frd.py)

| Đối chiếu với lớp chữ của PDF | MarkItDown | Báo cáo cũ |
| --- | ---: | ---: |
| Lượt từ hoặc số khớp trên 16.518 lượt | 16.518 (100%) | 14.573 (88,2%) |
| Chuỗi 5 từ liên tiếp khớp trên 16.138 lượt | 15.809 (98,0%) | 12.511 (77,5%) |
| Chuỗi 10 từ liên tiếp khớp trên 15.663 lượt | 15.169 (96,8%) | 11.398 (72,8%) |
| User story còn nguyên chuỗi từ trong mục `7.n.1` | 31/31 | 0/31 |
| Nhóm AC còn đủ chuỗi từ trên đúng trang | 140/158 | 158/158 |
| Nhóm AC còn khớp cả dấu câu và toán tử¹ | 135/158 | 158/158 |

¹ Phép so sánh chặt giữ chữ hoa, chữ thường, dấu câu và toán tử. Chỉ bỏ khoảng trắng và quy đổi ba ký hiệu bullet đặc biệt. Với báo cáo cũ, đối chiếu các đoạn trích với trang nguồn bằng `pypdf`. Với MarkItDown, tìm chính những đoạn đã xác minh ấy trong phần tương ứng của bản chuyển đổi.

- **Lớp chữ.** MarkItDown giữ đủ số lần xuất hiện của từng từ sau chuẩn hóa trên cả 95 trang có chữ. Chuỗi từ đúng thứ tự ở 85 trang. Mười trang khác thứ tự là 2, 16–18, 21–23, 25–26 và 92, đều có bảng. Chỉ số từ không đo được hình, kiểu chữ, toán tử hoặc quan hệ giữa các ô.
- **Ngữ nghĩa.** Điểm khớp nguyên văn thấp của báo cáo cũ chịu ảnh hưởng bởi bản dịch, phần tóm tắt và các đường dẫn bị lược. Kết quả 0/31 chỉ nói về việc giữ đủ câu tiếng Anh. Báo cáo vẫn giải thích mục tiêu của các chủ đề.
- **Truy xuất AC.** 158 là số nhóm do báo cáo cũ định nghĩa, không phải danh sách chuẩn do BA xác nhận. Đã kiểm đúng trang cho 205 đoạn trích, trong đó có 44 nhóm qua nhiều trang. MarkItDown giữ nguyên chuỗi từ ở 187/205 đoạn. 18 nhóm không khớp vẫn có đủ từ trên trang tương ứng. Không thể kết luận 18 yêu cầu đã biến mất.
- **Kiểm tra Harness.** `harness_check.py --prd` trả 0 cho cặp Markdown/HTML cũ, có 319 liên kết AC–câu hỏi và 12 câu hỏi chờ xác nhận. Ticket mẫu chưa có DoD. [Bộ kiểm tra](../../../docs-harness/tickets/README.md#prd-report-consistency) kiểm sự nhất quán giữa các báo cáo. Nó không tự đọc lại PDF.

## Bốn tình huống có thể đổi cách Agent triển khai

| Bằng chứng khi xem PDF | MarkItDown | Báo cáo cũ | Việc cần làm |
| --- | --- | --- | --- |
| Trang 16 và 21 gạch phần giới hạn hai dòng và thao tác `+More/Less` | Dòng 255–274 và 406–421 giữ chữ, mất gạch | `AC-04-01` và `AC-06-01` cũng giữ chữ, mất gạch | Xác nhận cách hiển thị với BA trước khi lập trình nút mở rộng. |
| Trang 55–56 gạch dòng `Status` và `Active check box`. Trang 57 tách phần cập nhật khỏi phần cũ | Dòng 1300, 1313 và 1315–1316 không thể hiện gạch | `AC-17-01`, `AC-17-02` cũng không thể hiện gạch | Đọc cả trang 57. Tách hai công tắc hiển thị khỏi trạng thái cũ. Không áp dụng kết luận này cho mọi màn hình. |
| Công thức bằng chữ ở trang 46, ví dụ Profit Share trong ảnh trang 47 | Có công thức. Dòng 1112–1116 chỉ là hai khung bảng rỗng, giống hệt trang trắng 97 | Dòng 51 và 2603 giữ phép tính cùng kết quả | Lấy ví dụ từ hình. Đây là phần Profit Share, chưa phải tổng Refund Amount. |
| Trang 92 có bảng 8 cột, 5 trường hợp | Dòng 2241–2282 tách nhãn, số và đơn vị thành nhiều dòng | Dòng 43–49 giữ đủ các hàng sau khi đổi dấu phân cách số | Dùng bảng cũ và đối chiếu từng ô trước khi sinh dữ liệu mẫu. |

**Đối chứng số học.** Trang 47 cho `(80% × 1.000 EUR + 90% × 500 EUR) ÷ 0,92 ≈ 1.358,70 USD`. Trang 92 cho `30 EUR ÷ 0,8 = 37,5 USD` và `37,5 × 26.000 = 975.000 VND`, với balance vẫn là EUR. Không suy ra quy tắc làm tròn tổng quát từ hai ví dụ này.

**Ảnh cần xem lại.** Có 12 ảnh trên các trang 5, 9, 12, 15, 19, 20, 24, 47, 50, 51 và 89. Ảnh trang 20 hiển thị 12.500 thành 13.000. Trang 51 có tooltip 88.256,65 EUR. Cả hai Markdown đều thiếu hai ví dụ này. Đối chiếu riêng từng luồng. Chẳng hạn, [câu hỏi Q-03](../../../docs-harness/tickets/active/01-sample-ticket/docs/prd-research/frd-package-with-multi-currency-research.md#q-03) đã nêu điểm chưa rõ giữa trường chỉ đọc và thao tác nhập số.

## Cách MarkItDown xử lý cả tài liệu giải thích các lỗi ở bảng và hình

Microsoft phát triển công cụ Python để chuyển nhiều định dạng thành Markdown cho LLM và tìm kiếm văn bản. [Bản phát hành 0.1.10](https://github.com/microsoft/markitdown/releases/tag/v0.1.10) ngày 03/12/2026 bổ sung giới hạn cho quá trình xử lý PDF. [Gói PDF](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml) hỗ trợ Python 3.10–3.14, dùng `pdfplumber` và `pdfminer.six`. Lần thử dùng gói `markitdown[pdf]` trong môi trường tạm.

1. [Bộ chuyển đổi](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L553-L616) phân loại từng trang dựa trên vị trí từ. Chỉ cần một trang được xem là biểu mẫu, chương trình dùng kết quả ghép từ các trang của lượt này. Khi không có biểu mẫu, chương trình dùng `pdfminer` cho toàn tài liệu.
2. Tài liệu này có 13 trang đi qua nhánh biểu mẫu, gồm cả trang 47 và 97. Các cụm chữ xếp cùng cao độ có thể bị ghép theo chiều ngang thay vì theo từng ô. Phần [dựng bảng](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L318-L419) cũng có thể coi dòng dữ liệu đầu là tiêu đề. Bản gốc do CLI sinh không có mốc trang. Bảng tra của nghiên cứu chỉ được chấp nhận sau khi ghép lại khớp toàn văn đầu ra.
3. [Plugin OCR](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/README.md) cần dịch vụ thị giác được cấu hình. [Các tùy chọn Azure](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#azure-document-intelligence) là những đường xử lý riêng. Thử nghiệm không bật plugin, Azure, MCP hoặc API mô hình. Không tải PDF lên dịch vụ chuyển đổi. Không mở các tài liệu phụ thuộc mà FRD liên kết.

**Khả năng tái lập.** Trên cùng máy Windows, ba lần chạy CLI trong các tiến trình mới lần lượt mất 5,122 giây, 4,621 giây và 4,673 giây. Cả ba tạo đúng cùng SHA-256. Mỗi lần gồm khởi động Python và ghi tệp. Không xóa cache hệ điều hành. Không có số đo tương ứng khi tạo báo cáo cũ để kết luận tốc độ tương đối.

## Bản phát hành có nguồn kiểm tra được, vẫn cần giới hạn quyền đọc và ghi

[GitHub](https://api.github.com/repos/microsoft/markitdown) ghi ngày tạo 13/11/2024, khoảng 25 tháng trước khảo sát. Tại 15:29 UTC ngày 16/12/2026, repo có 202.271 sao. Microsoft giữ bản quyền theo [MIT](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/LICENSE). Adam Fourney là tác giả ghi trong metadata, tài khoản `afourney` phát hành bản được thử. [PyPI](https://pypi.org/project/markitdown/0.1.10/) phân loại Beta. Xem thêm [quản trị, phiên bản, CI và rủi ro](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/governance-and-risk.md).

- Kiểm SHA-256 của 27 wheel tải về. Cả 45 tệp trong thư mục `markitdown/` của wheel khớp mã nguồn tag `v0.1.10` tại commit `06dd724`. Việc này không kiểm toán toàn bộ phụ thuộc. Kiểm tra lại [thông báo bảo mật](https://github.com/microsoft/markitdown/security/advisories) và phiên bản phụ thuộc trước mỗi đợt sử dụng.
- [Giới hạn mặc định](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py#L22-L32) gồm đầu vào 128 MiB, 100.000 ký tự cấp phát mỗi trang, 2 triệu trên các lượt và 10 triệu ký tự đầu ra. Các giới hạn này không bao hết CPU hay bộ nhớ của thư viện bên dưới. Chỉ dùng tệp đã chọn, quyền tối thiểu và thời gian chạy hữu hạn.
- [CLI](https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L317-L333) có thể ghi đè nếu tệp đích đã có. Dùng tên mới trong vùng riêng và giữ nguyên nguồn. Bản Markdown giữ nhiều liên kết nội bộ. Không đưa bản thô vào Git hoặc tự gửi sang mô hình bên ngoài.

## Harness có thể giảm đầu vào bằng cách chỉ đọc đúng phần cần thiết

Ngày 16/12/2026 UTC, `git ls-files` tại `dee69db` ghi nhận 1.408 tệp, gồm 935 Markdown, 89 Python và 1 PDF. Hai cây skill có 39 skill mỗi cây. [`prd-research`](../../../.agents/skills/prd-research/SKILL.md) đã yêu cầu kiểm đủ trang, thu thập AC, xác định phần chưa rõ và lập cặp báo cáo. MarkItDown hữu ích ở bước tìm kiếm trước khi phân tích.

| Nhu cầu | Công cụ và giới hạn |
| --- | --- |
| Nhiều loại tài liệu, cần cùng một đầu ra | Dùng MarkItDown CLI theo nhu cầu. Không cài vào bước khởi động. |
| PDF có chữ và cần mốc trang | [pypdf](https://github.com/py-pdf/pypdf/blob/6.21.4/docs/user/extract-text.md) đọc từng trang. Đối chiếu thứ tự bằng PDFium khi cần. |
| Bảng, tọa độ, gạch ngang | Dùng [pdfplumber](https://github.com/jsvine/pdfplumber/blob/v0.11.11/README.md) để khoanh vùng và [Poppler](https://manpages.debian.org/bookworm/poppler-utils/pdftoppm.1.en.html) để xem bản dựng. pdfplumber là thư viện dùng chung với MarkItDown. |
| PDF scan thường xuyên | Có thể thử [Docling](https://github.com/docling-project/docling/blob/v2.80.0/docs/usage/advanced_options.md) với mô hình cục bộ sau khi được phép. Chưa đo Docling hay OCR trong thử nghiệm này. |

Với Claude Code, Codex, OpenCode và Antigravity, CLI cục bộ cần khả năng chạy lệnh và môi trường Python phù hợp. Chỉ kiểm thực tế trên Windows trong phiên Codex. Không sửa `AGENTS.md`, skill, hook, cấu hình MCP hay [Session Retrieval](../../../docs-harness/INDEX.md#session-retrieval). Không thêm nội dung bắt buộc vào đầu phiên. [So sánh các lựa chọn và host](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/harness-fit.md) · [Chi tiết đường xử lý PDF](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/pdf-pipeline.md)

### Cách dùng hai bảng tra

1. Nếu có mã AC, mở [ac-map.csv](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/evidence/ac-map.csv). Tìm mã, lấy `first_line`–`last_line` của báo cáo cũ. `quoted_pages` là trang chứa trích dẫn. `cited_pages` có thể gồm trang ảnh được nhắc ngoài khối trích dẫn.
2. Nếu có số trang, mở [page-map.csv](../research_notes/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis/evidence/page-map.csv). Lấy khoảng dòng tương ứng ở bản MarkItDown. Nếu `images` hoặc `possible_strike_segments` lớn hơn 0, hoặc `same_word_order` là `False`, xem thêm PDF. Hai ô so sánh trống nghĩa là PDF không có từ tham chiếu trên trang đó.
3. Khi giao việc, giữ các câu hỏi chưa có quyết định ở trạng thái chờ. Chạy `harness_check.py --prd` cho cặp báo cáo và kiểm lại các trang có cảnh báo. Không dùng kết quả chuyển đổi làm xác nhận của BA.

## Kết luận và bước tiếp theo

**Giữ báo cáo cũ làm tài liệu làm việc. Dùng MarkItDown làm bản tra cứu chữ và PDF làm nguồn đối chiếu.** Với PDF có chữ là chủ yếu, phép đo này chưa cho thấy lý do chuyển từ trình đọc theo trang sang MarkItDown chỉ để giảm token.

Nếu muốn đánh giá trước khi tích hợp, đề xuất dành tối đa 30 phút cho mỗi mẫu bổ sung gồm một FRD nhiều bảng, một PDF scan và một tài liệu có sửa đổi. Giữ xử lý cục bộ. Chỉ cân nhắc tích hợp nếu truy được trang nguồn, phần mất hình hoặc định dạng được cảnh báo, và tổng token cho cùng nhiệm vụ giảm mà không bỏ sót điều kiện quan trọng. Đây là đề xuất thử tiếp. Chưa thay đổi quy trình của Harness.
