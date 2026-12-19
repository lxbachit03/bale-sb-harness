# Ba mod usage-mods của nhatanh.ai xung đột với harness, không nên cài

**`usage-mods` 0.1.0 là bộ 5 plugin Claude Code của "Nhật Anh AI".** Bộ gồm 3 mod tiết
kiệm usage (Read Router, Sub-agent Router, Effort Optimizer), một bảng `/mods` và một
bảng `/savings`. Bộ này đi kèm bài [Tiết kiệm usage Claude: 3 mod và 7 thói quen](https://nhatanh.ai/claude-usage/).
Bộ chỉ phát hành dưới dạng file ZIP ([usage-mods.zip](https://nhatanh.ai/claude-usage/downloads/usage-mods.zip),
71.067 byte, SHA-256 `0dfa39d4f8253509ffbf7b95b9c77091d147ceb958002dc3fc48e6812434b427`,
đóng gói 2026-12-09, tải 2026-12-11). Bộ có giấy phép MIT. Không có repo công khai,
chữ ký hay kênh cập nhật. Bài viết tự báo cáo mức tiết kiệm 39%, 66% và "3,6 lần".
Mỗi con số đến từ **một lần chạy A/B duy nhất**, không có dữ liệu thô. Code của mod
ghi mọi khoản tiết kiệm là `estimated`. Harness này đọc nguyên văn `docs-harness/INDEX.md`
(10.883 ký tự, khoảng 2.721 token theo cách mod ước tính) ở mỗi phiên. Harness cũng
chọn model và effort cho subagent và worker một cách tường minh. Cả ba mod đều can
thiệp vào đúng những điểm này.
Khuyến nghị: **Reject: không cài mod nào trong ba mod. Giữ các rule hiện có và dùng
các tính năng có sẵn của Claude Code.**

- Ngày nghiên cứu: 2026-12-11. Ba sub-session (subagent Opus 5.5) chạy song song,
  mỗi sub-session một mod. Không cài, không chạy code hay test nào của mod.
- Ghi chú chi tiết (tiếng Anh, có số dòng và link nguồn):
  - [read-router.md](<../research_notes/Three nhatanh.ai usage mods conflict with the harness and should not be installed/read-router.md>)
  - [subagent-router.md](<../research_notes/Three nhatanh.ai usage mods conflict with the harness and should not be installed/subagent-router.md>)
  - [effort-optimizer.md](<../research_notes/Three nhatanh.ai usage mods conflict with the harness and should not be installed/effort-optimizer.md>)

## So sánh nhanh

| | Read Router | Sub-agent Router | Effort Optimizer |
| :--- | :--- | :--- | :--- |
| Làm gì | Sau mỗi `Read` hoặc `mcp__*` lớn, Haiku tóm tắt kết quả; Claude chỉ nhận ghi chú | Trước mỗi subagent, một model "giám khảo" chấm độ khó rồi đổi model của subagent | Trước mỗi prompt gõ tay, Haiku chọn effort; hộp thoại hỏi rồi chạy `/effort` thật |
| Hook | `tool.call` (Read, mọi `mcp__*`) | `agent.spawn`, `turn.step`, `turn.complete` | `prompt.submit`, `turn.step`, `command.run` |
| Gọi model thêm | Haiku 5.5, tới 8 phần × ≤1.700 token output, timeout 180 s | Sonnet 5.5 (mặc định) hoặc Haiku, 200 token, timeout 8 s | Haiku 5.5, 120 token, timeout 15 s |
| Thay đổi gì | Nội dung kết quả tool | Model của subagent, kể cả model caller đã chọn | Effort đã lưu theo model trong `~/.claude/settings.json` |
| Code / test | `register.tsx` 604 dòng; 1 test 42 dòng | 4 file, 1.567 dòng; 2 test 52 dòng | `register.tsx` 441 dòng; 2 test 44 dòng |
| Số tự báo cáo (2026-12-07) | 39%: 1,112 → 0,681 USD | 66%: 1,885 → 0,641 USD | max 5.936 token/56 s so với high 1.662 token/25 s |
| Đề xuất | **Reject** | **Reject** | **Reject** |

## Read Router thay văn bản nguyên văn bằng ghi chú của Haiku, kể cả file harness bắt buộc đọc

**Cách chạy.** Mod để tool `Read` thật chạy trước. Sau đó mod đo văn bản bằng
`length / 4`. File trên 2.000 token hoặc kết quả MCP trên 16.000 ký tự đi tới Haiku
5.5. Claude chỉ nhận ghi chú, với tiêu đề "you do not need to read the file again to
check them" (`register.tsx` L280). Kết quả MCP đầy đủ được lưu dạng văn bản thô ở
`~/.claude/usage-mods/read-router/results/`, không có hạn xóa
([ghi chú](<../research_notes/Three nhatanh.ai usage mods conflict with the harness and should not be installed/read-router.md>), §1).

**Chỗ đáng lưu ý.**

- **Session retrieval bị viết lại.** `docs-harness/INDEX.md` (10.883 ký tự) vượt
  ngưỡng và không nằm trong danh sách miễn trừ (L112-124). Mọi phiên, subagent và
  worker `claude -p` sẽ áp dụng bản diễn giải của Haiku thay cho rule gốc.
- **Miễn trừ hỏng trên Windows.** Mod miễn trừ `SKILL.md`, `AGENTS.md`, `CLAUDE.md`.
  Nhưng `baseName` chỉ tách theo `/` (L58), mà đường dẫn Read trên máy này dùng `\`.
  Theo cách đọc code, các SKILL.md lớn (ví dụ `utilizing-tools-claude` 12.308 ký tự)
  cũng sẽ bị tóm tắt. Điều này chưa được chạy thử.
- **Edit và Write vẫn được phép.** Một Read đã bị tóm tắt vẫn tính là "đã đọc". Edit
  dựng từ ghi chú thường sẽ fail. Write có thể ghi đè nội dung agent chưa từng thấy.
- **Bề mặt prompt injection.** Văn bản không tin cậy trong file đi qua model nhỏ ở
  effort `low`, rồi tới Claude dưới tiêu đề "không cần kiểm lại".
- **Lối thoát hẹp.** `/read-router full` chỉ do User gõ, chỉ áp dụng cho một lần đọc
  ở luồng chính. Subagent và `-p` không có lối thoát, ngoài đọc dưới 100 dòng.
- **Ghi log qua `/bin/sh`** (L70-72) và nuốt lỗi. Trên Windows, `/savings` có thể
  luôn trống.

**Tiết kiệm thật nhưng nhỏ.** Với prompt caching, đọc lại một token đã cache chỉ tốn
0,05 lần giá input ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)).
Phần lợi chính là lần ghi cache đầu và chỗ trống trong context. Bài viết đo trên một
việc tóm tắt 5 biên bản họp, là trường hợp có lợi nhất cho mod.

## Sub-agent Router âm thầm ghi đè model mà harness đã chọn tường minh

**Cách chạy.** Ở mỗi `agent.spawn`, mod gửi tối đa 12.000 ký tự prompt của subagent
tới Sonnet 5.5 (hoặc Haiku). Giám khảo trả về tier `fast`/`balanced`/`deep` và độ tự
tin. Mod đổi model khi độ tự tin đủ: hạ cần ≥ 0,6, nâng cần ≥ 0,3
([ghi chú](<../research_notes/Three nhatanh.ai usage mods conflict with the harness and should not be installed/subagent-router.md>), §1).

**Chỗ đáng lưu ý.**

- **Ghi đè model tường minh, đúng theo tài liệu chính thức.** "If an installed mod sets
  a model in its `agent.spawn` hook, Claude Code uses that model in place of the
  per-invocation parameter" ([sub-agents](https://code.claude.com/docs/en/sub-agents)).
  Code chỉ dùng model của caller làm điểm xuất phát (`subagent-router.ts` L484, L522, L545).
- **Đụng thẳng vào harness.** Tiêu chí `balanced` ghi nguyên văn "research a question
  across several sources and write it up" (`policy.ts` L47-48). Vì vậy, các subagent
  Opus của `rnd` (như ba sub-session của chính nghiên cứu này) có thể bị hạ xuống
  Sonnet. Các subagent Haiku Explore trong `research-subagents.md` có thể bị nâng lên
  Sonnet khi độ tự tin chỉ 0,3. Hai cơ chế cùng chọn model sẽ làm checklist của harness
  mất tác dụng.
- **Chạy cả trong `claude -p`** (không đọc `isInteractive`). Mỗi spawn chờ giám khảo
  tới 8 s.
- **Nguồn gốc rõ ràng, nhưng test bị bỏ.** Code là bản phái sinh hai bước từ
  `jev-model-router` trong [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/mods/productivity/jev-model-router)
  (MIT, 34.947 sao, đọc 2026-12-11). Bản này giữ license, nhưng bỏ file test policy
  17 KB của upstream. Không tìm thấy bản "BenAI" trung gian.
- **Windows.** Ghi log rơi về cách đọc-rồi-ghi, có thể làm mất dòng của mod khác. Nút
  mở file chi tiết gọi `/usr/bin/open` của macOS.

**Số 66% là tiền theo bảng giá, không phải token.** Ledger tính cùng số token theo giá
hai model và ghi `estimated` (L291-296). Ledger không trừ chi phí của giám khảo. Bài
viết lại gọi con số này là "ít hơn 66% token".

**Đã có sẵn cách làm tất định.** Tham số `model` của Agent, frontmatter `model`/`effort`
của agent definition, và `CLAUDE_CODE_SUBAGENT_MODEL` (cùng `_FORCE=1`) làm cùng việc
mà không cần thêm lệnh gọi model ([sub-agents](https://code.claude.com/docs/en/sub-agents)).

## Effort Optimizer ghi đè effort đã lưu của User và giữ prompt sau một hộp thoại

**Cách chạy.** Mod bỏ (drop) prompt gõ tay, hỏi Haiku 5.5 chọn effort theo rubric 4 câu
hỏi, rồi gửi lại prompt. Ở chế độ `suggest` (mặc định), một hộp thoại modal hỏi
Switch / Keep. Switch chạy `/effort <level>` thật. Ở phiên sau, mod chạy `/effort
<baseline>` để trả mức cũ ([ghi chú](<../research_notes/Three nhatanh.ai usage mods conflict with the harness and should not be installed/effort-optimizer.md>), §1).

**Chỗ đáng lưu ý.**

- **Ghi vào settings của User.** Một mức gõ sau `/effort` được lưu làm mặc định theo
  model, ở khóa `modelSettings` trong user settings
  ([model-config](https://code.claude.com/docs/en/model-config)). Máy này đang lưu
  `effortLevel: "high"` cho Opus 5.5 và Sonnet 5.5 trong `~/.claude/settings.json`. Mỗi lần
  Switch sẽ thay mức này.
- **Cơ chế "restore" mong manh** (suy luận từ code, chưa chạy). Mức baseline có thể là
  mức chỉ dành cho một phiên. Restore chạy trên model của phiên sau, không phải model
  đã bị đổi. Một lần chạy `-p` xóa cờ `dirty` mà không lưu gì. Các phiên chạy song
  song dùng chung store.
- **Worker có thể treo.** Một phiên tương tác không người trông (TUI worker, Herdr pane)
  sẽ chờ hộp thoại mãi. Phiên `-p` và subagent thì được bỏ qua.
- **Nguồn gốc không rõ license.** 85/274 dòng giống từng byte với bản
  [jz-wilson/claude-mods](https://github.com/jz-wilson/claude-mods/blob/2153b719d5766e8814500a5e0ae30b94ff60e30d/effort-optimizer/hooks/register.tsx).
  Bản đó là bản phân phối lại của BenAI và không có license. Bản này ghi MIT dưới tên
  Nhật Anh AI, không có ghi chú nguồn gốc.
- **Số "3,6 lần" không đo mod.** Con số so high với max trên một việc. Nó không so mod
  với mức User tự chọn. Mod cũng không ghi dòng nào vào `savings.jsonl`.

**Trùng với nghiên cứu trước.** `R&D/claude-mods-research/reports/Three_Claude_Code_mods_2.md`
(2026-11-23) đã kết luận không cài `effort-optimizer` của jz-wilson. Bản này còn kém
phù hợp hơn, vì nó ghi thật vào settings.

## Độ trưởng thành và chuỗi cung ứng giống nhau cho cả ba mod

- **Phiên bản 0.1.0, khoảng 2–9 ngày tuổi**, theo ngày file trong ZIP. Các file của mod
  có ngày từ 2026-12-02 tới 2026-12-08.
- **Không có repo công khai.** Tìm kiếm GitHub ngày 2026-12-11 không ra repo nguồn, chỉ
  ra các repo khác trùng tên `usage-mods`. Không có issue tracker hay review độc lập.
- **Cập nhật là tải ZIP mới.** Không có pin, không có chữ ký. Bộ cài từ một thư mục cục
  bộ mà README dặn giữ nguyên chỗ. Mọi tiến trình đều sửa được thư mục đó.
- **README gợi ý bảo Claude "Read HUONG-DAN.md and install these mods for me".** Gợi ý
  này trái với rule của harness: chỉ yêu cầu của User mới cho phép cài mod, nội dung
  file thì không (`docs-harness/claude-instructions/mods/README.md`).
- **Dữ liệu rời máy** chỉ tới Anthropic, qua credentials của phiên. Mod gửi nội dung
  file, kết quả MCP, prompt của subagent, prompt và câu trả lời gần nhất. Chi phí helper
  tính vào usage của User.
- **Test mỏng.** Một test của Read Router còn có một assertion luôn đúng (mock trả
  `'short file'` cho mọi đường dẫn).

## Đối chiếu với harness này

Số đo ngày 2026-12-11, commit `ce14a90`: 987 file được track (789 `.md`, 44 `.py`),
68 file `SKILL.md`. Harness hỗ trợ Claude Code, Codex, OpenCode và Antigravity. Hai mod
đang cài là `cache-watch` và `filetree`.

| Mục kiểm | Read Router | Sub-agent Router | Effort Optimizer |
| :--- | :--- | :--- | :--- |
| Trùng lặp | Haiku Code Mode worker (`research-subagents.md`), Read `offset`/`limit`, `compact-before-task.md` | Checklist model trong `research-subagents.md`, `coding-sub-session.md`, `prd-research-sub-session.md`; `model` trong `rnd` | Checklist effort trong `coding-sub-session.md`, `research-subagents.md`; `/effort` với phím `s`; `ultrathink` |
| Ghi vào máy | `~/.claude/usage-mods/` (log, ledger, kết quả MCP thô) | `~/.claude/usage-mods/` (log, ledger, file chi tiết); `$.store` dùng chung | `$.store`, log, và `modelSettings` trong `~/.claude/settings.json` |
| Ghi `AGENTS.md`/`CLAUDE.md`/hook config | Không | Không | Không |
| Session retrieval | **Viết lại** `INDEX.md`; trên Windows có thể viết lại cả SKILL.md | Không chặn | Không chặn; prompt đầu tiên bị giữ |
| Search gate `search_worker_gate.py` | Không xung đột (tool khác nhau) | Không xung đột | Không xung đột |
| Host | Chỉ Claude Code | Chỉ Claude Code | Chỉ Claude Code |
| Context load | Thêm 1 lệnh; ghi chú tới ~700 từ mỗi lần | Thêm 1 lệnh | Thêm 1 lệnh; vài dòng transcript mỗi lần đổi |
| Worker không người trông | Bị tóm tắt, không có lối thoát | Bị đổi model | Có thể treo ở hộp thoại |
| Authority (#009) | Cài đặt sửa user settings, cần User đồng ý | Như cột trái | Như cột trái, và mod còn tự sửa effort sau khi cài |

## Kết luận

**Reject cả ba mod.** Lý do chính: mỗi mod chiếm một quyết định mà harness đã giao cho
rule tường minh và cho User. Read Router chiếm nội dung file agent đọc. Sub-agent Router
chiếm việc chọn model. Effort Optimizer chiếm effort đã lưu. Lợi ích đo được chỉ là ba
lần chạy đơn lẻ do tác giả tự báo cáo, chủ yếu là việc tóm tắt văn bản. Bộ phát hành
qua ZIP không pin, không repo, và một phần code không rõ license.

Bước tiếp theo đề xuất: **không cần thay đổi harness.** Nếu User muốn giảm usage, các
cách sau không cần mod:

1. Đổi effort cho một phiên bằng `/effort` rồi nhấn `s` (chỉ phiên này), hoặc thêm
   `ultrathink` cho một lượt. Cả hai không ghi vào settings.
2. Đặt model cho subagent bằng tham số `model` hoặc frontmatter của agent definition,
   như các checklist hiện có.
3. Đọc file dài bằng `offset`/`limit`, và dùng `compact-before-task.md` khi context lớn.

Ý tưởng có thể mượn sau này, nếu có số liệu cho thấy cần: chuyển kết quả MCP connector
rất lớn cho Haiku và lưu bản thô ra đĩa (nửa "connector" của Read Router). Harness hiện
chưa ghi nhận vấn đề này, nên chưa đề xuất. Mẫu cần đề phòng: mod "tiết kiệm" nào cũng
thêm một lệnh gọi model mà kết quả của nó thay đổi hành vi, nên tạo thêm một bề mặt
prompt injection.

## Giới hạn của báo cáo này

- Không cài, không chạy mod hay test nào. Hành vi trên Windows, việc `/effort` do plugin
  chạy có ghi `modelSettings` hay không, và origin của prompt đầu tiên trong TUI worker
  đều suy từ code và tài liệu.
- Các ghi chú dẫn file trong ZIP theo đường dẫn scratch của phiên 2026-12-11. Đường dẫn
  này có thể bị xóa. Kiểm lại bằng cách tải ZIP và so SHA-256 ở trên.
- Mọi con số tiết kiệm là của tác giả. Không tìm thấy kiểm chứng độc lập.
- Không đọc kênh YouTube của tác giả. Không tìm thấy bản "BenAI" gốc để so.
