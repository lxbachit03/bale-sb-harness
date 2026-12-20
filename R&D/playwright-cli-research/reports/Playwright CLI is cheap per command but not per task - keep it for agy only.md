# Playwright CLI rẻ theo từng lệnh nhưng không rẻ theo cả task: chỉ giữ nó cho agy

Playwright CLI (`microsoft/playwright-cli`, npm `@playwright/cli` 0.1.25, commit
[bca79d3](https://github.com/microsoft/playwright-cli/tree/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2), đọc ngày
6/12/2026) là lớp vỏ mỏng của Microsoft quanh engine `playwright-core`, cho coding agent điều khiển trình duyệt qua
shell. Mỗi lệnh in ra rất ít, nhưng lợi thế đó không còn giữ được khi tính cả task: Playwright MCP đã chuyển sang ghi
snapshot ra file từ tháng 3/2026, các phép đo độc lập không thấy CLI rẻ hơn, và phép đo trong Harness thấy CLI đắt hơn
pane trình duyệt có sẵn của Claude khoảng 22%. Khuyến nghị: **Adopt (giữ phạm vi): giữ `playwright-cli` 0.1.25 làm
công cụ trình duyệt cho Antigravity theo #098, không chạy `install --skills`, Claude Code vẫn dùng pane có sẵn, và
không cần thay đổi `improve-harness` mới.**

## CLI là lớp vỏ của Playwright, đầu ra mặc định nằm trong file chứ không trong context

README của Playwright có mục "Playwright CLI" trỏ tới repo `microsoft/playwright-cli`. Repo này có 37 file; bin duy nhất
`playwright-cli.js` gọi vào `playwright-core/lib/tools/cli-client`, còn toàn bộ logic nằm trong monorepo Playwright
([CLI@bca79d3](https://github.com/microsoft/playwright-cli/tree/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2);
[PW@2cfa0bc](https://github.com/microsoft/playwright/tree/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools)).
Bản trợ giúp công bố liệt kê **102 lệnh**; trang trợ giúp chung dài **7.532 ký tự** [measured, đếm từ
[help.json](https://unpkg.com/playwright-core@1.66.0-alpha-2026-11-18/lib/tools/cli-client/help.json)].

Sau mỗi hành động, CLI in mã Playwright tương ứng, URL, title và một link tới file `page-*.yml`. Cây accessibility chỉ
vào context khi agent gọi `snapshot` không kèm tên file. Quy tắc này nằm ở một dòng của engine:
`snapshotToFile = this._includeSnapshot !== 'explicit' || !!this._includeSnapshotFileName`
([response.ts:291](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/backend/response.ts#L291)).
Screenshot luôn ghi ra PNG. Session là một daemon nền theo tên (`-s=<name>`), mặc định headless, tự tắt sau một giờ
không có lệnh ([cli-daemon/program.ts:36-53](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-daemon/program.ts#L36-L53)).

## `install` và `--skills` ghi vào repo và tải trình duyệt

`playwright-cli install` (cờ `--init-workspace`) tạo `.playwright/`, và nếu có `.git` thì nối vào `.gitignore` dòng
"# Playwright CLI output (may contain credentials)" cùng `.playwright-cli/`. Nó tìm Chrome rồi Edge; thấy Edge thì
tải ffmpeg và ghi `.playwright/cli.config.json`; không thấy cái nào thì tải Chromium. Cờ `--skills` chép skill vào
`.claude/skills/playwright-cli` hoặc `.agents/skills/playwright-cli` của thư mục hiện tại (hoặc thư mục home với bản
global) ([cli-daemon/program.ts:92-180](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/packages/playwright-core/src/tools/cli-daemon/program.ts#L92-L180)).
Ngoài ra, mỗi ngày một lần CLI tự chạy `npm view @playwright/cli version`; biến `NO_UPDATE_NOTIFIER` hoặc `CI` tắt việc
này ([playwright-cli.js](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/playwright-cli.js)).

Với Harness, cả ba lần ghi đều đi vòng qua `improve-harness`: sửa `.gitignore` (trái #046, giữ mọi file được track),
thêm skill vào thư mục skill của repo, và thêm file cấu hình. Vì vậy #098 cài toàn cục, bỏ qua `install`, chạy trong
`$env:TEMP\agy-playwright` và chọn `--browser msedge` ([#098](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1124-agy-browser-playwright-cli.md)).

## Sản phẩm của Microsoft, mới mười tháng, còn dưới 1.0 và dựa trên bản alpha

Gói `@playwright/cli` ra bản đầu ngày 26/1/2026 và đã có 34 phiên bản; bản `latest` 0.1.25 ra ngày 18/11/2026. Tuần
29/11–5/12/2026 có **1.877.780 lượt tải**, so với **11.109.276** của Playwright MCP
([npm](https://registry.npmjs.org/@playwright/cli);
[downloads CLI](https://api.npmjs.org/downloads/point/last-week/@playwright/cli);
[downloads MCP](https://api.npmjs.org/downloads/point/last-week/@playwright/mcp)). Repo có **15.677 sao** nhưng được
tạo năm 2020 vì Microsoft dùng lại tên repo cũ; hai người đóng góp chính là `pavelfeldman` (68 commit) và `yury-s`
(41), cả hai là maintainer lõi của Playwright ([GitHub API](https://api.github.com/repos/microsoft/playwright-cli);
[contributors](https://api.github.com/repos/microsoft/playwright-cli/contributors)).

Giấy phép Apache-2.0. Bản 0.1.25 có SLSA provenance và workflow publish ghim action theo SHA. API advisory trả về
danh sách rỗng. Rủi ro chính là mỗi bản ghim `playwright` **alpha** (`1.66.0-alpha-2026-11-18`), và file `response.ts`,
nơi định hình mọi phản hồi của CLI lẫn MCP, có 40 commit gần nhất trong khoảng 13/3–18/11/2026
([npm](https://registry.npmjs.org/@playwright/cli);
[publish.yml](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/.github/workflows/publish.yml);
[lịch sử commit](https://github.com/microsoft/playwright/commits/main/packages/playwright-core/src/tools/backend/response.ts)).
Microsoft tự ghi rằng `secrets`, `redactUrlParams` và danh sách origin "không phải ranh giới bảo mật"
([README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md)).

## Microsoft khuyên CLI cho coding agent, nhưng khoảng cách với MCP đã thu hẹp

Microsoft viết rằng với coding agent thì CLI "is the best fit", còn MCP hợp với vòng lặp agent chuyên biệt cần giữ
ngữ cảnh trình duyệt liên tục. Bảng so sánh chính thức ghi chi phí token của CLI là "Lower" và của MCP là "Higher —
tool schemas + snapshots in context" [self-reported]
([CLI README](https://github.com/microsoft/playwright-cli/blob/bca79d3697a752a0b7fbfaeb09bcff18b9dab0a2/README.md);
[intro](https://playwright.dev/agent-cli/introduction)).

Vế "snapshots in context" đã lỗi thời. PR #39768 ("align MCP output mode", 19/3/2026) cho MCP dùng cùng quy tắc ghi
file, nên snapshot tự động sau mỗi hành động MCP nay nằm trong `.playwright-mcp/page-*.yml`
([PR #39768](https://github.com/microsoft/playwright/pull/39768);
[core.spec.ts](https://github.com/microsoft/playwright/blob/2cfa0bc6777a4b385a39d02c398738c850f03602/tests/mcp/core.spec.ts)).
Phần chênh còn lại là schema của tool, mà Claude Code đã hoãn nạp mặc định
([Claude Code MCP docs](https://code.claude.com/docs/en/mcp)).

## Theo cả task, không phép đo độc lập nào thấy CLI rẻ hơn

| Phép đo | Loại | Kết quả |
| :--- | :--- | :--- |
| Microsoft | self-reported | CLI "Lower", không đưa số |
| 114k (MCP) so với 27k (CLI) | claimed, không truy được nguồn gốc | có vẻ từ test-lab.ai (2/2026); một lần chạy lại gọi nó là số liệu cũ ([Better Stack](https://betterstack.com/community/guides/ai/playwright-cli-vs-mcp-browser/); [DEV](https://dev.to/aswani25/playwright-cli-vs-playwright-mcp-which-should-you-use-with-claude-code-1olh)) |
| Checkly, 30/7/2026 | independent | context cuối task 48–50k (MCP) so với 45–48k (CLI), 3 lần mỗi bên ([Checkly](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/)) |
| Slack Engineering, 11/6/2026 | independent | luồng dài: CLI ~85 lượt và ~6M token so với MCP ~40 lượt và ~3,5–3,8M ([Slack](https://slack.engineering/agentic-testing-where-agents-fit-in-the-e2e-testing-stack/)) |
| Harness, 23/11/2026 | measured | pane ~13,1k token / 22,9 s so với CLI ~16,0k / 28,1 s trên trang local nhỏ, 3 lần mỗi bên ([browser-tools study](../../browser-tools-research/reports/Browser_tools_token_comparison.md)) |
| web-agent-bench | independent, 2 sao | `agent-browser` 2,7k token/bước trong vòng lặp API mỏng so với 35k trong Claude Code; không đo Playwright CLI ([repo](https://github.com/nsosio/web-agent-bench)) |

Lý do chung: mỗi lệnh CLI in ít, nhưng agent phải gọi thêm `snapshot` để thấy trang, nên số lượt tăng. Trong Claude
Code, phần context gửi lại ở mỗi lượt lớn hơn phần đầu ra của tool.

## Tải cố định và chi phí mỗi hành động: đo trên pane của Claude

Ước lượng token = số ký tự / 4; ảnh = rộng × cao / 750. Playwright CLI và MCP không được chạy trong study này.

| Công cụ | Phần nạp | Khi nào | Ký tự | ≈ Token | Loại |
| :--- | :--- | :--- | ---: | ---: | :--- |
| Pane Claude | 20 định nghĩa tool `mcp__Claude_Browser__*` | đầu phiên (không hoãn trong phiên này) | ~18.500 | ~4.600 | estimated, cộng bằng mắt |
| Playwright CLI | mô tả skill | đầu phiên, nếu đã cài skill | 95 | ~25 | measured |
| Playwright CLI | `SKILL.md` | khi gọi skill | 16.619 | ~4.150 | measured |
| Playwright CLI | `--help` (không dùng skill) | khi agent chạy | 7.532 | ~1.900 | measured |
| Playwright MCP | 25 tool mặc định | đầu phiên, hoặc khi cần nếu bị hoãn | ≥15.368 | ≥3.850 | measured, chỉ phần chữ README |

Đo pane ngày 6/12/2026 trong phiên này, viewport 1024×768, mỗi kết quả kèm ~250 ký tự "Tab Context":

| Trang | Lệnh | Ký tự trả về | ≈ Token |
| :--- | :--- | ---: | ---: |
| playwright.dev | `preview_start` (mở tab) | 498 | 125 |
| playwright.dev | `read_page` all | 8.843 | 2.211 |
| playwright.dev | `read_page` interactive | 1.334 | 334 |
| playwright.dev | `get_page_text` | 3.150 | 788 |
| playwright.dev | `find` "Get started" | 259 | 65 |
| playwright.dev | screenshot 800×600 | 371 + ảnh | ~93 + ~640 |
| github.com/microsoft/playwright | `navigate` | 336 | 84 |
| github.com/microsoft/playwright | `read_page` all | 50.423 (cây 62.564, cắt ở 50.000) | 12.606 |
| github.com/microsoft/playwright | `read_page` interactive | 8.234 | 2.059 |
| github.com/microsoft/playwright | `get_page_text` | 11.007 | 2.752 |
| github.com/microsoft/playwright | `find` "Releases" | 694 | 174 |
| github.com/microsoft/playwright | screenshot 800×600 | 481 + ảnh | ~120 + ~640 |
| github.com/microsoft/playwright | `left_click` theo ref | 360 | 90 |

Hành động trên pane rẻ (84–125 token, không kèm trạng thái trang); chi phí nằm ở lệnh quan sát. Kết quả `read_page`
all trên GitHub vượt giới hạn inline nên Claude Code lưu ra file và chỉ đưa vào context 2.258 ký tự xem trước. Với CLI,
số liệu duy nhất có là của trang local nhỏ: 10 lệnh in tổng 4.596 ký tự, mỗi lệnh 100–290 ký tự, một `snapshot`
1,5–1,6k ký tự [measured, Harness 23/11/2026].

## Harness hiện tại: mỗi host đã có đường trình duyệt, chỉ agy dùng CLI

Số liệu ngày 6/12/2026 từ worker tìm kiếm trên HEAD `d1a2d93`: **844 file được track** (680 md), **64 `SKILL.md`**
(32 trong `.agents/skills`, 32 trong `.claude/skills`), không có `.mcp.json` hay MCP server nào trong repo.

- **Trùng lặp**: `utilizing-tools-agy` đã dẫn việc trình duyệt của agy tới `playwright-cli` 0.1.25 (#098);
  `utilizing-tools-claude` dẫn Claude tới pane, ưu tiên công cụ chữ và screenshot `scale: 0.5` (#096); Codex dùng
  "browser control skill" của nó. Study [browser-tools](../../browser-tools-research/reports/Browser_tools_token_comparison.md)
  đã đo pane với CLI. Study này bổ sung bằng chứng mã nguồn về PR #39768, số đo pane trên hai trang thật và bề mặt ghi
  của `install`.
- **Bề mặt ghi**: `install` sửa `.gitignore` và tạo `.playwright/`; `--skills` thêm skill vào `.claude/skills` hoặc
  `.agents/skills`. Cả hai cần authority của User theo constraint
  [0822](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) và đi qua `improve-harness`. Cách dùng của #098 tránh cả hai.
- **Session retrieval**: CLI không chặn hay đổi hướng Read, Grep hay các bước đọc đầu phiên. Skill của nó khai báo
  `allowed-tools: Bash(playwright-cli:*)`, chỉ có hiệu lực nếu skill được cài.
- **Host**: Claude Code, pane rẻ hơn CLI trong phép đo của Harness. Codex, có skill riêng. Antigravity, CLI là đường
  chính, đã qua replay trên Windows. OpenCode, chưa xác định: Harness chưa có đường trình duyệt và chưa thử CLI ở đó.
- **Tải context**: CLI thêm ~25 token nếu chỉ cài skill, ~4,2k khi gọi skill hoặc ~1,9k nếu đọc `--help`. Pane thêm
  ~4,6k ngay đầu phiên desktop (ước lượng). MCP thêm ≥3,85k khi nạp, nhưng Claude Code hoãn nạp.
- **Dữ liệu và chuỗi cung ứng**: kiểm tra phiên bản npm mỗi ngày, tải trình duyệt từ CDN của Playwright, dựa trên bản
  alpha, đầu ra `.playwright-cli/` có thể chứa thông tin đăng nhập. Trên Windows, PowerShell cắt `&` trong URL
  ([browser-tools study](../../browser-tools-research/reports/Browser_tools_token_comparison.md)) và bỏ dấu nháy kép
  trong tham số nháy đơn; browser đóng khi shell `run_command` thoát
  ([#098](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/harness-improvements/1124-agy-browser-playwright-cli.md)).
- **Giấy phép và quản trị**: Apache-2.0, Microsoft kiểm soát, đội lõi Playwright bảo trì.

## Kết luận

Giữ nguyên phạm vi #098: `playwright-cli` 0.1.25 cho Antigravity, cài toàn cục, không `install --skills`, đầu ra
trong `$env:TEMP`. Không đưa CLI vào Claude Code, vì pane đã có sẵn, rẻ hơn trong phép đo của Harness, và lợi thế
"ít token" của CLI chủ yếu là self-reported. Bản 0.1.25 vẫn là `latest` ngày 6/12/2026, nên chưa cần cập nhật.

Bước tiếp theo đề xuất: một phép đo lại có giới hạn, cùng một task trên một trang thật lớn (ví dụ trang GitHub ở
trên), pane so với CLI, 3 lần mỗi bên, để thay số liệu CLI hiện chỉ có trên trang local nhỏ. Việc này cần User cho phép
chạy CLI.

Khoảng trống: kích thước `snapshot` của CLI trên playwright.dev và GitHub chưa đo; tải tool của pane là ước lượng bằng
mắt (±25%); OpenCode và Codex chưa thử với CLI; phiên bản `@playwright/mcp` đầu tiên có #39768 chưa xác định.
