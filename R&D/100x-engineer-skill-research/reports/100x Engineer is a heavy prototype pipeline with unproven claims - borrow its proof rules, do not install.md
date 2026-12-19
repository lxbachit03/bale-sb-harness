# 100x Engineer là một dây chuyền làm prototype nặng với tuyên bố chưa được chứng minh: nên mượn luật chứng minh, không cài

**100x Engineer Skill (`DeadInternetStudios/100x-engineer-skill`) là bộ 13 skill `SKILL.md` cùng một CLI Node.js tên `100x`.** Nó dẫn agent qua tám giai đoạn, từ một brief đến một prototype đã polish, đã có model thứ hai review, kèm báo cáo và ảnh chụp màn hình. Repo tạo ngày 2026-11-23, có **5.837 sao** và 482 fork, bản mới nhất **0.1.7** (2026-12-07), trạng thái beta, giấy phép **MIT** ([GitHub API](https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill), [releases](https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/releases), đọc 2026-12-10). Một tài khoản viết khoảng 93% đóng góp. Tuyên bố chính là code "formally verified, production-ready". **Chưa có kết quả đo nào được công bố**: README còn để trống chỗ ghi benchmark, và giao thức bake-off chỉ hỏi về chế độ mockup nhanh. Harness này là repo hướng dẫn (723 trên 891 file là `.md`), không có app để dây chuyền chạy, và đã có #075, #074, `blast-radius`, `cross-review` phủ phần lớn ý tưởng. Khuyến nghị: **Borrow: không cài skill, plugin hay CLI; đưa hai luật chứng minh của 100x vào #075 qua `improve-harness`.**

