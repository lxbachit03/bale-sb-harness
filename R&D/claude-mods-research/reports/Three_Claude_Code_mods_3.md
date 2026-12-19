# Mod Claude Code đợt 3: không có mod nào nên cài; mượn 8 ý tưởng và tự làm 2 mod

- Ngày: 2026-12-08 (dữ liệu đọc 2026-12-07 và 2026-12-08)
- Phạm vi (User chốt 2026-12-07): chỉ xét mod Claude Code ra mới hoặc cập nhật lớn sau 2026-11-23; bỏ 6 mod của đợt 1–2 và `cache-watch`.
- Ba mod được đào sâu, đọc code ở commit ghim:
  - `course-keeper` 0.7.3: <https://github.com/chapati23/course-keeper>, commit `4609f7b8` (2026-12-07)
  - `claude-kit` (plugin `kit`) 0.14.1: <https://github.com/ku5ic/claude-kit>, commit `11a3e490` (2026-12-07)
  - `claude-flightdeck` 0.6.2: <https://github.com/scasella/claude-flightdeck>, commit `626cc0b4` (2026-11-18, tag v0.6.2)
- Ghi chú chi tiết (có số dòng và link nguồn), trong `research_notes/Three Claude Code mods 3/`:
  - [discovery.md](<../research_notes/Three Claude Code mods 3/discovery.md>): danh mục 25 ứng viên
  - [course-keeper.md](<../research_notes/Three Claude Code mods 3/course-keeper.md>)
  - [claude-kit.md](<../research_notes/Three Claude Code mods 3/claude-kit.md>)
  - [claude-flightdeck.md](<../research_notes/Three Claude Code mods 3/claude-flightdeck.md>)

## Kết luận

