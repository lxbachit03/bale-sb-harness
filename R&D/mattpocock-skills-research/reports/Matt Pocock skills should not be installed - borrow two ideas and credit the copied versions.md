# Bộ skill của Matt Pocock không nên cài, chỉ mượn hai ý và ghi công bản đã chép

**Trang [aihero.dev/skills](https://www.aihero.dev/skills) là trang giới thiệu cho một repo GitHub, [`mattpocock/skills`](https://github.com/mattpocock/skills)**. Repo này phát hành 27 skill dạng Markdown thành một plugin Claude Code tên `mattpocock-skills`. Trang còn mời đăng ký một khóa học 7 bài qua email. Ngày 2026-12-05, repo có **339,989 sao**, 28,799 fork, 247 issue mở, bản **v1.3.2** (2026-10-29), giấy phép **MIT**, và một người duy trì chính ([GitHub API](https://api.github.com/repos/mattpocock/skills)). Tuyên bố chính là các skill "nhỏ, dễ sửa, ghép được với nhau" và giúp agent làm việc như kỹ sư giỏi. Repo không có eval hành vi, nên tuyên bố này là tự báo cáo. **Harness đã dùng phần tốt nhất của repo này**: `writing-for-agents` được chép gần nguyên văn ngày 2026-08-15, và ý hỏi theo lượt của `grilling` đã vào `goal-griller` qua [#099](../../../harness-improvements/1124-goal-griller-question-rounds.md). Khuyến nghị theo từng skill:

- **Cả plugin: Reject** (không cài).
- **`retro`: Borrow**: đưa bảy nhóm "chỗ cần tìm" vào `improve-harness`.
- **`handoff`: Borrow**: đưa quy tắc ghi ngày, cảnh báo dữ kiện cũ và che bí mật vào `compact-before-task.md`.
- **`writing-for-agents` (bản đã chép): giữ, nhưng thêm ghi công MIT**.
- **`grilling`, `grill-me`, `grill-with-docs`, `wayfinder`: đã xử lý** ở nghiên cứu ngày 2026-11-24 và #099; không cần làm thêm.
- **20 skill còn lại: Reject**: Harness đã có skill làm việc đó, hoặc skill cần issue tracker hay code sản phẩm, hoặc skill trái constraint.

## Trang chỉ là cửa vào một repo; repo là 27 skill Markdown, 11 skill model tự gọi được

Đọc trang bằng trình duyệt tích hợp, không đăng nhập, ngày 2026-12-05. Trang có:

- Hai lệnh cài: `npx skills@latest add mattpocock/skills` và `claude plugins install mattpocock-skills`.
- Danh sách 27 skill chia sáu nhóm: Getting Started, Main Flow, Shaping, Engineering, Productivity, Reference.
- Changelog từ v1 (2026-06-18) đến v1.3 (2026-10-05).
- Form khóa học email cần tên và email. Tôi không đăng ký, vì form thu dữ liệu cá nhân.

Con số "339,980" trên trang nằm dưới nhãn "GITHUB STARS", cạnh nhãn "Total skill installs". Bố cục làm nhãn bị mơ hồ. API GitHub cho 339,989 sao cùng ngày, nên đó là số sao.

Mỗi skill là một file `SKILL.md`, có thể kèm file tham chiếu và `agents/openai.yaml` cho Codex ([invocation.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/.agents/invocation.md)). Có hai loại skill:

- **User-invoked (16 skill)**: chỉ người dùng gõ mới chạy (`disable-model-invocation: true`).
- **Model-invoked (11 skill)**: model tự gọi được. Đó là diagnosing-bugs, tdd, prototype, research, domain-modeling, codebase-design, code-review, pr, wizard, grilling, writing-for-agents.

Luồng chính là `grill-with-docs` → `to-spec` → `to-tickets` → `implement` → `code-review` → `retro`. Luồng này **giả định có issue tracker** GitHub hoặc GitLab. Ví dụ, `to-spec` đăng spec lên tracker. Khi chưa biết tracker, nó bảo người dùng chạy `/setup-matt-pocock-skills` ([to-spec](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/to-spec/SKILL.md)).

## Plugin chỉ chứa skill, nhưng skill setup ghi vào `AGENTS.md`/`CLAUDE.md` và plugin tự cập nhật

[`plugin.json`](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/.claude-plugin/plugin.json) chỉ khai báo 27 đường dẫn skill. Nó không có hook, MCP server, command hay agent. Phần ghi nằm trong các skill:

- **`setup-matt-pocock-skills` sửa `CLAUDE.md`, hoặc `AGENTS.md` khi không có `CLAUDE.md`**. Nó thêm khối `## Agent skills`, ghi `docs/agents/issue-tracker.md` và `docs/agents/triage-labels.md`, và có thể chạy `git init` hoặc `git remote add origin` ([setup](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/setup-matt-pocock-skills/SKILL.md)).
- `to-spec`, `to-tickets`, `triage`, `wayfinder` đăng issue ra GitHub hoặc GitLab qua `gh` hoặc `glab`.
- `research` ghi một file Markdown vào repo. `handoff` ghi vào thư mục tạm của hệ điều hành. `to-questionnaire` ghi file vào thư mục hiện tại.

Cách cài theo host ([README](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/README.md)):

| Host | Cách cài | Cập nhật |
| :--- | :--- | :--- |
| Claude Code | `claude plugin install mattpocock-skills@claude-plugins-official` | Tự động |
| Codex | `codex plugin marketplace add mattpocock/skills` | Tự động khi khởi động |
| OpenCode | `npx skills@latest add mattpocock/skills -a opencode` | Thủ công |
| Antigravity | Không có tài liệu | Không xác định |

Theo ghi chép của tác giả, marketplace chính thức ghim một SHA. Bản mới đến người dùng khi SHA đó được dời ([ADR 0002](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/.agents/adr/0002-ship-as-a-claude-code-plugin.md), tự báo cáo).

## Repo rất phổ biến, thay đổi nhanh, do một người quyết định

- Repo tạo ngày 2026-02-03. Lần push cuối là 2026-12-05. Có khoảng 10 người đóng góp ([contributors](https://api.github.com/repos/mattpocock/skills/contributors?per_page=1&anon=1)).
- Có bốn bản minor trong khoảng sáu tháng, từ v1 đến v1.3.2 ([releases](https://api.github.com/repos/mattpocock/skills/releases)). Tại commit đã ghim còn **29 changeset chờ phát hành**, gồm cả skill mới.
- Tác giả quản lý chặt: đề xuất skill mới bị đóng, và issue phải mô tả một lỗi đã gặp thật ([SCOPE.md](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/SCOPE.md)).
- CI chỉ kiểm tra frontmatter và version của plugin. Repo không có eval hành vi.
- Endpoint security advisories trả về danh sách rỗng ngày 2026-12-05.
- Giấy phép MIT yêu cầu giữ thông báo bản quyền trong "all copies or substantial portions" ([LICENSE](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/LICENSE)).

Hệ quả: nếu cài plugin tự cập nhật, hành vi agent trong Harness sẽ đổi theo nhịp của upstream, không qua `improve-harness`.

## Phần lớn skill đã có người làm thay trong Harness; chỉ `retro` và `handoff` thêm được điều mới

Bảng đầy đủ nằm ở note [alternatives_and_fit.md](../research_notes/Matt%20Pocock%20skills%20should%20not%20be%20installed%20-%20borrow%20two%20ideas%20and%20credit%20the%20copied%20versions/alternatives_and_fit.md). Tóm tắt:

| Nhóm skill | Harness đã có | Verdict |
| :--- | :--- | :--- |
| `writing-for-agents` | Bản chép, cùng tên, cùng mô tả | Giữ; thêm ghi công MIT |
| `grilling`, `grill-me`, `grill-with-docs` | `goal-griller` + #099 | Đã Borrow (2026-11-24) |
| `wayfinder` | `sequence-execution-plan`, plans/ | Đã nghiên cứu; chỉ mượn ý |
| `retro` | `improve-harness` chưa có danh mục chỗ cần tìm | **Borrow** |
| `handoff` | `compact-before-task.md` chưa có ngày, cảnh báo, che bí mật | **Borrow** |
| `wait-what` | PERSONA STE-lite, `UBIQUITOUS-LANGUAGES.md` | Reject |
| `research` | `rnd`, `xia` | Reject |
| `domain-modeling` | `docs-harness/domain/`, `domain-audit` | Reject |
| `setup-matt-pocock-skills` | `init-harness-repo` | Reject (ghi `AGENTS.md`) |
| `to-spec`, `to-tickets`, `implement`, `implement-spec`, `triage` | `prd-research`, `ticket-solving`, tickets/ | Reject (cần tracker) |
| `code-review` | `/code-review` của Claude Code, `blast-radius` | Reject (trùng tên) |
| `tdd` | #058 | Reject (trái constraint) |
| `diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `prototype`, `wizard` | Không cần | Reject (repo không có code sản phẩm) |
| `pr` | Commit thẳng lên `main` | Reject |
| `teach` | `lesson-path` | Reject |
| `to-questionnaire` | Câu hỏi của `prd-research` | Reject |
| `ask-matt` | `INDEX.md` | Reject (chỉ dùng được khi có plugin) |

Hai ý đáng mượn:

1. **`retro`** liệt kê bảy nhóm cần xem sau một phiên ([retro](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/engineering/retro/SKILL.md)):
   - Navigation: agent có tìm file nhanh không.
   - Automated checks: kiểm tra tự động nào lẽ ra bắt được lỗi.
   - Coding standards: reviewer cần thêm, bớt hay làm rõ luật nào.
   - Global AGENTS.md: hướng dẫn nào nên chuyển ra chỗ khác.
   - Tool economy: lệnh gọi công cụ nào tốn token.
   - No-ops: hướng dẫn nào không đổi hành vi agent.
   - Information access: agent thiếu thông tin gì.

   Hai luật đi kèm cũng hợp Harness. Thứ nhất, lỗi cơ học thì nên có kiểm tra tự động, không chỉ viết thêm luật. Thứ hai, `AGENTS.md` dùng "incredibly sparingly". `improve-harness` hiện bắt đầu từ "observed reusable friction" nhưng không nói tìm friction ở đâu. Danh mục này lấp đúng chỗ đó. Nhóm "tool economy" còn khớp với việc User quan tâm chi phí.
2. **`handoff`** có bốn quy tắc ([handoff](https://github.com/mattpocock/skills/blob/4536c43243015826ff5a107fa6379f3f2419ae6c/skills/productivity/handoff/SKILL.md)):
   - Ghi ngày giờ viết tài liệu.
   - Cảnh báo rằng dữ kiện có thể đã cũ, và kiểm tra lại trạng thái trước khi hành động.
   - Trỏ tới artifact bằng đường dẫn thay vì chép lại.
   - Che API key, mật khẩu và dữ liệu cá nhân.

   [`compact-before-task.md`](../../../docs-harness/claude-instructions/compact-before-task.md) đã liệt kê những gì cần giữ khi `/compact`. Nhưng nó thiếu ngày, thiếu cảnh báo dữ kiện cũ và thiếu bước che bí mật.

## Harness này: cài plugin trượt ba mục fit, mượn chữ thì qua hết

Số đo ngày 2026-12-05 tại `main` `4840b67`:

- 699 file được track: 591 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`, 9 `.json`, 3 `.ps1`, 2 file không đuôi, 1 `.pdf`.
- 24 `SKILL.md` trong `.claude/skills/` và 24 trong `.agents/skills/`. Hai danh sách khớp nhau.
- Harness không có code sản phẩm và không dùng issue tracker. Kế hoạch và ticket nằm trong `docs-harness/`.

Từng mục fit:

- **Trùng lặp**: 25/27 skill hoặc đã có trong Harness, hoặc đã được mượn, hoặc không áp dụng được (bảng trên). Chỉ `retro` và `handoff` thêm được ý mới. `writing-for-agents` sẽ **trùng tên** với bản đã chép, và `code-review` trùng tên với skill có sẵn của Claude Code.
- **Bề mặt ghi**: cài plugin đổi thiết lập Claude Code của User. Skill setup sửa `AGENTS.md`/`CLAUDE.md`. Bốn skill đăng issue ra ngoài. Theo [#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md), mỗi việc này cần User cho phép riêng. Khối `## Agent skills` cũng thêm một mục định tuyến thứ hai vào `AGENTS.md`, trong khi Harness giữ `AGENTS.md` là con trỏ tới INDEX.
- **Session retrieval**: không skill nào chặn Read, Grep hay các bước đọc lúc khởi động.
- **Host**: có plugin cho Claude Code, Codex và Copilot. OpenCode chỉ cài qua `npx skills`. Antigravity không có tài liệu.
- **Context load**: mô tả của 11 skill model-invoked dài khoảng **2.5 KB**, tức khoảng 600–700 token, nạp vào mọi phiên. Con số ước từ số byte, không đo bằng tokenizer.
- **Dữ liệu và supply chain**: plugin tự cập nhật trên ba host. `npx skills@latest` chạy installer không ghim phiên bản. Các skill tracker gửi dữ liệu ra GitHub hoặc GitLab.
- **Giấy phép**: MIT, một người duy trì. **Bản `writing-for-agents` đã chép không ghi tên tác giả hay giấy phép**. Lệnh `git log` cho thấy nó vào repo ở commit `84bd1ee` (2026-08-15). Diff theo từ chỉ ra rằng upstream chỉ đổi dấu câu từ đó tới nay. Repo Harness không có file `LICENSE` hay `NOTICE` ở gốc.

Với [#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md), hai ý Borrow đều vào một file đã có, không tạo skill mới. Vì vậy chúng không vi phạm luật "không thêm file hay helper dùng một lần".

## Kết luận

**Không cài plugin `mattpocock-skills`.** Lý do chính: **Harness đã có phần giá trị nhất của nó**, gồm `writing-for-agents` và cách hỏi của `grilling`. Phần lớn skill còn lại cần issue tracker hoặc code sản phẩm. Plugin còn kéo theo việc ghi vào `AGENTS.md`, trùng tên skill và cập nhật tự động ngoài `improve-harness`.

Bước tiếp theo đề xuất, mỗi bước là một yêu cầu `improve-harness` riêng, chỉ làm khi User đồng ý:

1. **Ghi công MIT cho `writing-for-agents`**: thêm vào cả hai bản (`.claude/skills/` và `.agents/skills/`) dòng nguồn `mattpocock/skills`, commit gốc, và thông báo bản quyền MIT. Việc này nhỏ nhất, và là nghĩa vụ giấy phép.
2. **Borrow `retro`**: thêm bảy nhóm "chỗ cần tìm" và luật "lỗi cơ học thì làm kiểm tra tự động" vào bước baseline của `improve-harness`. Cần một replay ngắn để chứng minh agent dùng danh mục này.
3. **Borrow `handoff`**: thêm ngày, cảnh báo dữ kiện cũ, trỏ artifact thay vì chép, và che bí mật vào prompt `/compact` trong `compact-before-task.md`.

Mẫu nên cảnh giác: skill setup ghi vào `AGENTS.md`, và plugin tự cập nhật. Cả hai đều vượt cổng `improve-harness`. Mẫu nên học: mỗi skill nhỏ, có điều kiện "done" rõ, và bộ skill giữ danh sách `.out-of-scope/` ghi lại những gì đã từ chối và lý do.

Folder nghiên cứu cũ [`R&D/aihero-skills-research/`](../../aihero-skills-research/Wayfinder_and_grill_me.md) (2026-11-24, về `grill-me` và `wayfinder`) được giữ nguyên. Nghiên cứu này nằm cạnh nó, dưới slug `mattpocock-skills`, theo đúng tên repo.
