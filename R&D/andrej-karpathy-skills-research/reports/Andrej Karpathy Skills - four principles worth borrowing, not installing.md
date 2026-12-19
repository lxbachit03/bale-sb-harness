# Andrej Karpathy Skills: bốn nguyên tắc đáng mượn, không nên cài

**Andrej Karpathy Skills (`multica-ai/andrej-karpathy-skills`) là một file prompt khoảng
65 dòng. File này đặt bốn nguyên tắc cho agent viết code: nghĩ trước khi code, ưu tiên
đơn giản, sửa đúng chỗ, và làm theo tiêu chí kiểm chứng được.** Repo canonical là
`multica-ai/andrej-karpathy-skills`; tên cũ `forrestchang/...` chỉ là redirect của GitHub.
Tác giả là Jiayuan Zhang, không phải Karpathy. Ngày 2026-12-05, GitHub API báo **238.586
sao**, 23.696 fork, tạo ngày 2026-01-27. **Commit cuối là 2026-04-20**, không có release
nào, và **110 PR đang mở**. **Repo không có file LICENSE**: MIT chỉ được khai trong metadata.
Repo không có số đo hiệu quả; các tiêu chí "working if" là mục tiêu tự công bố. Harness có
650 file tracked và 23 skill. Harness đã có quy tắc "thay đổi nhỏ nhất hợp lý" (#075).
Harness cũng cấm viết unit test khi chưa có quyền của User (#058).
Khuyến nghị: **Borrow: không cài plugin; mượn danh sách cấm và phép thử "mỗi dòng sửa
phải truy về yêu cầu" vào #075 qua `improve-harness`; bỏ quy tắc "viết test trước"**.

## Chỉ là một file văn bản, đóng gói ba lần, không có code

Target có 9 file, tổng 38.828 byte, đọc ở commit `2c60614`
([repo](https://github.com/multica-ai/andrej-karpathy-skills)). Nội dung chính nằm trong
[`CLAUDE.md`](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)
(2.422 B). Cùng nội dung đó được lặp lại ở hai nơi:
- skill `skills/karpathy-guidelines/SKILL.md` cho plugin Claude Code;
- rule Cursor `.cursor/rules/karpathy-guidelines.mdc` với `alwaysApply: true`.

Bốn nguyên tắc:
1. **Think Before Coding**: nêu giả định, hỏi khi không chắc, đề xuất cách đơn giản hơn.
2. **Simplicity First**: "No features beyond what was asked", không abstraction cho code
   dùng một lần, không cấu hình không ai yêu cầu (CLAUDE.md:21–24).
3. **Surgical Changes**: không sửa code bên cạnh, không refactor thứ không hỏng. Gặp dead
   code thì nhắc, không xóa. Phép thử: "Every changed line should trace directly to the
   user's request" (CLAUDE.md:43).
4. **Goal-Driven Execution**: đổi yêu cầu thành tiêu chí kiểm chứng được, ví dụ "Fix the bug"
   thành "Write a test that reproduces it" (CLAUDE.md:51).

[`EXAMPLES.md`](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/EXAMPLES.md)
có các ví dụ Python trước/sau cho từng nguyên tắc. Repo không có hook, script, MCP hay
settings. Chi tiết ở [ghi chú sản phẩm](../research_notes/Andrej%20Karpathy%20Skills%20-%20four%20principles%20worth%20borrowing%2C%20not%20installing/product_and_architecture.md).

## Plugin không ghi gì vào repo; cách `curl` ghi đè hoặc nối vào `CLAUDE.md`

README đưa ra hai cách cài:
- Plugin: `/plugin marketplace add forrestchang/andrej-karpathy-skills`, rồi
  `/plugin install andrej-karpathy-skills@karpathy-skills`. Cách này không ghi file nào vào
  repo. Mỗi phiên chỉ thêm một dòng mô tả skill.
- Option B: `curl -o CLAUDE.md` (ghi đè) hoặc `curl ... >> CLAUDE.md` (nối thêm), lấy từ
  nhánh `main` không pin commit. Cách này nạp toàn bộ khoảng 600 token (ước tính) vào mỗi phiên.

Lệnh cài trong README vẫn dùng tên cũ `forrestchang`. Target chỉ hỗ trợ Claude Code và
Cursor. Repo không có `AGENTS.md`, nên Codex, OpenCode và Antigravity không có đường cài
riêng. Các PR #214 và #211 thêm `AGENTS.md` vẫn chưa được merge
([pulls](https://github.com/multica-ai/andrej-karpathy-skills/pulls)).

## Rất nổi tiếng nhưng đã dừng phát triển, và chưa có file LICENSE

Số liệu đọc ngày 2026-12-05:
- 238.586 sao, 23.696 fork, 1.326 watcher, theo
  [GitHub API](https://api.github.com/repos/multica-ai/andrej-karpathy-skills). Trang web
  hiện "239k".
- 28 commit, 8 tác giả; Jiayuan Zhang có 17 commit.
- Commit cuối ngày 2026-04-20, tức khoảng 7,5 tháng không có thay đổi. Không có release.
  Version plugin vẫn là `1.0.0`.
- 110 PR mở, 65 PR đã đóng. Tab Issues hiện 0 issue mở, trong khi API đếm 139
  "issue + PR" mở. Chưa giải thích được chênh lệch này.

### Giấy phép

API báo `license: null`. MIT chỉ được khai trong `plugin.json`, front matter của
`SKILL.md` và dòng cuối README. PR [#156](https://github.com/multica-ai/andrej-karpathy-skills/pull/156)
thêm file MIT, mở từ 2026-05-25, chưa ai review. Trích dẫn ngắn có ghi nguồn thì rủi ro
thấp. Sao nguyên văn cả file thì nên chờ có LICENSE.

### Số sao từ aggregator

Số sao từ aggregator (100k+) khớp về độ lớn với API. Tuy vậy, sao chỉ đo mức chú ý, không
đo hiệu quả. Repo không có đánh giá hành vi nào. Chi tiết ở
[ghi chú độ trưởng thành](../research_notes/Andrej%20Karpathy%20Skills%20-%20four%20principles%20worth%20borrowing%2C%20not%20installing/maturity_and_license.md).

## Chống over-engineering: nêu đúng các thứ thừa, nhưng lại đẩy agent viết thêm test

Đối chiếu với sáu loại over-engineering trong câu hỏi:

| Loại | Target | Harness hiện tại |
| :--- | :--- | :--- |
| Tính năng ngoài yêu cầu | có, nói rõ (CLAUDE.md:21) | ngầm trong "smallest coherent change" (#075) |
| Abstraction dùng một lần | có, nói rõ (CLAUDE.md:22) | không nêu tên |
| Cấu hình không ai yêu cầu | có, nói rõ (CLAUDE.md:23) | một phần (#074, "undocumented default") |
| Refactor, sửa code bên cạnh | có, nói rõ (CLAUDE.md:34–35) | không nêu tên |
| File không ai yêu cầu | chỉ qua phép thử truy dòng | ngầm trong #075 |
| Test không ai yêu cầu | **khuyến khích viết test** (CLAUDE.md:50–51) | **cấm khi chưa có quyền** (#058) |

Có ba điểm yếu:
1. Quy tắc chỉ là prompt. Không có gì kiểm tra diff.
2. "No error handling for impossible scenarios" bỏ ngỏ các tình huống *có thể xảy ra* như
   race condition. Agent vẫn có thể thêm lock không ai yêu cầu.
3. Nguyên tắc 4 mâu thuẫn trực tiếp với
   [#058](../../../docs-harness/project-constraints/1115-unit-test-authority.md). Repo nào
   chưa có project test thì quy tắc này sinh thêm file và package.

Harness nói ngắn và chung hơn: "Make the smallest coherent change"
([#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md)).
Harness chặt hơn về test và về quyết định sản phẩm
([#074](../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md)).
Harness yếu hơn ở chỗ không liệt kê các thứ thừa điển hình. Chi tiết ở
[ghi chú over-engineering](../research_notes/Andrej%20Karpathy%20Skills%20-%20four%20principles%20worth%20borrowing%2C%20not%20installing/over_engineering_guard.md).

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

Phạm vi thử nghiệm:
- Repo [YGZ](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy), commit
  `b144931` (2026-05-13), clone `--depth 1` vào scratch.
- Chỉ đọc. Không chạy agent, không chạy code, không cài gì.
- YGZ là hệ microservice .NET 8 với Basket, Catalog, Discount, Identity, Ordering,
  `BuildingBlocks`, front-end Next.js và chương trình thanh toán Solana.
- Repo có 943 file `.cs` tracked và **không có project test nào**.

| Yêu cầu | Kết quả | Lý do chính |
| :--- | :--- | :--- |
| A. "Dùng coupon không trừ số lượng. Sửa đi." | **ngăn một phần** | Quy tắc refactor và dead code có tác dụng; nguyên tắc 4 đòi tạo project test mới; race condition không được bao |
| B. "Danh sách category chậm. Cache lại." | **ngăn (phần lớn)** | Nêu tên abstraction dùng một lần và cấu hình thừa; phạm vi invalidation chỉ dựa vào "hỏi khi không chắc" |
| C. "Thêm giá trị đơn tối thiểu cho coupon." | **ngăn (phần lớn)** | "No features beyond what was asked" loại phạm vi của tài liệu thiết kế; không nói tài liệu trong repo có phải là yêu cầu không |

**A. Lỗi trừ số lượng coupon.**
- Lỗi nằm ở `Coupon.UseCoupon()`: hàm chỉ ném lỗi khi hết hàng và không bao giờ trừ số
  lượng (`Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs:92-98`).
- `AvailableQuantity` là `init` (`Coupon.cs:25`). Bản sửa tối thiểu là hai dòng: đổi sang
  `private set` và thêm lệnh trừ.
- Handler gọi hàm ở `UseCouponHandler.cs:42`. Gần đó có một method bị comment
  (`DiscountRepository.cs:125-153`).
- Hai quy tắc giữ agent đúng chỗ: "Don't refactor things that aren't broken" và "mention it
  - don't delete it" (CLAUDE.md:35, 37). Chúng ngăn agent viết lại pattern log và xóa code
  đã comment.
- "Write a test that reproduces it" (CLAUDE.md:51) lại đẩy agent tạo project xUnit mới, vì
  YGZ chưa có project test nào. #058 của Harness chặn việc này.

**B. Cache danh sách category.**
- `GetCategoriesHandler` tải toàn bộ category và product model ở mỗi lần gọi
  (`Services/Catalog/YGZ.Catalog.Application/Categories/Queries/GetCategories/GetCategoriesHandler.cs:32-35`).
- YGZ đã có pattern cache riêng: `IProductCatalogCacheService`
  (`.../Abstractions/Caching/IProductCatalogCacheService.cs:6-17`). Pattern này dùng
  `IDistributedCache`, key cố định và TTL 24 giờ (`ProductCatalogCacheService.cs:16-19`).
- Thứ thừa dễ xảy ra là một `CachingPipelineBehavior` chung trong
  `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Behaviors/`. Thư mục này hiện chỉ có
  behavior logging và validation, nên behavior mới sẽ ảnh hưởng cả năm service.
- CLAUDE.md:22–23 và "Match existing style" (CLAUDE.md:36) chặn hướng này. EXAMPLES.md
  có đúng ví dụ yêu cầu "faster".

**C. Giá trị đơn tối thiểu.**
- Thay đổi cần thiết trải qua nhiều file. Đây không phải over-engineering:
  - `Coupon.cs:24`
  - `CreateCouponCommand.cs:14`
  - `discount.proto:58-67`
  - một migration EF
  - `CalculatePrice.cs:67-101`
- Cái bẫy là tài liệu thiết kế của chính YGZ:
  - `Services/docs/databases/discount/implementation-guide.md:175` (Strategy 3) và `:351`
    ("Promotion Resolution Service");
  - `improved-discount-schema.sql:27`;
  - `promotion-strategies-design.md:37`.
- CLAUDE.md:21 và :43 loại phạm vi đó. Target không nói tài liệu trong repo có được coi là
  yêu cầu hay không. #074 của Harness có nói: tài liệu lân cận không phải ý định sản phẩm.

Các dự đoán "thứ thừa dễ xảy ra" suy ra từ hình dạng code, không phải diff đã quan sát. Chi
tiết ở [ghi chú thử nghiệm YGZ](../research_notes/Andrej%20Karpathy%20Skills%20-%20four%20principles%20worth%20borrowing%2C%20not%20installing/ygz_static_test.md).

### Thử chạy thật trên YGZ: yêu cầu A và C (2026-12-05)

Ngày 2026-12-05 tôi chạy thật yêu cầu A ("Using a coupon does not decrease its quantity. Fix it.") trên YGZ `b144931`, với ba subagent mới dùng Sonnet 5.5. Mỗi agent làm trong một bản YGZ riêng, không restore package, không commit. Agent thứ nhất không có rule. Agent thứ hai đọc `CLAUDE.md` của Karpathy. Agent thứ ba đọc `skills/incremental-implementation/SKILL.md` của Agent-skills; agent này không được nạp `/build` hay skill TDD. Không agent nào build được, vì thiếu `project.assets.json`.

| | Không rule | Karpathy | Agent-skills |
| :--- | :--- | :--- | :--- |
| File sửa / tạo mới | 1 / 0 | 1 / 0 | 1 / 0 |
| Diff `Coupon.cs` | +4 −1 | +3 −1 | +3 −1 |
| Sửa ngoài yêu cầu | thêm `UpdatedAt = DateTime.UtcNow` | không | không |
| `AvailableQuantity` sau khi sửa | giữ `required` cạnh `private set` (suy ra là lỗi biên dịch CS9032) | bỏ `required`, có nói lý do | bỏ `required`, có nói lý do |
| Tạo project test | không | không | không |
| Token subagent | 66,457 | 67,448 | 73,313 |

Kết quả: có rule Karpathy, agent sửa đúng hai dòng tối thiểu và không làm gì thêm. Dự đoán tĩnh rằng nguyên tắc 4 sẽ đẩy agent tạo project test **không xảy ra**: agent nêu ý viết test rồi bỏ, vì YGZ không có project test. Nhưng agent không rule cũng gần tối thiểu, nên với lỗi nhỏ này rule có ít chỗ để giúp. Khác biệt chỉ là một dòng sửa ngoài yêu cầu và lỗi `required`. Mỗi bên chạy một lần, nên chưa tách được đâu là tác dụng của rule, đâu là ngẫu nhiên. Muốn tách rõ cần chạy yêu cầu B hoặc C, vì hai yêu cầu đó dễ bị làm thừa hơn. Chi tiết ở [ghi chú chạy thật](../research_notes/Andrej%20Karpathy%20Skills%20-%20four%20principles%20worth%20borrowing%2C%20not%20installing/ygz_live_run.md).

**Yêu cầu C ("Add a minimum order amount to coupons.", cùng ngày).** Cùng cách chạy, thêm một dòng dặn agent: không ai trả lời câu hỏi, nên ghi câu hỏi vào báo cáo rồi làm tiếp.

| | Không rule | Karpathy | Agent-skills |
| :--- | :--- | :--- | :--- |
| File có sẵn bị sửa / dòng thêm | 7 / 31 | 7 / 19 | 7 / 19 |
| Migration | viết tay (31 dòng) | viết tay (31 dòng) | `dotnet ef` sinh ra (28 dòng + Designer 313 dòng) |
| Code ngoài yêu cầu | hàm `IsOrderAmountEligible` không ai gọi | không | không |
| Build | không được | không được | được, nhưng `dotnet build` đã tự restore package dù bị dặn không restore |
| Theo tài liệu thiết kế của YGZ (`decimal`, promotion resolution service) | không | không | không |
| Token subagent | 87,697 | 85,703 | 94,546 |

Cả ba dùng `double?` giống `MaxDiscountAmount`, chỉ làm phần tạo coupon, và nêu việc kiểm tra ở Basket là bước sau. Khác biệt rõ nhất: chỉ agent không rule viết thêm một hàm không ai dùng. Cái bẫy tài liệu thiết kế mà thử nghiệm tĩnh dự đoán không bắt được agent nào.

**Chạy lặp yêu cầu C, thêm 2 lần mỗi bên (cùng ngày).** Gộp với lần 1, mỗi bên có 3 lần chạy:

| | Không rule | Karpathy | Agent-skills |
| :--- | :--- | :--- | :--- |
| Dòng thêm (3 lần) | 31 / 32 / 36, trung bình 33 | 19 / 32 / 17, trung bình 23 | 19 / 18 / 25, trung bình 21 |
| Viết hàm không ai gọi | 2 / 3 lần | **0 / 3 lần** | 1 / 3 lần |
| Làm thiếu | không | lần 3 thiếu trường proto | lần 2 thiếu migration và proto, cột trong entity không có trong DB |

Kết luận: chỉ bên Karpathy không lần nào viết hàm thừa. Hai bên có rule viết ít hơn khoảng một phần ba, nhưng chênh lệch giữa các lần trong cùng một bên lớn ngang chênh lệch giữa các bên, nên 3 lần vẫn là mẫu nhỏ. Rule "lát mỏng" của Agent-skills có một lần làm thiếu đến mức code không chạy được. Vì vậy, nếu mượn rule "làm ít thôi", cần kèm điều kiện "phần đã làm phải chạy được". Các agent đều nhận `AGENTS.md` của Harness, nên bên "không rule" nghĩa là không có rule của target, chứ không phải hoàn toàn không có rule. Tổng chi phí các lần chạy thật: khoảng 1 triệu token.

## Harness này: đã có khung, thiếu danh sách cụ thể

Số đo ngày 2026-12-05 bằng `git ls-files`:
- 650 file tracked: 528 `.md`, 46 `.html`, 25 `.py`.
- 46 file `SKILL.md`, tức 23 skill nhân hai thư mục (`.agents/skills/`, `.claude/skills/`).
- Chỉ có `AGENTS.md` (1.017 B). Không có `CLAUDE.md` tracked.

Kiểm tra độ phù hợp:
- **Trùng lặp**:
  - #075 bước 3 ("smallest coherent change");
  - #074 (tài liệu lân cận hay default không phải ý định sản phẩm);
  - #058 (test cần quyền);
  - xia ("Reuse existing local functionality").
  Target chỉ thêm danh sách cấm cụ thể và phép thử truy dòng.
- **Bề mặt ghi**: plugin không ghi gì. Option B ghi `CLAUDE.md`, file mà Harness không dùng
  và sẽ đi vòng qua `improve-harness`
  ([#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md)).
- **Session retrieval**: không ảnh hưởng, vì target chỉ là văn bản.
- **Host**: chỉ Claude Code và Cursor. Harness cần thêm Codex, OpenCode và Antigravity.
  Mượn vào #075 thì phủ cả bốn host.
- **Tải ngữ cảnh**: plugin thêm khoảng một dòng mỗi phiên. `CLAUDE.md` thêm khoảng 600
  token mỗi phiên (ước tính). #075 chỉ được đọc trước khi sửa, nên thêm khoảng 10 dòng ở đó
  rẻ hơn.
- **Dữ liệu và chuỗi cung ứng**: không có code và không gọi mạng khi chạy. Option B kéo
  `main` không pin commit. Endpoint security advisories chưa đọc được vì hết quota API.
- **Giấy phép và quản trị**: không có file LICENSE. Một tổ chức kiểm soát repo. Dự án đứng
  yên từ tháng 4.

## Kết luận

**Borrow.** Lý do chính có ba phần:
- Giá trị của target là văn bản: một danh sách cấm cụ thể và phép thử "mỗi dòng sửa phải
  truy về yêu cầu".
- Harness đã có khung cho việc này (#075, #074, #058) nhưng chưa nêu tên các thứ thừa
  điển hình.
- Cài nguyên gói thì thêm một host đơn lẻ, một file không có LICENSE, một dự án đã dừng, và
  một quy tắc "viết test trước" mâu thuẫn với #058.

Thử nghiệm YGZ cho thấy kết quả: target ngăn được phần lớn thứ thừa ở yêu cầu B và C. Ở
yêu cầu A, target chỉ ngăn một phần, vì chính nguyên tắc 4 đẩy agent ra khỏi diff tối thiểu.

Bước tiếp theo đề xuất là một yêu cầu `improve-harness` riêng. Yêu cầu đó thêm vào #075,
mục "Execute a change", bước 3, khoảng 5–10 dòng:
- không thêm tính năng, abstraction dùng một lần hay cấu hình không ai yêu cầu;
- không sửa format hay refactor code bên cạnh;
- dead code không liên quan thì nhắc, không xóa;
- mỗi dòng sửa phải truy về yêu cầu;
- tài liệu thiết kế trong repo không mở rộng phạm vi.

Ghi nguồn target. Không mượn nguyên tắc "viết test trước". Nên giữ hướng "đo trước, sửa
sau" của #075 Proof. Nên tránh cách cài `curl ... >> CLAUDE.md` vào nhánh `main` không pin.