**Mod là tính năng chính thức của Claude Code từ 2026-10-01 (bản 2.1.287), và hệ sinh
thái đã lớn: GitHub có 2.894 repo khớp "claude-mods", một catalog độc lập đếm 9.551
mod** ([blog Anthropic](https://claude.com/blog/claude-code-mods),
[awesome-claude-code-mods](https://github.com/karanb192/awesome-claude-code-mods), đọc
2026-12-07). Đợt này lọc theo mức liên quan được 25 ứng viên và đào sâu 3 mod.

Khuyến nghị: **Borrow. Không cài mod nào. Mượn 8 ý tưởng có tên vào các file Harness
hiện có, qua `improve-harness`. Nếu muốn, tự làm 2 mod nhỏ bằng `plugin-authoring`,
vì hai việc Harness cần nhất chưa có mod công khai nào làm.**

- **`course-keeper`**: ý tưởng tốt nhất đợt này: cảnh báo User khi agent lệch khỏi yêu
  cầu, không bao giờ tự sửa. Nhưng **mỗi câu trả lời tốn thêm một lệnh gọi model**, mỗi
  prompt thêm một lệnh gọi Haiku. Repo mới 17 ngày, một tác giả, 0 release.
- **`claude-kit`**: **không chạy trên Windows** ("no Windows support"; không có binary
  Windows, mọi guard tự tắt). Hook `rules-gate` chặn mọi tool call cho tới khi skill
  `kit-rules` được nạp, nên sẽ chặn bước đọc INDEX và `harness_check.py --quick` ở đầu
  session. Ước tính 12–15k token nạp cố định mỗi session.
- **`claude-flightdeck`**: sạch nhất: chỉ quan sát, không mạng, không gọi model, gần
  như 0 token context. Nhưng **nó không thấy worker Haiku Code Mode của Harness**, vì
  worker là process `claude` riêng. Phần đo context và cost trùng `/context`, `/usage`.

## Ba mod đào sâu: mỗi mod có một điểm hay, nhưng không mod nào đáng cài

| | `course-keeper` | `claude-kit` | `claude-flightdeck` |
| :--- | :--- | :--- | :--- |
| Làm gì | Sau mỗi câu trả lời, hỏi model xem turn có lệch `VISION.md` không; có lệch thì hiện cảnh báo trên ô prompt | 14 hook gọi binary Go, kèm 102 skill và 7 agent; hook Stop chạy check của dự án trước khi cho "done"; claim checker Haiku (tắt mặc định) | Dashboard: context, cost, rate limit, ô permission check, thẻ subagent, receipt, log |
| Chặn tool call? | Không; không có PreToolUse | Có: `rules-gate` chặn mọi tool tới khi nạp `kit-rules`; Stop hook bắt Claude làm lại | Không; mọi hook trả `next(e)` nguyên trạng |
| Gọi model | 1 fork model session mỗi câu trả lời + 1 Haiku mỗi prompt ≥12 ký tự | Gap-fill Haiku (bật mặc định, trần $0.50/batch); claim checker trần $1/lần (tự báo) | Không |
| Context nạp sẵn | ~0 (prompt check ~1.3k token chạy trong fork) | ~12–15k token (ước tính từ code) | ~0 (ước tính) |
| Windows | TypeScript thuần; chưa ai thử trên Windows | Không hỗ trợ | TypeScript thuần; CI chỉ chạy Ubuntu |
| Tuổi và mức độ | Tạo 2026-11-20; 39 commit; 0 sao; 0 release; 222 test | Tạo 2026-10-01; 38 commit; 21 release; 2 sao; 1 người | Tạo 2026-10-02; 68 commit; 9 release; 394 sao; 64 fork; 5 contributor (1 người làm 63 commit) |
| Cài từ marketplace | Bám đầu nhánh (`source: "./"`) | Bám `main`; tải binary từ GitHub release | Bám đầu repo |
| Verdict | Borrow | Reject cài, Borrow ý tưởng | Borrow |

Nguồn: [course-keeper.md](<../research_notes/Three Claude Code mods 3/course-keeper.md>)
mục 1–2 (`register.tsx:1182-1196`, `prompts/check.md`, API repo đọc 2026-12-07);
[claude-kit.md](<../research_notes/Three Claude Code mods 3/claude-kit.md>) mục 1–3
(`kit.yml:74-78`, `rulesgate.go:19-37`, README dòng 19, API đọc 2026-12-07);
[claude-flightdeck.md](<../research_notes/Three Claude Code mods 3/claude-flightdeck.md>)
mục 1–2 (`register.tsx:480-547`, API đọc 2026-12-07).

### Chỗ subagent tìm danh mục đã nói sai

Bước tìm danh mục chỉ đọc README. Khi đọc code, có 2 chỗ phải sửa:
- Claim checker của `claude-kit` tắt theo mặc định (`timeout: 0`). Khi bật, nó cũng
  không kiểm tra câu chat báo "done" (ADR 8).
- `claude-flightdeck` có push cuối 2026-11-19, trước mốc 11-23. Tôi vẫn xét vì đợt 1–2
  chưa xét mod này.

## 22 ứng viên còn lại: loại ở vòng lọc, chủ yếu vì trùng việc hoặc ghi vào chỗ Harness tự quản

Các verdict dưới đây dựa trên README (đọc 2026-12-07), chưa đọc code. Link đầy đủ và
ngày tạo, ngày push nằm trong [discovery.md](<../research_notes/Three Claude Code mods 3/discovery.md>) mục 2.

| # | Mod | Repo | Push | Verdict | Lý do chính |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | loopkeeper + 7 add-on | [connectwithub/loopkeeper](https://github.com/connectwithub/loopkeeper) | 12-07 | Reject | Vòng plan và cổng duyệt bằng hook trùng #075 và #009; dùng `notify-send` (Linux) |
| 3 | session-map, working-dot, plan-meter | [tristanmuzzu/claude-mods](https://github.com/tristanmuzzu/claude-mods) | 12-06 | Reject | Trùng `/usage` và `cache-watch`; README không nói ghi gì |
| 4 | context-map, ticket-phase, agents-panel… | [jquezada19/claude-mods](https://github.com/jquezada19/claude-mods) | 12-07 | Reject | Không có license nên không được dùng lại code; ý tưởng ticket-phase nằm ở ý tưởng mod B bên dưới |
| 5 | session-line, taskdeck, passalong | [jonathansvedelius-maker/claude-mods](https://github.com/jonathansvedelius-maker/claude-mods) | 12-07 | Reject | Đọc thư mục task trong `/tmp`; chưa rõ chạy trên Windows |
| 6 | recap-box, roadmap-keeper | [duysqubix/claude-mods](https://github.com/duysqubix/claude-mods) | 12-07 | Reject | Có khối tùy chọn sửa `~/.claude/settings.json` |
| 7 | flightdeck (điều phối) | [Kweiza/flightdeck](https://github.com/Kweiza/flightdeck) | 12-07 | Reject | Cần server Docker + Postgres; ghi cả hook của Codex |
| 10 | modstage | [qualixar/modstage](https://github.com/qualixar/modstage) | 12-07 | Reject | Chặn Bash gọi CLI agent; ghi `~/.gemini/config` của Antigravity |
| 11 | code-buddy | [yeschan119/code-buddy](https://github.com/yeschan119/code-buddy) | 12-07 | Reject | ~8.8k token mỗi session (ước tính); ghi `~/.claude/rules` |
| 12 | dojo-dev-kit | [linuxshark/agentic-dojo-kit](https://github.com/linuxshark/agentic-dojo-kit) | 12-04 | Reject | Thêm tới 6 mục vào `CLAUDE.md`, đi vòng qua `improve-harness` |
| 13 | moka-harness | [varunmoka28/moka-harness](https://github.com/varunmoka28/moka-harness) | 12-07 | Reject | Là một harness song song; khi có key thì gửi 4.000 ký tự task tới api.typesafe.ai |
| 14 | ultramod | [mertkayacs/ultramod](https://github.com/mertkayacs/ultramod) | 12-07 | Reject | Ghim rule vào system prompt (nạp sẵn mỗi turn); tạo git ref snapshot |
| 15 | triforce-mods | [ChiefD425/triforce-mods](https://github.com/ChiefD425/triforce-mods) | 12-07 | Reject | Router tự đổi effort; tự chạy `agy` |
| 16 | smarter-compact | [ManyGlue0/smarter-compact](https://github.com/ManyGlue0/smarter-compact) | 12-03 | Reject | Claude tự compact, ngược với `compact-before-task.md` (User quyết `/compact`) |
| 17 | clawd-buddy-gauges | [Vietanh2996/clawd-buddy-gauges](https://github.com/Vietanh2996/clawd-buddy-gauges) | 12-03 | Reject | GPL-3.0; trùng `cache-watch` |
| 18 | cmod | [heyJordanParker/cmod](https://github.com/heyJordanParker/cmod) | 12-07 | Reject | Ghi settings và keybindings, bật auto-update, file secret dạng plain text |
| 19 | statusline | [mayoral/claude-mods](https://github.com/mayoral/claude-mods) | n/s | Reject | Trùng status line và `cache-watch` |
| 20 | session-band | [JohnnyVizz/claude-kit](https://github.com/JohnnyVizz/claude-kit) | 10-12 | Ngoài phạm vi | Trước mốc ngày |
| 21 | usage-line | [sdcenter0/usage-line](https://github.com/sdcenter0/usage-line) | 12-01 | Reject | Trùng `/usage`; chỉ đọc metadata |
| 22 | herdr-claude-* | gabriel-mend | 12-01 | Ngoài phạm vi | Mod của Herdr app, không phải mod Claude Code |
| 23 | personal-pin | [flaviomartil/personal-pin](https://github.com/flaviomartil/personal-pin) | 12-07 | Reject | Không liên quan Harness |
| 24 | cache-tax | karanb192 (chưa mở repo) | n/s | Reject | Trùng `cache-watch`; giữ cache ấm thì tốn token |
| 25 | lot-map | alexeyw (chưa mở repo) | n/s | Chưa xét | Bản đồ tool call và hook; có thể đáng xét ở đợt sau |

**Mẫu lặp lại:** mod nhiều tính năng nhất thường cũng ghi vào nhiều chỗ nhất:
`CLAUDE.md`, settings, rule nạp sẵn, hook chặn tool. Harness giao các chỗ này cho
`improve-harness` và #009. Mod chỉ đọc thì phần lớn trùng `/context`, `/usage` hoặc
`cache-watch`.

## Harness này: hai nhu cầu chính chưa có mod nào phủ

Số đo lúc 2026-12-07 23:54 (+07), HEAD `1cef2e2`:
- 870 file tracked, trong đó 706 `.md`.
- 66 `SKILL.md`, gồm 33 trong `.claude/skills`.
- 1 project hook: `.claude/hooks/search_worker_gate.py` (PreToolUse).
- Plugin đang bật: `cache-watch@claude-mods`, bản 0.1.0, user scope.
- Harness phục vụ 4 host: Claude Code, Codex, OpenCode, Antigravity.

Kiểm theo từng mục fit:
- **Trùng việc:**
  - Kiểm tra lệch yêu cầu: #075 lo proof và self-review; `harness_check.py --requirements` in `docs/raw-requirements/` ra để đối chiếu.
  - Kiểm tra "done": #075 và `harness_check.py --findings`.
  - Đo context và cost: `/context`, `/usage`, `cache-watch`.
  - Phần mới thật sự: `course-keeper` kiểm tra lệch ngay sau mỗi turn; `claude-flightdeck` có thẻ cho từng subagent.
- **Ghi vào máy:**
  - Cài bất kỳ mod nào cũng sửa settings của User, nên cần User đồng ý riêng trong session đó (#009).
  - `claude-kit` còn chạy formatter trên file đã sửa và tải binary về máy.
- **Session retrieval:** chỉ `claude-kit` chặn bước đọc đầu session, qua `rules-gate`. Hai mod kia không có hook PreToolUse.
- **Host:** cả 3 mod chỉ chạy trên Claude Code. Codex, OpenCode và Antigravity không được gì.
- **Context load:**
  - `course-keeper`: ~0 token nạp sẵn, nhưng mỗi turn tốn thêm một lệnh gọi model.
  - `claude-kit`: ~12–15k token nạp sẵn.
  - `claude-flightdeck`: ~0 token.
  - Mọi con số đều ước tính từ code, chưa đo trong session thật.
- **Dữ liệu và chuỗi cung ứng:**
  - Không mod nào gửi dữ liệu ra ngoài, ngoài lệnh gọi model qua API của chính Claude Code.
  - Cả 3 đều cài theo đầu nhánh, không ghim phiên bản.
  - Bản thân API mod vẫn tự nhận là early access và có thể đổi.
- **License:** cả 3 đều MIT, mỗi repo do một người chính giữ.

**Hai nhu cầu chưa có mod nào phủ:**
- Thấy trạng thái worker Haiku Code Mode. Các worker này là process `claude` riêng, nên `claude-flightdeck` không thấy.
- Thấy kết quả `harness_check` và số token nạp ở đầu session. Đây là mục tiêu B: giảm ≥25% context đầu session.

## Tám ý tưởng nên mượn, mỗi ý có chỗ đặt trong Harness

Mỗi ý là một thay đổi riêng qua `improve-harness`, có record và replay. Danh sách
chưa xếp ưu tiên.

| # | Ý tưởng | Lấy từ | Đặt vào |
| :--- | :--- | :--- | :--- |
| 1 | Check chạy sau lần sửa cuối mới tính là proof | `claude-kit` (Stop hook) | #075 `1120-work-shape-proof-completion.md` |
| 2 | Kiểm tra tham chiếu không cần model: `file:line`, path, SHA, tên symbol phải tồn tại | `claude-kit` | `harness_check.py --findings` (hiện mới kiểm quote) |
| 3 | Chế độ "shadow" cho gate: ghi lại việc lẽ ra bị chặn nhưng vẫn cho qua, để thử gate mới trước khi bật | `claude-kit` (`shadow_rules`) | Tài liệu hook `search-worker-gate` |
| 4 | Gate tự mở khi lỗi, kèm thời gian chờ, để hook hỏng không khóa session | `claude-kit` | `search_worker_gate.py` và tài liệu của nó |
| 5 | Cảnh báo User, không tự sửa thay agent | `course-keeper` (ADR 0001) | Nguyên tắc cho mọi mod hoặc hook mới của Harness |
| 6 | Viết rule dưới dạng hành động vi phạm nó, kèm một replay test | `course-keeper` | `improve-harness` và `writing-for-agents` |
| 7 | Giữ nguyên văn chỉ dẫn thường trực của User khi compact | `course-keeper` | `compact-before-task.md` |
| 8 | Ghi rõ số nào đo được, số nào ước tính | `claude-flightdeck` | `cache-watch` và các báo cáo đo token |

## Nếu muốn có mod: tự làm 2 mod nhỏ thay vì cài của người khác

Bạn đã có repo riêng `lxbachit03/claude-mods` và skill `plugin-authoring`. Hai ý tưởng
dưới đây phủ đúng hai nhu cầu ở trên. Cả hai chỉ đọc và không gọi model.

- **A. `harness-band`:** band trên ô prompt, hiện:
  - dòng `RESULT` của `harness_check.py --quick` lúc mở session;
  - số token nạp sẵn đọc từ `$.session.usage()`.

  Bấm vào band thì xem các dòng drift. Mod này cho User thấy trạng thái Harness mà không phải đọc câu trả lời đầu tiên.
- **B. `worker-deck`:** panel liệt kê các worker Haiku Code Mode đang chạy, đọc từ dòng tiến độ hoặc transcript của chúng. Mỗi worker hiện câu hỏi, thời gian và token.

Một lựa chọn thứ ba có thể làm sau: lệnh `/req-check` chạy theo yêu cầu, không chạy mỗi turn. Lệnh này fork một lần, không dùng tool, để đối chiếu turn vừa xong với `docs/raw-requirements/`. Đây là ý tưởng của `course-keeper`, nhưng chỉ tốn tiền khi User gọi.

## Giới hạn của đợt này

- Chỉ là mẫu 25 trên hàng nghìn mod. Catalog `mods.aidojo.si` chưa được duyệt.
- 22 ứng viên chỉ được lọc qua README; claim về ghi file, mạng và gọi model chưa được kiểm trong code.
- Không cài và không chạy mod nào. Mọi con số token và cost là ước tính từ code.
- Chưa ai thử 3 mod trên Windows.
- Không tìm thấy thảo luận độc lập (Reddit, HN) về mod; chỉ có bài SEO.
- Chi phí thật của đợt này cao hơn ước tính 200–350k: 4 subagent dùng khoảng 482k token,
  chưa tính session chính.

## Bước tiếp theo đề xuất

**Quyết định của User (2026-12-08): không mượn ý tưởng nào.** Đợt này dừng ở báo cáo.
Đoạn dưới đây giữ lại làm lịch sử.

Chọn ý tưởng nào trong 8 ý để mượn trước. Đề xuất ý 1 và 2: rẻ, đặt vào file đã có,
và dễ kiểm tra bằng replay. Hoặc chọn làm mod A. Mỗi lựa chọn là một yêu cầu riêng qua
`improve-harness` hoặc `plugin-authoring`. Đợt nghiên cứu này không cài và không đổi gì.
