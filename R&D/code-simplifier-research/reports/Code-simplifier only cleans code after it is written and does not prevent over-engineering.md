# Code-simplifier chỉ dọn code sau khi viết, không chặn over-engineering

**`code-simplifier` (thư mục `plugins/code-simplifier` trong `anthropics/claude-plugins-official`) là một subagent Claude Code duy nhất, chạy sau khi code đã viết, để làm gọn code "vừa sửa" mà không đổi hành vi.** Plugin chỉ có 3 tệp: `plugin.json`, một prompt 52 dòng (3.181 byte), và `LICENSE` Apache-2.0. Anthropic thêm plugin ngày 2026-01-09; nội dung prompt chưa đổi kể từ đó, phiên bản vẫn là `1.0.0` ([lịch sử commit](https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/code-simplifier), đọc 2026-12-05). Con số 49.168 sao (2026-12-05) là của **cả marketplace**, không phải của plugin ([repo API](https://api.github.com/repos/anthropics/claude-plugins-official)). Bốn issue mở vẫn đúng với nội dung hiện tại: quy tắc chỉ dành cho JS/TS, sửa chuỗi prompt, viết lại tệp Markdown, và tự khẳng định "không đổi hành vi" mà không chạy kiểm tra nào. Harness này có 650 tệp được theo dõi, trong đó 528 là Markdown, và không có mã nguồn cần làm gọn. Khuyến nghị: **Reject: không cài plugin; dùng `/simplify` có sẵn của Claude Code khi cần dọn code, và bịt lỗ hổng over-engineering bằng một mệnh đề trong #075 qua `improve-harness`.**

## Plugin là một prompt dọn code hậu kỳ, không phải một cổng chặn phạm vi

- Prompt có năm quy tắc: giữ nguyên chức năng, áp chuẩn dự án "từ CLAUDE.md", làm rõ code, giữ cân bằng, và chỉ sửa code "vừa sửa hoặc vừa chạm trong phiên" ([agent L11-L41](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L11-L41)).
- Phần "chuẩn dự án" ghi cứng quy tắc JS/TS: ES module, ưu tiên `function` thay arrow function, kiểu trả về tường minh, Props React ([agent L13-L20](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L13-L20)).
- Frontmatter đặt `model: opus` và không giới hạn tool. Subagent vì vậy có Edit và Write, và sửa tệp trực tiếp ([agent L1-L5](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L1-L5)).
- Bước 4 ghi "Ensure all functionality remains unchanged", nhưng không nêu test, build hay type check nào ([agent L43-L50](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L43-L50); [#4785](https://github.com/anthropics/claude-plugins-official/issues/4785)).
- Dòng cuối bảo agent tự chạy "without requiring explicit requests" ([agent L52](https://github.com/anthropics/claude-plugins-official/blob/0222014ee4c005916dd3662a736fa3d0409b89ab/plugins/code-simplifier/agents/code-simplifier.md#L52)). Dòng này nằm trong prompt của subagent. Mô tả ngắn 172 ký tự không có chữ "proactively", nên việc tự gọi phụ thuộc vào phán đoán của agent chính (suy luận).

## Cài đặt nhẹ, không ghi rule hay hook, nhưng chỉ chạy trên Claude Code

- Khi cài, plugin chỉ thêm một mục subagent. Plugin không ghi `AGENTS.md`, `CLAUDE.md`, hook, settings hay MCP config.
- Tải ngữ cảnh: khoảng 40 token mỗi phiên (mô tả) và khoảng 800 token mỗi lần gọi (thân prompt). Đây là ước tính 4 ký tự/token.
- Không có hook, nên plugin không chặn Read, Grep hay các bước đọc đầu phiên.
- Mỗi lần chạy tốn một subagent Opus. Không có dữ liệu rời máy ngoài lời gọi model.
- Chỉ Claude Code đọc được định dạng này. Codex, OpenCode và Antigravity không có bản tương ứng.
- Plugin chưa được cài trên máy này: `claude plugin list` ngày 2026-12-05 không có `code-simplifier`.

## Chính chủ Anthropic, giấy phép rộng, nhưng lỗi hành vi để mở gần một năm

- Giấy phép Apache-2.0; Anthropic kiểm soát dự án ([repo API](https://api.github.com/repos/anthropics/claude-plugins-official)).
- Chỉ hai commit chạm thư mục plugin: thêm plugin (2026-01-09) và thêm `LICENSE` (2026-02-20).
- `pr-review-toolkit` có một bản sao thân prompt y hệt, chỉ khác phần mô tả.
- Các issue mở còn đúng với nội dung hiện tại:
  - [#204](https://github.com/anthropics/claude-plugins-official/issues/204) (2026-01-12, 7 reaction): quy tắc ES/React không hợp với dự án khác, ví dụ Rust.
  - [#208](https://github.com/anthropics/claude-plugins-official/issues/208) (2026-01-12): agent sửa nội dung chuỗi prompt LLM trong code Python.
  - [#297](https://github.com/anthropics/claude-plugins-official/issues/297) (2026-01-28): agent viết lại tệp prompt `.md`, tài liệu, YAML/JSON vì "code" không được định nghĩa.
  - [#4785](https://github.com/anthropics/claude-plugins-official/issues/4785) (2026-08-02): khẳng định "không đổi hành vi" mà không kiểm tra.
  - [#6307](https://github.com/anthropics/claude-plugins-official/issues/6307) (2026-09-25): xin đọc `AGENTS.md` bên cạnh `CLAUDE.md`.
- Không có test, không có số lượt cài công khai.

### Nhầm lẫn giữa plugin và `/simplify`

Issue [#1304](https://github.com/anthropics/claude-plugins-official/issues/1304) báo lỗi phạm vi `git diff main...HEAD` trong worktree và gọi nó là "code-simplifier plugin". Plugin không có skill hay lệnh `git diff` nào. Lỗi đó thuộc skill `/simplify` đóng gói sẵn trong Claude Code. Hai thứ khác nhau.

## Tuyên bố "không đổi hành vi" chưa được kiểm chứng; `/simplify` có sẵn làm cùng việc

- Tuyên bố chính của plugin là làm gọn mà giữ nguyên chức năng. Không có bằng chứng độc lập nào ủng hộ. Ba issue (#208, #297, #4785) báo điều ngược lại.
- Phương án thay thế gần nhất là `/simplify` của Claude Code: "Review the changed code for reuse, simplification, efficiency, and altitude cleanups, then apply the fixes". Skill này đã có trong phiên, không cần cài, và không ghi cứng quy tắc TS. Thân skill nằm trong Claude Code nên chưa đọc được (khoảng trống).
- Bản sao trong `pr-review-toolkit` có cùng prompt, cùng lỗi.
- Các nghiên cứu song song trong đợt này (`rnd-superpowers`, `rnd-karpathy-skills`) nhắm vào hành vi trước khi viết code. Báo cáo này chưa đọc kết quả của chúng.

## Plugin không chặn over-engineering: nó giữ lại phần thừa như "chức năng"

Over-engineering chủ yếu là vấn đề phạm vi: làm nhiều hơn yêu cầu. Plugin chạy sau khi code đã viết, nên không ngăn được việc viết phần thừa. **Quy tắc đầu tiên của nó, "All original features, outputs, and behaviors must remain intact" (L11), còn bảo vệ mọi tính năng thừa mà agent đã thêm.**

| Loại over-engineering | Plugin nói gì | Kết quả |
| :--- | :--- | :--- |
| Tính năng không được yêu cầu (YAGNI) | L11 giữ mọi tính năng | Giữ lại |
| Diff tối thiểu | L41 giới hạn chỗ sửa; L52 thêm một lượt sửa không ai yêu cầu | Không giúp, có thể làm diff lớn hơn |
| Abstraction | L26 bỏ "redundant abstractions"; L37 giữ "helpful abstractions" | Một phần |
| Tệp mới | Không nhắc | Bỏ sót |
| Test không được yêu cầu | Không nhắc | Bỏ sót |
| Refactor không được yêu cầu | L28 "Consolidating related logic"; L15-L20 quy tắc style | Có thể tự gây ra |

So với Harness:

- [#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) L35-L36 yêu cầu "smallest coherent change" và cấm chọn mặc định không có tài liệu làm mở rộng chính sách sản phẩm. Quy tắc này chạy trước và trong khi sửa.
- [#058](../../../docs-harness/project-constraints/1115-unit-test-authority.md) cấm viết unit test khi User chưa cho phép.
- #075 L62 đòi bằng chứng chạy được trước khi báo xong. Bước L48 của plugin không đạt điều này.
- Khoảng trống: Harness chưa có dòng nào gọi tên "abstraction mới, tệp mới, refactor không được yêu cầu" là mở rộng bị cấm. Plugin cũng không lấp khoảng trống này. Tôi chỉ đọc các tệp ràng buộc nạp đầu phiên; cổng search-worker không cho tìm toàn repo.

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

Repo thử: [YGZ](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy) tại commit `b144931b` (2026-05-13), clone `--depth 1` vào thư mục scratch. Chỉ đọc: không chạy agent, không chạy code YGZ hay plugin, không cài gì.

Sự thật về YGZ:

- Back end .NET 8 (Basket, Catalog, Discount, Identity, Ordering) và hai app Next.js. Theo `git ls-files`: `cs` 943, `tsx` 292, `ts` 210 tệp.
- Không có `CLAUDE.md` hay `AGENTS.md`. Quy tắc agent nằm trong 28 tệp Cursor `.mdc`. Vì vậy nguồn "chuẩn dự án" của plugin (L13) không tồn tại, và chỉ còn danh sách TS ghi cứng.
- Không có project test nào.
- Trong `apps/admin/src`, 57 tệp khai báo component kiểu arrow, 27 tệp kiểu `function`. Mọi trang dashboard dùng arrow.

| Yêu cầu thay đổi | Diff tối thiểu | Phần thừa dễ xảy ra | Đánh giá |
| :--- | :--- | :--- | :--- |
| A. "Dùng coupon không trừ số lượng; sửa đi." | `Coupon.cs:25` đổi `init` thành `private set`; thêm `AvailableQuantity--;` trong `Coupon.cs:92-98` | Thêm kiểm tra hết hạn/trạng thái (lỗi `Expired`, `Inactive` chưa dùng ở `Errors.Coupon.cs:12-13`, `IsValid()` chưa dùng ở `Coupon.cs:84-90`); cột row-version kèm migration; project test mới; helper log cho 3 lệnh log gần giống nhau ở `UseCouponHandler.cs:28-29, 36-37, 48-49` | **Bỏ sót.** L11 giữ các kiểm tra và code concurrency; không dòng nào nói về test hay migration; L26/L28 còn đẩy về phía helper log. |
| B. "Ẩn coupon hết hạn trong danh sách admin." | Thêm điều kiện `ExpiredDate` vào `Where` ở `GetCouponsHandler.cs:28` | Lớp specification dùng một lần; DTO lọc/phân trang cho record rỗng `GetCouponsQuery.cs:8`; phương thức mới trong `IGenericRepository` | **Chặn một phần.** L26 có thể bỏ abstraction một lần dùng; L37 và L11 giữ phần còn lại. |
| C. "Làm trang danh sách coupon giống trang events." | Điền trang stub `coupons/page.tsx:1-9` theo mẫu `events/page.tsx` (267 dòng) | Tìm kiếm, bộ lọc, dialog tạo không được yêu cầu; tách `DataTable` dùng chung rồi refactor trang events | **Bỏ sót, thêm churn.** L28 khuyến khích gộp logic; L16 đòi `function`, trái với kiểu arrow của mọi trang dashboard; plugin không đọc quy tắc `.mdc` như `project-rules-admin.mdc:38`. |

Đường dẫn trong bảng là tương đối từ `Services/Discount/YGZ.Discount.Domain/Coupon/`, `.../Domain/Core/Errors/`, `.../Application/Coupons/Commands/UseCoupon/`, `.../Application/Coupons/Queries/GetCoupons/` và `apps/admin/src/app/dashboard/promotion-management/`. Đường dẫn đầy đủ có trong ghi chú `ygz_static_test.md`.

Kết quả: **2 bỏ sót, 1 chặn một phần, 0 chặn hẳn.** Với A và B, #075 và #058 của Harness chặn được phần lớn phần thừa trước khi viết. Đánh giá này là suy luận tĩnh; hành vi model thực tế chưa được đo.

## Harness này: không có code để làm gọn, và đã có quy tắc mạnh hơn

Số đo ngày 2026-12-05 trên `main` tại `0a80bbb`:

- 650 tệp được theo dõi: `md` 528, `html` 46, `py` 25, `yaml` 22, `json` 9, `ps1` 3.
- 46 tệp `SKILL.md` = 23 skill, sao ở `.agents/skills/` và `.claude/skills/`. Không skill nào làm gọn code.

Kiểm tra độ phù hợp:

- **Trùng lặp**: `/simplify` có sẵn làm cùng việc. #075 và #058 đã phủ diff tối thiểu và test không được yêu cầu. Plugin không thêm quy tắc nào Harness thiếu.
- **Bề mặt ghi**: không ghi tệp quy tắc, hook hay settings. Cài plugin là đổi settings Claude Code của User, cần User đồng ý ([#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md)).
- **Bước đọc đầu phiên**: không ảnh hưởng.
- **Host**: chỉ Claude Code; Codex, OpenCode, Antigravity không có.
- **Tải ngữ cảnh**: khoảng 40 token mỗi phiên, khoảng 800 token mỗi lần gọi, cộng chi phí Opus.
- **Dữ liệu và chuỗi cung ứng**: không có code chạy; rủi ro thấp. Marketplace không ghim phiên bản, nên prompt có thể đổi mà không tăng version.
- **Giấy phép và quản trị**: Apache-2.0, Anthropic quản lý.
- **Rủi ro riêng cho repo này**: plugin viết lại Markdown mà nó coi là code (#297). Markdown là 81% tệp của Harness.

## Kết luận

**Verdict: Reject.** Lý do chính: plugin là bước dọn code hậu kỳ, giữ nguyên mọi tính năng thừa (L11), nên không chặn over-engineering. Plugin còn mang quy tắc JS/TS ghi cứng, có thể tự gây refactor, và có lỗi viết lại Markdown trong khi Harness gần như toàn Markdown. `/simplify` có sẵn đã phủ nhu cầu dọn code.

Mẫu nên tránh: một agent "tự chạy không cần yêu cầu" (L52) và một tuyên bố "không đổi hành vi" không có kiểm tra (L48).

Bước tiếp theo đề xuất: chờ kết quả các nghiên cứu song song, rồi qua `improve-harness` thêm một mệnh đề vào #075, ví dụ: "no new abstraction, file, refactor or feature beyond the request; tests follow #058". Lấy cách diễn đạt tốt nhất từ các nghiên cứu đó. Không cần cài plugin nào cho việc này.
