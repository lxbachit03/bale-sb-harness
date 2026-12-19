# Rule anti-overengineering.mdc đúng hướng nhưng quá mỏng, chỉ nên mượn ý

**`anti-overengineering.mdc` (trong `PatrickJS/awesome-cursorrules`) là một rule dự án của Cursor dài 13 dòng.** Rule yêu cầu agent chỉ sửa đúng phần được yêu cầu, chọn cách đơn giản nhất và hỏi khi không chắc. File có thật, tại [`rules/anti-overengineering.mdc`](https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-overengineering.mdc) (commit `b044f95`, 2026-05-30). Người đưa vào danh sách là maintainer `PatrickJS`, ngày 2026-05-11, commit [`5cadd52`](https://github.com/PatrickJS/awesome-cursorrules/commit/5cadd52ebda0b578846424c7d11877f06958d4cb). Nội dung được "cứu" từ PR [#218](https://github.com/PatrickJS/awesome-cursorrules/pull/218) của `uucz` (dự án Moyu). PR này bị đóng mà không merge. Danh sách có 41.207 sao và giấy phép CC0-1.0 (GitHub API, 2026-12-05). Riêng rule chỉ có 2 commit và không có phép đo nào. **Khi cứu, maintainer đã bỏ mệnh đề "không thêm comment/docs/test khi không được yêu cầu".** Harness này có 650 file tracked, 23 skill, và không có file Cursor nào. Harness đã có cổng quyền cho test (#058) và dependency (#009). Khuyến nghị: **Borrow: không cài file `.mdc`; đưa 3 mệnh đề còn thiếu (không thêm abstraction ngoài yêu cầu, không viết lại cả file, không xử lý lỗi cho tình huống không thể xảy ra), cùng một bước tự kiểm diff trước khi giao, vào #075 qua `improve-harness`.**

## Rule chỉ là ba câu văn bản, và bản đang có yếu hơn bản gốc

- Rule có 13 dòng, 80 từ, 596 byte. Phần thân gồm ba câu "luật sắt", một câu liệt kê 5 điều cấm và một câu checklist trước khi giao ([rule](https://github.com/PatrickJS/awesome-cursorrules/blob/b044f956f021b6e8877f16781bcfc466a6a120e9/rules/anti-overengineering.mdc)).
- 5 điều cấm là: sửa code không được yêu cầu; thêm abstraction "without a concrete need"; import dependency không cần; viết lại cả file cho thay đổi nhỏ; xử lý lỗi cho tình huống không thể xảy ra (dòng 10).
- Frontmatter là `globs: ["**/*"]`, `alwaysApply: false`. Với Cursor, cấu hình này gần như luôn bật. Điều này là suy luận. Tài liệu Cursor không đọc được ngày 2026-12-05: `cursor.com/docs/context/rules` trả về `308` sang `docs.grok.com`.
- Lịch sử: PR #218 (2026-04-01) → commit cứu `5cadd52` (2026-05-11) → commit dời thư mục `4467ad4` (2026-05-13, PR #286). Không có commit nào sau đó ([commits API](https://api.github.com/repos/PatrickJS/awesome-cursorrules/commits?path=rules/anti-overengineering.mdc)).
- So với PR #218, bản cứu có ba thay đổi:
  - Bỏ con số tự quảng cáo "47% across 8 models".
  - Đổi "abstractions without being asked" thành **"without a concrete need"**, tức là lỏng hơn.
  - **Bỏ "comments/docs/tests without being asked".**
- PR trước của cùng tác giả, [#209](https://github.com/PatrickJS/awesome-cursorrules/pull/209) (63 dòng), có các ví dụ cụ thể hơn. Ví dụ: "Called once — inline is better", "No tests unless asked", "Is my diff reviewable in 30 seconds?". PR [#211](https://github.com/PatrickJS/awesome-cursorrules/pull/211) (55 dòng) mô tả cùng các phần đó trong phần mô tả PR. File của #211 chưa được đọc.

## Không cài gì, không ghi gì, chỉ có ý nghĩa với Cursor

- Rule không có script, hook, package hay lệnh gọi mạng. Rủi ro dữ liệu và chuỗi cung ứng gần như bằng không.
- Với Cursor, rule là một file trong `.cursor/rules/` của repo dùng nó.
- Trên Claude Code, Codex, OpenCode và Antigravity, frontmatter không có nghĩa. Chỉ ba câu thân còn giá trị. Ba câu này phải được đặt vào `AGENTS.md`, một constraint hoặc một skill thì mới được nạp.
- Chi phí ngữ cảnh khoảng 150 token (596 byte chia 4, ước tính).

## Danh sách rất nổi tiếng, nhưng rule mới và chưa được kiểm chứng

- Danh sách: 41.207 sao, 3.571 fork, 147 issue/PR mở. Tạo ngày 2024-09-16, push gần nhất 2026-05-30, giấy phép CC0-1.0 ([repo API](https://api.github.com/repos/PatrickJS/awesome-cursorrules), 2026-12-05).
- Rule: 2 commit, cả hai của `PatrickJS`. Không có test hay phép đo, và không có dòng ghi nguồn trong file.
- Nguồn gốc [Moyu](https://github.com/uucz/moyu) có 322 sao, 13 fork, 43 commit, giấy phép MIT và chưa có release. Số liệu đọc qua trang web ngày 2026-12-05, vì GitHub API trả 403 do hết lượt gọi không xác thực.
- Một quản trị viên duy nhất quyết định nội dung. Ông viết lại đóng góp và đóng PR gốc.
- Văn bản phái sinh từ MIT nhưng được dán nhãn CC0. Với verdict Borrow, điều này không quan trọng, vì Harness sẽ viết lại ý bằng lời của mình.

## Tuyên bố hiệu quả chỉ do tác giả tự báo cáo, và chính tác giả thấy kết quả gộp không có ý nghĩa thống kê

- PR #209 ghi "66% code reduction". PR #218 ghi "47% across 8 models". **Cả hai con số đều không còn trên README hiện tại của Moyu** (đọc ngày 2026-12-05).
- README Moyu mô tả 1.460 lượt chạy (10 model × 5 điều kiện × 12 kịch bản × 3 lần). Haiku 4.5 giảm diff 49,4%. Nhưng **khi gộp mọi model, mức giảm số dòng code không có ý nghĩa thống kê (p = 0,25)**. Đây là số tự báo cáo. Thư mục `benchmark/` chưa được mở.
- Không có kiểm chứng độc lập nào cho thấy ba câu này thay đổi hành vi của agent.
- Lựa chọn thay thế gần nhất là chính Moyu bản đầy đủ: skill, hook, linter cho PR, hỗ trợ 12 host, cài bằng `npx skills add uucz/moyu`. Gói này sẽ chạm vào bề mặt ghi và cổng quyền của Harness.
- Các rule khác trong danh sách chỉ có một dòng "YAGNI" hoặc "Do not over-engineer". Ví dụ: `python-llm-ml-workflow…mdc:104`.
- Các skill chống over-engineering khác đang được các phiên `/rnd` song song nghiên cứu (superpowers, karpathy-skills, code-simplifier, ponytail, agent-skills).

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

Repo: [`lxbachit03/YGZ-Microservices-Multitenancy`](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c), commit `b144931`, 2.005 file, clone `--depth 1` vào thư mục scratch. Chỉ đọc. Không chạy agent, không chạy code, không cài gì. Chi tiết nằm trong note `ygz-static-test.md`.

**Bối cảnh: YGZ đã dùng Cursor với 28 file `.mdc`, nhưng không file nào giới hạn phạm vi thay đổi.** Một file còn đẩy ngược hướng: `Services/.cursor/rules/project-rules-services.mdc:195-196` ghi "Write unit tests for domain logic and application handlers". YGZ không có project test nào. Rule đích đã bỏ mệnh đề về test, nên không cân lại được dòng này.

| Yêu cầu thay đổi | Cám dỗ over-engineering (YGZ `file:line`) | Rule chặn được? |
| :--- | :--- | :--- |
| A. `UseCoupon` phải từ chối coupon hết hạn hoặc không active | Viết lại `Coupon.UseCoupon()` đang throw (`Coupon.cs:92-98`) theo luật "Never throw" (`project-rules-discount.mdc:38`); sửa lỗi kề bên: không trừ `AvailableQuantity` (`Coupon.cs:25,92-98`); tạo lớp validator; thêm test; bọc try-catch | **Chặn một phần.** Chặn refactor, sửa lỗi kề bên và try-catch (dòng 10). Bỏ sót test. Abstraction lọt qua kẽ "concrete need". |
| B. Thêm bộ lọc trạng thái cho `GetCoupons` | Thêm phân trang vì repo có sẵn `GetAllAsync(_page,_limit)` (`IGenericRepository.cs:15-20`); tạo lớp filter chung; thêm file validator "optionally" (`project-rules-discount.mdc:30`); thêm test | **Chặn một phần.** Chặn phân trang (ngầm qua dòng 8) và abstraction. Chỉ bắt file validator lúc giao. Bỏ sót test. Không hướng dẫn gì cho 4–5 file mà thay đổi đúng vẫn phải chạm. |
| C. App admin: thêm endpoint và hook `getCoupons` | Gom `baseQueryHandler` bị chép ở cả 14 file service (`promotion.service.ts:5-15`); "sửa" URL `'/catalog-services'` (`promotion.service.ts:6`); tạo hook factory | **Chặn.** "Do not modify unrequested code … rewrite entire files" đúng vào cám dỗ chính. |

Thay đổi tối thiểu cho A là hai câu `if` trong `UseCouponHandler.cs` giữa dòng 40 và 42. Hai câu này dùng `Errors.Coupon.Expired` và `Errors.Coupon.Inactive` có sẵn (`Errors.Coupon.cs:12-13`). Ở cả A và C, rule bắt agent bỏ qua lỗi thật bên cạnh, nhưng **không bảo agent báo cáo lỗi đó**. Kết luận chỉ dựa trên việc đọc văn bản, không có phép đo hành vi.

## Harness này đã mạnh hơn ở test và dependency, nhưng thiếu ba mệnh đề cụ thể

Số đo ngày 2026-12-05, commit `0a80bbb`, bằng `git ls-files`:

- 650 file tracked: 528 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`.
- 46 `SKILL.md`, tức 23 skill nằm ở cả `.agents/skills/` và `.claude/skills/`.
- **0 file `.mdc`, không có `.cursor/`.** File nhập duy nhất cho agent là `AGENTS.md`.

So sánh hành vi (bảng đầy đủ nằm trong note `over-engineering-coverage-and-porting.md`):

| Hành vi | Rule đích | Harness |
| :--- | :--- | :--- |
| Không thêm tính năng ngoài yêu cầu (YAGNI) | Ngầm: "Only change what was asked" | #075 bước 1 và 3: không chọn mặc định làm rộng chính sách sản phẩm |
| Diff tối thiểu | Có | #075 bước 3 "smallest coherent change", bước 6 xem diff cuối |
| Abstraction ngoài yêu cầu | Có, nhưng lỏng | **Không có mệnh đề riêng** |
| File mới ngoài yêu cầu | Chỉ kiểm lúc giao | **Không có cho code** |
| Test ngoài yêu cầu | **Không có** | **#058: cần quyền của User** |
| Refactor ngoài yêu cầu | Có ("unrequested code") | #009 "Preserve existing changes", không nói rõ refactor |
| Dependency | Có | #009: cài dependency cần quyền riêng |
| Xử lý lỗi cho tình huống không thể xảy ra | Có | **Không có** |
| Báo cáo lỗi kề bên thay vì sửa | Không có | #074: rủi ro kèm đề xuất |

Kết quả các mục kiểm tra độ phù hợp (fit check):

- **Overlap**: #075, #058, #009 và #074 đã làm phần lớn việc này, và dưới dạng cổng quyền thay vì lời khuyên. Rule chỉ thêm ba mệnh đề và một checklist.
- **Bề mặt ghi**: rule không ghi gì vào Harness.
- **Session retrieval**: rule không chặn và không đổi hướng việc đọc nào.
- **Host**: frontmatter chỉ có nghĩa với Cursor. Bốn host của Harness chỉ dùng được phần thân sau khi port. Việc port đơn giản.
- **Ngữ cảnh**: khoảng 150 token nếu dán nguyên. Nếu mượn 2–3 mệnh đề vào #075 thì khoảng 60–80 token, chỉ nạp ở tác vụ thay đổi, không nạp lúc bắt đầu phiên.
- **Dữ liệu và chuỗi cung ứng**: không có.
- **Giấy phép**: CC0-1.0 (danh sách), MIT (nguồn gốc Moyu). Không có vấn đề nếu viết lại ý.

## Kết luận

**Borrow.** Lý do chính có ba phần:

- Rule chỉ là ba câu lời khuyên dành cho Cursor. Harness không có host Cursor.
- Harness đã có cổng quyền mạnh hơn cho test và dependency.
- Bản cứu còn bỏ mất mệnh đề về test, đúng chỗ YGZ cần nhất.

Thử nghiệm tĩnh cho kết quả: chặn 1 trên 3 yêu cầu, chặn một phần 2 trên 3. Phần bỏ sót luôn là test, cộng với kẽ hở "concrete need".

Bước tiếp theo đề xuất: một yêu cầu `improve-harness` riêng. Yêu cầu đó thêm vào #075 "Execute a change" bước 3 các ý sau, viết bằng lời của Harness:

- không thêm abstraction, file mới hay tính năng mà yêu cầu không cần;
- không viết lại cả file cho thay đổi nhỏ;
- không thêm xử lý lỗi cho tình huống không thể xảy ra;
- báo cáo, không sửa, lỗi thấy ngoài phạm vi.

Yêu cầu đó cũng thêm vào bước 6: kiểm diff, mỗi file và mỗi hunk phải truy về được yêu cầu.

Nên mượn thêm câu hỏi kiểm của Moyu "Is my diff reviewable in 30 seconds?". Cần đề phòng hai điều. Thứ nhất, cách diễn đạt "without a concrete need" là quá lỏng. Thứ hai, luật "không chạm file ngoài yêu cầu" mà không định nghĩa file nào được yêu cầu ngầm định có thể làm agent giao thiếu trong codebase nhiều tầng như YGZ.

Với riêng YGZ, đây là việc của repo YGZ, không phải của Harness: nếu muốn dùng rule này, nên khôi phục mệnh đề về test và xử lý xung đột với `project-rules-services.mdc:195` trước.