Phạm vi: 100x tại commit [`be9ab2f`](https://github.com/DeadInternetStudios/100x-engineer-skill/tree/be9ab2fdd5544253ac2be6fbf7078670240e0aa3) (2026-12-09). Repo được clone `--depth 1` vào thư mục scratch. Không cài và không chạy mã nào của nó. Ghi chú tiếng Anh nằm ở `research_notes/100x Engineer is a heavy prototype pipeline with unproven claims - borrow its proof rules, do not install/`.

## 100x là dây chuyền làm prototype tám giai đoạn, chạy hàng giờ, không phải một skill nhỏ

Repo có 812 file. Phần lõi là CLI (15.420 dòng trong `lib/`) và 91 file test. Skill chính [`skills/100x/SKILL.md`](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/SKILL.md) dài 21.374 byte. Thư mục `references/` của nó dài 191.562 byte và được đọc dần theo từng giai đoạn.

Tám giai đoạn là: Core (phần rủi ro nhất trước), Build, Depth (các yêu cầu tiếp theo có thể đến), Polish (ba lượt, mỗi lượt có judge), Must not break (một test cho điều không được hỏng), Review (tối đa 5 vòng judge), Ship (chỉ preview deploy), Finish. Mỗi giai đoạn kết thúc bằng một commit, một tag `100x/<stage>` và một dòng log. Lệnh `100x finish` từ chối viết báo cáo khi một yêu cầu chưa có bằng chứng.

README nói rõ chi phí: **"A normal run takes hours … a run uses a good part of your plan"**. Chế độ `/100x-mockup` mất khoảng 15 phút và bỏ review. README cũng ghi "Not for small things" ([README](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/README.md)).

Phần "formal verification" là thật nhưng hẹp:

- Agent viết sáu thuộc tính cho mỗi khối: state, transitions, preconditions, postconditions, invariants, liveness.
- Agent chép [`property-checker.mjs`](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/assets/property-checker.mjs) vào project. Đây là model checker trạng thái tường minh, dùng chính hàm của project làm bước chuyển.
- Mỗi kết quả mang nhãn exhaustive, bounded hoặc sampled. Chỉ exhaustive là chứng minh, và chỉ cho model cùng giới hạn mà agent tự viết.
- Mỗi thuộc tính phải fail một lần trên lỗi cài sẵn (`100x verify mutate`) trước khi được tính.
- Sổ `verify/ledger.tsv` giữ hash của đoạn code được phủ. Code đổi thì dòng đó thành stale.

Repo còn một skill độc lập, [`standalone/prove-it/SKILL.md`](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/standalone/prove-it/SKILL.md), dài 4.839 byte, không cần CLI. Nó có năm bước: nêu rõ tuyên bố, chọn check nhỏ nhất có thể bác bỏ tuyên bố, chạy sau lần sửa cuối, nói rõ phạm vi, nói điều chưa kiểm.

## Cài đặt ghi vào thư mục skill dùng chung, và mỗi lần chạy commit, tag, có thể tạo branch

Theo [SECURITY.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/SECURITY.md), mục "What the tool does on your machine":

- **Thư mục home**: `~/.100x/` (cấu hình, bản ghi cài đặt, khoá ký `audit.key`, các gói tải về), `~/.local/bin/100x`, và **một link cho mỗi skill trong `~/.agents/skills`**. Codex và OpenCode đọc thư mục này.
- **Trong project**: `.100x/`, `verify/ledger.tsv`, và `.git/info/exclude`.
- **Git**: commit và tag sau mỗi giai đoạn; thay đổi lớn trên repo có lịch sử thì làm trên branch `100x/<slug>`; có thể chạy `git tag -f 100x/finish`. Không bao giờ push.
- **Chạy nền**: gallery server trên `127.0.0.1`, nút Run của nó, `100x review-run`, và một watchdog là tin nhắn hẹn giờ trong app agent, giới hạn tối đa 7 ngày.
- **Lệnh chạy với quyền của User**: `review.command` (judge không có hỏi duyệt tương tác), mọi dòng lệnh trong `verify/ledger.tsv`, và lệnh chạy của project.
- **Mạng**: không có analytics. Playwright 1.65.1 và `@cursor/sdk` 1.4.2 được ghim bằng SHA-512. `deploy.preview` mặc định là `auto`.

100x **không ghi** `AGENTS.md`, `CLAUDE.md`, hook hay cấu hình MCP. Nó đọc các file luật đó ở Stage 0 và hỏi User khi một luật cấm việc mà lần chạy cần ([rules.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/references/rules.md)).

Về host, theo [docs/harnesses.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/docs/harnesses.md) và [apps.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/skills/100x/references/apps.md):

- **Claude Code**: tác giả đã chạy trọn vẹn; có cả plugin.
- **Codex** và **OpenCode**: đọc `~/.agents/skills`; không ghi là đã chạy thử. Template judge cho Codex được viết "From memory of its docs".
- **Antigravity**: thư mục skill "not stated by a source"; judge `agy -p` đã chạy; danh sách allow của nó "không phải sandbox"; chưa ai chạy trọn một vòng review.
- **Windows**: cài đặt "not measured" trên Windows; cần `sh.exe` của Git for Windows.

## Dự án mới 17 ngày, đổi bản liên tục, một người viết gần hết

- Tạo 2026-11-23, push gần nhất 2026-12-09, 298 commit ([commits API](https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/commits?per_page=1), 2026-12-10).
- **Tám release trong 13 ngày**: v0.1.0 (2026-11-25) đến v0.1.7 (2026-12-07). Từ v0.1.4 mỗi bản có attestation và `SHA256SUMS`.
- Sáu người đóng góp. `DeadInternetStudios` có 276 đóng góp, khoảng 93% ([contributors](https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/contributors), 2026-12-10). README ghi "built by one person".
- Tài khoản tạo 2023-05-02. Tám repo công khai khác đều tạo từ 2026-11-16 đến 2026-12-03, mỗi repo 0–4 sao ([owner repos](https://api.github.com/users/DeadInternetStudios/repos), 2026-12-10).
- Câu "a former Cursor engineer" là tự công bố. Không tìm thấy nguồn ngoài xác nhận.
- Không có trên npm (registry trả 404, 2026-12-10). Kênh duy nhất là file release trên GitHub.

### Giấy phép, bảo mật và quản trị

Giấy phép MIT. 100x dựa trên nguyên tắc của [pstack](https://github.com/cursor/plugins/tree/main/pstack) (Lauren Tan, MIT) và vendor sẵn `unslop-text`.

Mảng bảo mật được làm kỹ bất thường so với tuổi repo: ghim mọi gói tải về, release có attestation, fuzzing hằng tuần, OpenSSF Scorecard, mô hình đe doạ viết thành văn. Nhưng có ba điểm cần biết, đều từ [SECURITY.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/SECURITY.md):

- Ngày 2026-11-28 Snyk chấm skill `100x` mức **Critical (E004)**, vì một comment mô tả cách lách bộ quét. Sau đó Snyk chấm `100x-overnight` Critical (2026-12-03). **Ngày 2026-12-06 dự án ngừng theo dõi Snyk.**
- Ranh giới chống prompt injection là "a line in a prompt, not a sandbox".
- "The changes were made and checked by one AI agent in one session … No person outside the project has reviewed them."

Không có security advisory công bố ([advisories](https://api.github.com/repos/DeadInternetStudios/100x-engineer-skill/security-advisories), 2026-12-10).

## Tuyên bố chính chưa có số đo; đánh giá độc lập duy nhất chọn "mượn ý tưởng"

| Tuyên bố | Bằng chứng | Loại |
| :--- | :--- | :--- |
| "formally verified, production-ready code" | README tự thu hẹp: chỉ exhaustive là chứng minh, và chỉ cho model agent tự viết; layout và copy được miễn | Tự công bố |
| Làm prototype tốt hơn cùng agent không có skill | Có [giao thức bake-off](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/be9ab2fdd5544253ac2be6fbf7078670240e0aa3/evals/PROTOCOL.md) mù, chặt. **Không có kết quả trong repo**; README còn comment "Benchmark headline goes here" | Chưa đo |
| Tám sản phẩm thật làm bằng 100x | Bốn ghi "with 100x assistance", bốn ghi "entirely"; không có log build | Tự công bố |
| Ví dụ biểu đồ cổ phiếu trong README | README ghi "The research app is made up, so the run is illustrated" | Minh hoạ |
| Đánh giá độc lập | [pi-herdr-orchestration #178](https://github.com/darkrei08/pi-herdr-orchestration/issues/178) (2026-12-02): trùng trực tiếp với các luật bằng chứng sẵn có; "Formal-verification claims require local validation"; verdict **"ADAPT CONCEPT"** | Độc lập |

Giao thức bake-off tự giới hạn: nó chỉ đo chế độ mockup trên prototype web nhỏ, không đo lần chạy đầy đủ. Lần chạy 2026-11-21 bị lộ nhãn: năm trang `skill-on` in chữ "UNREVIEWED mockup", và judge nêu chữ đó trong 7 trên 10 phán quyết của bốn cặp.

Đón nhận chủ yếu là danh sách và bảng xếp hạng xu hướng. Một bản tin tuần ghi sao tăng từ 2.029 lên 4.970 ([lavx](https://news.lavx.hu/article/open-source-weekly-week-49-100x-engineer-skill-and-7-more)). [ai.dosa.dev](https://ai.dosa.dev/tools/100x-engineer-skill) cảnh báo thời gian chạy dài và tốn token. [HeyClaude](https://heyclau.de/entry/skills/100x-engineer-skill) ghi "Not reviewed", rủi ro cài "Review first". Tất cả đọc ngày 2026-12-10.

### Các lựa chọn thay thế

- **Luật sẵn có của Harness**: #075 (Proof, Completion), #074 (tách sự kiện, suy luận, điều chưa biết), `blast-radius`, `cross-review`, `coding-sub-session.md` với advisor Opus. Không tốn thêm gì.
- **[obra/superpowers](https://api.github.com/repos/obra/superpowers)**: 335.381 sao, MIT. Skill `verification-before-completion` của nó trùng #075. Harness đã chọn Borrow cho superpowers (`R&D/superpowers-research/`).
- **pstack** trong [`cursor/plugins`](https://api.github.com/repos/cursor/plugins) (repo 22.719 sao): nguồn gốc của 100x. Harness có ghi chú `R&D/pstack-cursor-plugin.md`.
- **`prove-it`** của chính 100x: lấy được phần cốt lõi mà không cần CLI.

## Với Harness này, 100x không có gì để chạy, còn phần có giá trị đã trùng hoặc mượn được

Số đo cục bộ ngày 2026-12-10, commit `d4e297b`:

- 891 file được track; 723 file `.md`, 39 `.py`; không có app web.
- 66 file `SKILL.md`: 33 trong `.agents/skills/`, 33 bản sao trong `.claude/skills/`.
- Có skill `utilizing-tools-*` cho Claude Code, Codex, OpenCode, Antigravity (và Orca ADE).
- Các file đọc lúc bắt đầu một phiên Claude: 46.969 byte, khoảng 11,7k token (ước tính 4 byte mỗi token).
- `.claude/settings.json` có hook `PreToolUse` search-worker gate; kiểm tra cho `STATUS: current`.

Kết quả từng mục kiểm tra:

- **Trùng lặp.** #075 đã yêu cầu bằng chứng chạy được hoặc quan sát được và cấm ngụ ý check chưa chạy là đã đạt. #074 tách sự kiện với suy luận. `blast-radius` chứng minh bằng cách chạy code thật. `cross-review` lấy model của nhà cung cấp khác để review. Điều 100x thêm được: (a) **check phải được thấy fail một lần trước khi tính**, (b) **nhãn phạm vi exhaustive / bounded / sampled**, (c) sổ ledger có hash để đánh dấu chứng minh cũ, (d) chính dây chuyền làm prototype.
- **Quyền ghi.** Link vào `~/.agents/skills` (Codex, OpenCode đọc), `~/.100x/`, `~/.local/bin`, `review.command` toàn cục. Trong repo: commit và tag mỗi giai đoạn, branch `100x/<slug>`, `git tag -f`. Commit cần quyền rõ ràng của User theo #009. Branch đi ngược sở thích commit thẳng lên `main` của User (bản nháp #143). Không ghi `AGENTS.md` hay hook, nên không đi vòng qua `improve-harness` ở điểm đó.
- **Session retrieval.** 100x không chặn Read hay Grep. Suy luận, chưa thử: judge `claude -p` chạy trong repo này sẽ nạp `.claude/settings.json`, nên search-worker gate sẽ chặn Grep và Glob của judge trên đường dẫn trong repo.
- **Host.** Chỉ Claude Code có lần chạy của tác giả. Codex, OpenCode chỉ "nạp được file". Antigravity chưa rõ thư mục, judge không có sandbox. Windows chưa được đo.
- **Tải ngữ cảnh.** 13 mô tả skill, 4.451 ký tự, khoảng 1,1k token, bằng khoảng 9% lượng đọc đầu phiên, hiện ở mọi host đọc `~/.agents/skills`. Mỗi lần chạy thêm 21 KB skill chính và tới 192 KB references.
- **Dữ liệu và chuỗi cung ứng.** Không analytics, tải về được ghim. Nhưng tám release trong 13 ngày, từng bị Snyk chấm Critical, và judge, ledger chạy lệnh với quyền của User.
- **Giấy phép và quản trị.** MIT, ổn. Một người duy trì, beta.

Kết luận từ các mục trên: Adopt không có chỗ đặt, vì Harness không có app cho dây chuyền chạy. Pilot tốn hàng giờ lượng dùng, cần cài CLI và Playwright, và vẫn không đo được tuyên bố chính. Phần đáng giá là hai luật ngắn, mượn được mà không cài gì.

## Kết luận

**Verdict: Borrow.** Không cài skill, plugin hay CLI của 100x. Lý do chính: tuyên bố "formally verified" chưa có kết quả đo nào được công bố, còn dây chuyền thì cần một app web, chạy hàng giờ, ghi link skill toàn cục, và commit, tag sau mỗi giai đoạn. Harness này là repo hướng dẫn, và #075, #074, `blast-radius`, `cross-review` đã phủ phần lớn mục tiêu của 100x.

Bước tiếp theo đề xuất là một yêu cầu `improve-harness` riêng. Nó thêm hai câu vào mục **Proof** của `docs-harness/harness-constraints/1120-work-shape-proof-completion.md` (#075), có ghi nguồn 100x (MIT) và pstack:

1. Một check mới chỉ được tính sau khi đã thấy nó fail một lần, trên code cũ hoặc trên một lỗi cài sẵn.
2. Khi báo kết quả của một check thuộc tính hoặc check hình thức, ghi rõ nó là exhaustive, bounded hay sampled, và trên model hoặc tập giá trị nào.

Hai mẫu nên ghi lại để phòng tránh khi đánh giá skill khác:

- Không để một skill tự commit, tag, tạo branch hay hẹn giờ chạy lại khi chưa có quyền rõ ràng của User (#009).
- Không chạy lệnh nằm trong file của một project được gửi đến (như `verify/ledger.tsv`) trước khi đọc nó.

Nếu sau này User muốn làm prototype web bằng 100x, cách an toàn là một Pilot riêng trên một bản clone trong `mock-sources/`, cài bằng `--project`, tắt `deploy.preview` và watchdog. Báo cáo này không đề xuất Pilot đó cho Harness.

Những điểm chưa xác định: chưa có kết quả bake-off nào; chưa xác minh được người đứng sau tài khoản và câu "former Cursor engineer"; chưa thử judge `claude -p` dưới search-worker gate; chưa kiểm tra `--project` có giữ 13 skill ngoài thư mục toàn cục hay không; chưa đo token thật mà Harness tốn mỗi phiên.
