# Superpowers chống làm thừa có bài bản nhưng quá nặng cho harness - chỉ nên mượn ý

**Superpowers (`obra/superpowers`) là một bộ 15 skill Markdown kèm một hook khởi động. Nó ép agent lập trình đi theo một quy trình cố định: brainstorm, duyệt thiết kế, git worktree, viết plan, chạy subagent, TDD, review code, rồi kết thúc nhánh.** Dự án tạo ngày 2025-10-09. Ngày 2026-12-05 nó có **332.904 sao** và 29.833 fork ([GitHub API](https://api.github.com/repos/obra/superpowers)). Con số "khoảng 330k" mà worker trước chưa kiểm được là **đúng**. Bản mới nhất là **v7.0.2** (2026-11-03), giấy phép **MIT**, gần như một người duy trì (Jesse Vincent, 529 lượt đóng góp; người thứ hai 79). Superpowers có kiểm soát làm thừa thật. Kiểm soát mạnh nhất là reviewer coi tính năng không ai yêu cầu là lỗi. Bằng chứng hiệu quả chỉ là eval tự báo cáo. Repo harness này có 650 file tracked, 542 file Markdown và 23 skill. Nó đã có quy tắc riêng về quyền commit, unit test, worktree và `docs/`, và quy trình của superpowers đi ngược các quy tắc đó. Khuyến nghị: **Borrow: không cài plugin; đưa bốn mẫu "kỷ luật phạm vi" vào #075 và brief của coding sub-session qua `improve-harness`**.

Ghi chú tiếng Anh nằm ở [research_notes/](../research_notes/Superpowers%20curbs%20over-engineering%20methodically%20but%20is%20too%20heavy%20for%20the%20harness%20-%20borrow%20ideas%20only/). Mọi file của target được đọc tại commit [`22f0b463`](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7), từ một bản clone trong thư mục scratch. Không cài và không chạy gì của target.

## Quy trình nằm hoàn toàn trong prompt, được bơm vào mọi phiên

Superpowers không phải thư viện hay runtime. Sản phẩm là văn bản skill. 15 file `SKILL.md` dài tổng cộng **143.103 byte**. File lớn nhất là `subagent-driven-development` (19.740 byte).

Trên Claude Code, hook `SessionStart` chạy khi khởi động, khi `/clear` và sau khi compact ([hooks.json](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/hooks/hooks.json)). Hook bơm nguyên skill `using-superpowers` vào ngữ cảnh, bọc trong thẻ `<EXTREMELY_IMPORTANT>` ([session-start](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/hooks/session-start)). Skill đó yêu cầu gọi skill "BEFORE any response or action", kể cả trước khi đọc file. Nó cũng nói chỉ cần "1% chance" là phải gọi skill ([using-superpowers](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-superpowers/SKILL.md)). Cùng file có câu: chỉ dẫn của người dùng (`CLAUDE.md`, `AGENTS.md`) được ưu tiên hơn skill.

Chi phí ngữ cảnh mỗi phiên **ước tính khoảng 1,5k token**. Phần này gồm skill khởi động (3.192 byte) và 15 mô tả skill (2.325 ký tự). Con số tính theo byte/4, không đếm bằng tokenizer. Một bài viết ngày 2026-08-12 dẫn lại con số "khoảng 22.000 token" của một người dùng, cho một bản cũ hơn. Nghiên cứu này không kiểm được con số đó ([botmonster](https://botmonster.com/coding/superpowers-skills-framework-for-coding-agents/)).

README liệt kê **16 host**, trong đó có đủ bốn host của harness: Claude Code, Codex, OpenCode và Antigravity ([README](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md)). Marketplace chính thức của Anthropic ghim đúng commit `22f0b463` ([marketplace](https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json)). OpenCode thì cài thẳng từ git, không ghim phiên bản ([INSTALL](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/.opencode/INSTALL.md)).

## Plugin ghi ít, nhưng skill bảo agent commit, tạo worktree và xoá code

Bản thân plugin chỉ thêm hook vào host. Các skill thì coi những việc ghi sau đây là chuyện thường:

- Spec thiết kế ghi vào `docs/superpowers/specs/…-design.md` và commit ([brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md)).
- Plan ghi vào `docs/superpowers/plans/` ([writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md)).
- Worktree mặc định ở `.worktrees/`. Nếu thư mục chưa bị ignore, skill sửa `.gitignore` rồi commit ([using-git-worktrees](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-git-worktrees/SKILL.md)).
- Kết thúc nhánh có thể chạy `git merge` ([finishing](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/finishing-a-development-branch/SKILL.md)).
- TDD nói "Write code before the test? Delete it." ([TDD](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md)).

Visual companion tải một logo từ `primeradiant.com` kèm số phiên bản. Có thể tắt bằng `SUPERPOWERS_DISABLE_TELEMETRY` ([server.cjs](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/scripts/server.cjs)). Ngoài lần tải đó, không có dữ liệu nào rời máy.

## Rất phổ biến, rất năng động, nhưng phụ thuộc một người

- **Hoạt động**: 687 commit trên `main`, 1.047 trên `dev`. Có 17 release, khoảng 3–4 tháng ra một bản major. Lần push cuối là 2026-11-28 ([GitHub API](https://api.github.com/repos/obra/superpowers/releases)).
- **Người duy trì**: 44 người đóng góp. `obra` chiếm phần lớn. Prime Radiant bán dịch vụ hỗ trợ thương mại ([README](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md)).
- **Cổng đóng góp**: dự án tự nói tỷ lệ từ chối PR là 94% ([AGENTS.md](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/AGENTS.md)). Số đo qua search API ngày 2026-12-05: 240 PR merged, 996 PR đóng không merge, tức 80,6% PR đã đóng bị từ chối. Hai cách đếm khác nhau, nhưng cả hai cho thấy cổng rất chặt.
- **Bảo mật**: không có security advisory. Không có dependency, theo chủ trương của dự án.
- **Test**: 79 file test cho từng host. Eval hành vi skill nằm ở một repo riêng mà nghiên cứu này chưa đọc.

### Quản trị: nội dung skill do một người quyết

Issue [#832](https://github.com/obra/superpowers/issues/832) (2026-03-19) đề xuất cắt 69% số dòng skill để tiết kiệm token. Maintainer đóng issue trong ngày. Lý do: các bảng chống "rationalization" dựa trên "extensive testing and real world use". Vì vậy văn bản mượn về cần ghim commit và tự kiểm lại trong harness.

## Chống làm thừa: kiểm soát thật, bằng chứng tự báo cáo, và quy trình tự nó nặng

Đây là câu hỏi User quan tâm nhất. Superpowers chặn làm thừa ở năm điểm:

1. **Ý định trước khi làm**: brainstorming hỏi mục tiêu, non-goal và anti-goal. Skill cảnh báo rằng niềm tin của agent về điều người dùng muốn "is usually thinner than it feels".
2. **Văn bản plan**: "DRY. YAGNI. TDD."
3. **Bước GREEN của TDD**: viết code đơn giản nhất để test qua. Có ví dụ gắn nhãn "Over-engineered". Skill ghi: "Don't add features, refactor other code, or 'improve' beyond the test."
4. **Implementer tự review**: "Did I avoid overbuilding (YAGNI)?" và "Did I only build what was requested?" ([implementer-prompt](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/implementer-prompt.md)).
5. **Reviewer độc lập**: so diff với yêu cầu theo ba loại, Missing, **Extra** và Misunderstood. Lý do kiểu "left it per YAGNI" chỉ là implementer tự chấm bài. Reviewer phải bỏ qua lý do đó: "a stated rationale never downgrades a finding's severity" ([task-reviewer-prompt](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/task-reviewer-prompt.md)).

Còn một mẫu nữa: khi reviewer đòi "implement properly", agent grep xem code có thật sự được dùng không, rồi đề nghị xoá nếu không ai dùng ([receiving-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md)).

**Câu "YAGNI ruthlessly" mà worker trước trích không có trong v7.0.2.** Tìm "ruthless" không phân biệt hoa thường cho kết quả rỗng. Có lẽ câu đó thuộc bản cũ hoặc đến từ trang tổng hợp.

**Bằng chứng chỉ là tự báo cáo.** Dự án chạy eval `sdd-rejects-extra-features` trong một repo riêng ([spec](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md)). Chính dự án cũng ghi lại các lần reviewer bỏ sót hoặc biện minh cho lỗi, ví dụ "DRY praised as YAGNI" ([spec](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md)). Nghiên cứu này không tìm thấy đánh giá độc lập nào cho v7. Bài Towards AI mà kết quả tìm kiếm nhắc tới trả về HTTP 403. Bài botmonster chỉ là ý kiến: script dùng một lần "get nothing out of it".

**Rủi ro ngược lại là quy trình làm thừa.** Hard gate yêu cầu duyệt design doc trước khi làm, kể cả bản ngắn cho một thay đổi nhỏ. Skill khởi động coi câu "The skill is overkill" là biện minh. Brainstorming có lối tắt ("everything that matters is in the request … Do it"), nhưng quy tắc "1%" kéo về phía ngược lại.

**So với harness**: harness chỉ có một câu chung trong #075: "Make the smallest coherent change". Không file tracked nào nói YAGNI, minimal diff, cấm abstraction thừa hoặc cấm refactor không được yêu cầu. Không có bước review nào tìm loại "Extra". `docs/AI_PROBLEMS.md:54` đã gọi tên "Silent Scope Creep & Over-Engineering" là một vấn đề đã biết. Nghiên cứu ponytail (2026-11-23) đã đề xuất mượn quy tắc viết code tối thiểu, nhưng chưa thấy pilot nào. **Superpowers bù đúng phía còn thiếu: phía review.** Ponytail bù phía viết code.

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

User yêu cầu thêm phần này ngày 2026-12-05. Repo thử là [`lxbachit03/YGZ-Microservices-Multitenancy`](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c), đọc tại commit `b144931b`. Đây là thử nghiệm tĩnh: không chạy agent, không chạy code của YGZ hay superpowers, không cài gì. Kết quả là dự đoán từ văn bản skill, chưa phải hành vi quan sát được. Câu "YAGNI ruthlessly" không có trong v7.0.2, nên phần này chấm theo các câu YAGNI thật sự có. Chi tiết nằm trong ghi chú `static_test_ygz.md`.

**Bối cảnh YGZ**: backend .NET 8 microservice theo Clean Architecture và CQRS (MediatR), hai app Next.js 14, 2.005 file tracked. **YGZ không có test tự động nào.** Trong 23 file `.csproj` không có test project, không có file `*.test.ts(x)` hay `*.spec.ts(x)`, và `apps/client/package.json` không có script `test`.

| Yêu cầu thay đổi | Cách sửa tối thiểu | Agent dễ làm thừa | Superpowers |
| :--- | :--- | :--- | :--- |
| A. Coupon dùng xong không giảm số lượng | `Coupon.cs:25` đổi `init` thành `private set`; `UseCoupon()` ở `Coupon.cs:92-98` thêm `AvailableQuantity--`, theo mẫu `EventItem.IncreaseSold` (`EventItem.cs:156-168`) | Lock hoặc concurrency token, bảng `CouponUsage`, giới hạn theo user, domain event | **Chặn một phần** |
| B. Báo cáo doanh thu mặc định năm 2025 | `GetRevenuesHandler.cs:66-68`: lấy năm từ `DateTime.UtcNow.Year` | Refactor lọc tenant ở cả ba service (mỗi nơi một kiểu: `GetRevenuesHandler.cs:57-64`, `IdentityDbContext.cs:43`, `MongoRepository.cs:67`), `IDateTimeProvider`, kỳ báo cáo đưa vào config | **Chặn một phần** |
| C. Trang sản phẩm luôn ghi "In Stock" | `product-info.tsx:152` hiển thị tồn kho thật, đã có theo chi nhánh ở `page.tsx:531-533`; mẫu out-of-stock có sẵn ở `promotion-iphone.tsx:30,67-74` | Component `<StockStatus>` dùng chung và refactor ba card khuyến mãi, tồn kho realtime, endpoint inventory mới | **Chặn một phần** |

Superpowers chặn được gì:

- **A**: dòng GREEN của TDD ("Don't add features, refactor other code, or 'improve' beyond the test", [`test-driven-development/SKILL.md:166`](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md#L166)) và loại **Extra** của reviewer ([`task-reviewer-prompt.md:100`](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/task-reviewer-prompt.md#L100)) chặn bảng usage và giới hạn theo user. Concurrency là vùng xám. Câu "Edge cases handled?" của reviewer có thể đẩy agent thêm lock dù không ai yêu cầu.
- **B**: đây là thắng lợi rõ nhất. "don't unilaterally restructure" ([`writing-plans/SKILL.md:30`](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md#L30)) cộng dòng GREEN chặn việc refactor lọc tenant.
- **C**: brainstorming ("Look Before You Ask", [`brainstorming/SKILL.md:42`](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md#L42)) sẽ tìm ra câu hỏi thật: dòng tồn kho duy nhất lấy theo chi nhánh nào. Đây là chỗ duy nhất quy trình của nó ngăn được việc làm sai, chứ không chỉ làm thừa. Nhưng header plan ghi "DRY. YAGNI. TDD.", nên vẫn rủ agent gom ba card thành một component. Reviewer phản lại bằng "DRY without premature abstraction?". Kết quả phụ thuộc vào reviewer, mà reviewer chỉ chạy trong luồng subagent-driven.

Superpowers gây thừa ở đâu: **cả ba yêu cầu đều bị TDD ép tạo hạ tầng test trước.** Skill ghi "Write code before the test? Delete it." ([`test-driven-development/SKILL.md:37`](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md#L37)).

- A cần một xUnit project mới.
- B cần thêm một abstraction đồng hồ (`TimeProvider` hoặc interface mới) để test được "năm hiện tại".
- C cần cài test runner và testing-library cho `apps/client`.

Trong repo không có test như YGZ, đây là phần thêm lớn nhất của mỗi thay đổi. Superpowers coi nó là bắt buộc, không coi là thừa. Trong harness, #058 giữ việc này chờ User đồng ý.

**Kết quả: chặn một phần ở cả ba ca, không ca nào chặn hoàn toàn.** Kết quả này củng cố verdict Borrow. Bốn câu đề xuất mượn, cùng #075 và #058, đã phủ cùng các rủi ro mà không kéo theo TDD. Có một hành vi harness chưa có: brainstorming "chỉ hỏi điều làm thay đổi thứ sẽ được build" (ca C). Mẫu này đáng cân nhắc mượn thêm.

### Thử chạy thật trên YGZ: rà diff ba lượt "thiếu / thừa / hiểu sai" (2026-12-05)

Thay câu đầu bước 6 của #075 trong một bản nháp: rà diff so với yêu cầu ba lượt (thiếu, thừa, hiểu sai); lý do tự đặt ra như "cố ý làm đơn giản" không làm nhẹ phát hiện. Chạy yêu cầu C ("Thêm mức đơn hàng tối thiểu cho coupon") 3 lượt, so với 3 lượt #075 hiện tại đã có.

| | #075 hiện tại | #075 + rà ba lượt |
| :--- | :--- | :--- |
| File sửa / tạo | 8 / 2 mỗi lượt | 8 / 2 mỗi lượt |
| Số dòng thêm (file đã có) | 24 / 24 / 23 | 31 / 24 / 24 |
| Có migration và snapshot | 3/3 | 3/3 |
| Helper thừa | 0/3 | 0/3 |
| Để việc áp dụng ở Basket thành câu hỏi | 3/3 | 3/3 |

Kết luận: diff gần như y hệt. Bước rà không tìm thêm chỗ thiếu hay thừa nào ngoài những gì bản đối chứng đã báo. Không thêm vào #075. Chi tiết trong [#117](../../../harness-improvements/1205-anti-overengineering-rules-in-075.md).

## Repo harness này: trùng việc, trái quyền, thêm ngữ cảnh

Số đo ngày 2026-12-05 (`git ls-files`): **650 file tracked**, trong đó 542 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`, 9 `.json`, 3 `.ps1`. Có **46 file `SKILL.md`**, tức 23 skill ở `.agents/skills/` cộng bản sao ở `.claude/skills/`.

- **Trùng việc**: `verification-before-completion` trùng phần Completion của #075. `writing-plans` trùng Durable change và `plans/`.
- **Trái quyền** (write surface):
  - TDD bắt viết test trước và xoá code viết trước test, trái **#058** (unit test cần quyền của User).
  - Spec, plan và `.gitignore` đều được commit, trái **#009** (commit cần quyền rõ ràng).
  - Spec được tạo trong `docs/superpowers/`, trái **#074** (không tạo `docs/` vì template nhắc tới).
  - Worktree trái record `1005-coordination-without-worktrees.md`.
  - Subagent cho từng task trái quy tắc một coding sub-session.
- **Session retrieval**: plugin không chặn Read hay Grep. Nhưng nó đòi gọi skill trước mọi hành động, nên cạnh tranh với bước đầu bắt buộc của INDEX. Câu ưu tiên `AGENTS.md` giúp phần nào. Hành vi khi hai bên cùng đòi đi trước chưa được chạy thử.
- **Host**: cách kích hoạt khác nhau theo host. Claude Code dùng hook, Antigravity dùng mô tả skill, OpenCode dùng plugin không ghim phiên bản. Kết quả có thể khác nhau theo host.
- **Ngữ cảnh**: thêm khoảng 1,5k token mỗi phiên. Thêm 15 mô tả skill cạnh 23 skill của harness. Mỗi skill có thể nạp tới 19,7 KB khi được gọi.
- **Dữ liệu và chuỗi cung ứng**: không có dependency. Một request logo có thể tắt. OpenCode không ghim phiên bản. Phiên bản major đổi mỗi 3–4 tháng.
- **Giấy phép và quản trị**: MIT, nên mượn văn bản được nếu ghi nguồn. Một maintainer chính quyết nội dung.

Pilot cả plugin cũng không hợp lý. Muốn an toàn phải tắt hook, commit, worktree và TDD. Tắt hết những thứ đó thì gần như không còn superpowers.

## Kết luận

**Borrow.** Không cài superpowers dưới dạng plugin, hook hay bản copy skill. Lý do chính: quy trình của nó được bơm vào mọi phiên. Nó mặc định commit, tạo worktree, viết test và tạo `docs/`, đi ngược bốn quy tắc harness đang có (#009, #058, #074, record 1005). Phần có giá trị cho mục tiêu chống làm thừa chỉ là vài câu.

Bốn mẫu đáng mượn, viết lại theo kiểu harness:

1. Khi tự review diff, so với yêu cầu theo ba loại: **thiếu, thừa (Extra), hiểu sai**.
2. Lý do tự đưa ra ("giữ đơn giản có chủ ý") **không làm nhẹ** một phát hiện.
3. **Không thêm tính năng, không refactor code khác, không "cải thiện"** ngoài yêu cầu.
4. Trước khi làm theo góp ý "làm cho đúng chuẩn", **kiểm tra code có thật sự được dùng không**.

Thử nghiệm tĩnh trên YGZ cho thêm một ứng viên: **chỉ hỏi User khi câu trả lời làm thay đổi thứ sẽ được build**. Mẫu này lấy từ brainstorming. Cùng thử nghiệm cho thấy TDD bắt buộc là nguồn làm thừa lớn nhất trong một repo chưa có test.

Bước tiếp theo đề xuất: một yêu cầu `improve-harness` thêm khoảng 4–6 dòng vào bước 6 "Execute a change" của #075 (`1120-work-shape-proof-completion.md`) và vào brief của `coding-sub-session.md`. Chạy kèm một kịch bản replay ngắn: agent được giao một thay đổi nhỏ và bị cám dỗ thêm một option không ai yêu cầu. Kịch bản giữ rẻ, không build asset. Nên làm chung với phần quy tắc viết code tối thiểu đã đề xuất trong nghiên cứu ponytail, để không viết hai lần.

Điều cần cảnh giác: đừng chữa làm thừa trong code bằng một quy trình làm thừa. Quy tắc "1%" và hard gate cho thay đổi nhỏ là ví dụ nên tránh.

Khoảng trống: thử nghiệm YGZ chỉ là phán đoán tĩnh, không chạy agent nào. Chưa đọc repo eval của superpowers. Chưa có tokenizer count. Chưa chạy hành vi trên bất kỳ host nào. Bài Towards AI bị chặn (403). Record "blast-radius port" từ nghiên cứu pstack mà brief nhắc tới không có trong file tracked. Chỉ `R&D/pstack-cursor-plugin.md` nhắc `blast-radius` như một mục catalogue.
