# Caveman làm câu trả lời chat ngắn hơn nhưng tiết kiệm ít trong phiên agent: nên mượn luật, không cài

**Caveman (`JuliusBrussee/caveman`) là một bộ công cụ giảm token cho coding agent.** Lõi ban đầu là một skill giọng văn "nói như người hang động". Nay nó còn có proxy cục bộ nén những gì agent đọc, định tuyến model, Blocks, trình duyệt nén và một dịch vụ Cloud thương mại. Repo tạo ngày 2026-04-04, có **125.186 sao** và 7.349 fork, bản mới nhất **5.1.0** (2026-11-30), giấy phép **Apache-2.0** ([GitHub API](https://api.github.com/repos/JuliusBrussee/caveman), [releases](https://api.github.com/repos/JuliusBrussee/caveman/releases), đọc 2026-12-06). Một người viết 1.519 trên 2.078 commit. Tuyên bố chính: skill rút ngắn câu trả lời, proxy cắt 42,9% chi phí phiên Claude Code. Kiểm chứng độc lập của JetBrains chỉ thấy **output giảm 8,5%** trong việc agent thật. LemonCrow thấy tổng chi phí **+0,06%**. Harness này đã nạp khoảng 50 KB luật mỗi phiên và đã có persona STE-lite cùng gốc ASD-STE100 với Caveman. Khuyến nghị: **Borrow: không cài skill, plugin hay CLI; đưa ba luật mới của Caveman vào persona STE-lite qua `improve-harness`.**

Phạm vi: Caveman tại commit [`c1b12c1`](https://github.com/JuliusBrussee/caveman/tree/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4) (2026-12-04). Repo được clone vào thư mục scratch. Không cài và không chạy mã nào của nó. Ghi chú tiếng Anh nằm ở `research_notes/Caveman cuts chat prose but saves little in agent sessions - borrow its rules, do not install/`.

## Caveman nay là một nền tảng sáu phần, skill giọng văn chỉ là phần nhỏ nhất

Repo có 1.948 file. Phần lớn là `proxy/` (476), `packages/` (474) và `engine/` (299). Thư mục `skills/` chỉ có 63 file. README gọi sáu phần là "rocks": Say less, Read less, Auto, Blocks, Waste fixes, Browse ([README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md)). Cài CLI thì cả sáu phần bật cùng lúc.

Skill giọng văn là file [`skills/caveman/SKILL.md`](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/skills/caveman/SKILL.md), dài 4.678 byte. Nó có chín luật:

- Trả lời trước, lý do sau, bước tiếp theo cuối.
- Bỏ lời chào, rào đón, tóm tắt lại.
- Bỏ mạo từ được, nhưng không bao giờ bỏ "not", "never", "no", "only".
- Mỗi câu một ý. Skill viết rõ: "ASD-STE100 is the floor".
- Giữ nguyên code, lệnh, đường dẫn và thông báo lỗi.
- Khi chạy tool: một dòng mỗi giai đoạn, không nói chen giữa các lần gọi.
- Giữ ngôn ngữ của người dùng.

Skill còn có danh sách "khi nào phá luật": cảnh báo bảo mật, thao tác không đảo ngược, câu hỏi cho người dùng, và mọi thứ ghi ra file. Cuối cùng là một bước kiểm tra trước khi gửi: xoá câu mở đầu báo trước việc sẽ làm, xoá câu kết tóm tắt, kiểm tra lại mọi phủ định, đường dẫn và con số.

Proxy là phần khác hẳn. Ở chế độ mặc định, nó sửa mọi khối `tool_result`, kể cả kết quả lệnh Read của Claude Code. Nó chỉ giữ các dòng mà model nhỏ trim-2 chấm là liên quan đến câu hỏi hiện tại ([trim-2](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/technical/trim-2.md)). Bản gốc lưu trên đĩa. Agent có thể lấy lại bằng `caveman_retrieve`.

## Plugin và CLI ghi vào cấu hình toàn cục, và CLI gửi telemetry theo mặc định

Plugin Claude Code đăng ký bốn hook: `SessionStart`, `SubagentStart`, `UserPromptSubmit`, `SessionEnd` ([plugin.json](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/.claude-plugin/plugin.json)). Hook đầu tiên chèn skill thành ngữ cảnh ẩn mỗi phiên và sau mỗi lần compact. Hook thứ ba thêm một lời nhắc ở mỗi lượt. Plugin ghi file trạng thái vào `~/.claude/.caveman-*`. Nó còn nhắc Claude đề nghị cài `statusLine` khi máy chưa có ([hooks README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/src/hooks/README.md)).

CLI đi xa hơn nhiều:

- **Nó ghi `ANTHROPIC_BASE_URL` vào `~/.claude/settings.json`** để mọi request của Claude Code đi qua proxy ([INSTALL](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/INSTALL.md)).
- Khi proxy đang định tuyến, **Claude Code Remote Control không chạy được** ([agent-wrapping](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/technical/agent-wrapping.md)).
- Cờ `--with-init` và lệnh `caveman-blocks init` ghi luật vào `AGENTS.md` của repo.
- `/caveman-compress` viết lại các file bộ nhớ như `CLAUDE.md` và gửi file đó cho nhà cung cấp model.
- **Telemetry bật theo mặc định**, kèm địa chỉ IP ([SECURITY](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/SECURITY.md)).
- Tính năng Auto gửi câu hỏi mới nhất và ngữ cảnh đính kèm (ví dụ `CLAUDE.md`) lên Caveman Cloud. Gói Free có thể giữ dữ liệu này ([README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md), mục Privacy).

Riêng skill chạy cục bộ và không gửi gì ra ngoài. Đây là phần duy nhất không vướng quyền ghi.

Caveman hỗ trợ cả bốn host của Harness, nhưng mức độ khác nhau. Claude Code có plugin với hook. Codex có plugin và hook SessionStart. OpenCode nhận một khối luật cố định trong `AGENTS.md` toàn cục, nên "stop caveman" không tắt được ở subagent. Antigravity CLI có plugin; Antigravity IDE chỉ nhận skill, không tự bật.

## Dự án rất sôi động nhưng phụ thuộc một người và đổi phiên bản rất nhanh

- Tạo 2026-04-04, push gần nhất 2026-12-05.
- 2.078 commit, 117 người đóng góp. `JuliusBrussee` có 1.519 commit (khoảng 73%). Tài khoản `claude` có 196 commit ([contributors](https://api.github.com/repos/JuliusBrussee/caveman/contributors), 2026-12-06).
- **Bốn bản major trong mười một tuần**: v2.7.0 (2026-09-15), v3.0.0 (2026-09-30), v4.0.0 (2026-10-13), v5.0.0 (2026-11-29).
- Gói npm `@caveman-ai/cli` có 20 phiên bản và 90.703 lượt tải từ 2026-11-06 đến 2026-12-05 ([npm](https://api.npmjs.org/downloads/point/last-month/@caveman-ai/cli)).
- Không có security advisory công bố ([advisories](https://api.github.com/repos/JuliusBrussee/caveman/security-advisories)). Repo có workflow CodeQL, Scorecard và supply-chain.
- Lệnh cài trong README dùng `@latest`, `curl | bash` và `irm | iex`, tức là không ghim phiên bản.

### Giấy phép và quản trị

Toàn bộ repo dùng Apache-2.0 từ bản 3.0.0. Trước đó repo chia MIT và Business Source License 1.1 ([LICENSING](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/LICENSING.md)). Tên "Caveman" và logo là nhãn hiệu của tác giả. Caveman Cloud là phần mềm thương mại đóng. Apache-2.0 cho phép mượn ý tưởng và đoạn luật ngắn, miễn ghi nguồn.

## Con số tiết kiệm lớn là tự công bố; kiểm chứng độc lập cho thấy mức tiết kiệm nhỏ

| Nguồn | Thiết lập | Kết quả | Loại |
| :--- | :--- | :--- | :--- |
| Caveman ([README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md)) | 10 câu hỏi, opus-5-5, n=10, luật bản 3.1.0 | So với dòng "Answer concisely.", `/caveman` cắt thêm 3%; `/ultracave` 35% | Tự công bố |
| [JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/) (7/2026) | Claude Code, sonnet-5, 86 task SkillsBench, khoảng 240 lượt, ép bật skill | **Output -8,5%**; chất lượng không khác (p = 0,82); chi phí kỳ vọng khoảng -10%, nhưng tổng thực tế +11,6% vì một task ngoại lai | Độc lập |
| LemonCrow ([#727](https://github.com/JuliusBrussee/caveman/issues/727), 7/2026) | 300 lượt mỗi nhánh, opus-4-8 | Output giảm 41–48%; **tổng chi phí +0,06%**; ngữ cảnh cache ban đầu +52,2% | Độc lập |
| Adobe Research ([arXiv 2606.24083](https://arxiv.org/abs/2606.24083), 6/2026) | 8 model, 5 bộ câu hỏi trả lời ngắn | Nén output: chi phí giảm 1,4–2,4 lần. **Nén prompt của người dùng: chi phí tăng, độ chính xác giảm** | Độc lập; không test skill của repo |
| Caveman ([32-task report](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/benchmarks/trim2-bench/results/claude-REPORT.md)) | Proxy, sonnet-5-5, 1 lượt mỗi task | Input -16,3% (CI 5,1–26,6%); chi phí -42,9% | Tự công bố; chưa ai lặp lại |

JetBrains ghi chú rằng ép bật skill là trường hợp tốt nhất. Dùng bình thường thì tiết kiệm bằng hoặc ít hơn. Trang HONEST-NUMBERS của chính Caveman cũng thừa nhận ba điều ([HONEST-NUMBERS](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/HONEST-NUMBERS.md)):

- Skill không giảm input (0%).
- Chi phí input mà skill thêm vào "chưa đo".
- Không có tuyên bố nào về chất lượng.

Lý do chung: hoá đơn của một phiên agent chủ yếu là input và cache đọc lại. Một luật về giọng văn không chạm được vào phần đó. Các issue [#145](https://github.com/JuliusBrussee/caveman/issues/145), [#550](https://github.com/JuliusBrussee/caveman/issues/550) và [#506](https://github.com/JuliusBrussee/caveman/issues/506) ghi nhận người dùng bị lỗ ròng.

Có một điểm lệch giữa các nguồn của chính Caveman. Trang [docs](https://docs.caveman.so/caveman) ghi proxy giảm "33.2%" input token. README cùng ngày ghi 16,3% input và 42,9% chi phí, từ một bộ test khác.

### Các lựa chọn thay thế

- Một dòng "Answer concisely." hoặc persona STE-lite của Harness: lấy được phần lớn lợi ích mà không tốn thêm hook.
- [rtk-ai/rtk](https://api.github.com/repos/rtk-ai/rtk): proxy CLI một file Rust nén output lệnh dev, 88.940 sao, Apache-2.0. Tuyên bố 60–90% là tự công bố; báo cáo này không đánh giá nó.
- [microsoft/LLMLingua](https://api.github.com/repos/microsoft/LLMLingua): nén prompt, MIT. Kết quả Adobe cho thấy nén phía input có rủi ro.
- [wilpel/caveman-compression](https://api.github.com/repos/wilpel/caveman-compression): 1.134 sao, không có giấy phép, ngừng cập nhật từ 2025-12-03.

## Với Harness này, skill trùng persona sẵn có còn proxy phá luồng đọc bắt buộc

Số đo cục bộ ngày 2026-12-06, commit `27c092f`:

- 828 file được track; 664 file `.md`.
- 64 file `SKILL.md`: 32 trong `.agents/skills/`, 32 bản sao trong `.claude/skills/`.
- Bốn host có skill `utilizing-tools-*`: Claude Code, Codex, OpenCode, Antigravity.
- Các file nạp lúc bắt đầu một phiên Claude: khoảng 50.496 byte, tức khoảng 12,6k token (ước tính 4 byte mỗi token).
- `.claude/settings.json` chỉ có một hook `PreToolUse` (search-worker gate), không có `statusLine`.

Kết quả từng mục kiểm tra:

- **Trùng lặp.** `docs-harness/PERSONA.md` đã chọn "Plain / Controlled (STE-lite)", dựa trên ASD-STE100: tối đa 20–25 từ mỗi câu, thể chủ động, một thuật ngữ một nghĩa, không áp dụng cho file. Luật 5 của Caveman nói gần như y hệt. Ba điểm Caveman có thêm: bước kiểm tra trước khi gửi, luật một dòng trạng thái mỗi giai đoạn chạy tool, và danh sách rõ các lúc phải viết câu đầy đủ. Một điểm xung đột: Caveman cho phép câu cụt và bỏ mạo từ. STE-lite thì yêu cầu tách câu để giữ đủ mọi ý, vì User đọc bằng ngôn ngữ thứ hai.
- **Quyền ghi.** Plugin ghi `~/.claude/` và gợi ý sửa `statusLine`. CLI ghi `~/.claude/settings.json`. `--with-init`, `caveman-blocks init` ghi `AGENTS.md`. `/caveman-compress` viết lại `CLAUDE.md`. Các thao tác này đi vòng qua `improve-harness` và `writing-for-agents`, và cần quyền rõ ràng của User theo `#009`.
- **Session retrieval.** Skill và plugin không chặn Read hay Grep. **Proxy thì có sửa kết quả Read**: nó giữ các dòng hợp với câu hỏi đầu tiên. INDEX bắt buộc đọc đầy đủ INDEX, các constraint và PERSONA. Suy luận: dưới proxy, model có thể nhận các file luật bị cắt mà không biết.
- **Host.** Cả bốn host đều được hỗ trợ nhưng không đồng đều. OpenCode nhận luật cố định trong `AGENTS.md` toàn cục. Antigravity IDE chỉ nhận skill.
- **Tải ngữ cảnh.** Skill tốn khoảng 1.160 token (tự công bố), hoặc +1.532 token cache ban đầu mỗi lượt (LemonCrow đo, [#727](https://github.com/JuliusBrussee/caveman/issues/727): 879.808 lên 1.339.463 token trên 300 lượt). Thêm một lời nhắc mỗi lượt. Nếu cài cả bộ, có thể thêm tới 22 mô tả skill (4.004 ký tự). Mức này bằng khoảng 10% lượng luật Harness đang nạp, để đổi lấy khoảng 3% output so với persona tương đương.
- **Dữ liệu và chuỗi cung ứng.** Telemetry CLI bật sẵn. Auto gửi ngữ cảnh ra Cloud. Phiên bản đổi major bốn lần trong mười một tuần. Lệnh cài không ghim phiên bản. Proxy làm mất Remote Control.
- **Giấy phép và quản trị.** Apache-2.0, ổn. Một người duy trì chính. Tên là nhãn hiệu.

Kết luận từ các mục trên: Adopt hay Pilot đều tốn ngữ cảnh, quyền ghi toàn cục và rủi ro cho luồng đọc bắt buộc. Lợi ích đo độc lập thì nhỏ. Phần đáng giá là văn bản luật, và văn bản đó mượn được mà không cần cài gì.

## Kết luận

**Verdict: Borrow.** Không cài skill, plugin hay CLI của Caveman. Lý do chính: trong phiên agent, kiểm chứng độc lập chỉ thấy output giảm khoảng 8,5% và tổng chi phí gần như không đổi. Trong khi đó, Harness đã có persona STE-lite cùng gốc. Còn proxy, phần duy nhất đánh vào input, thì ghi cấu hình toàn cục, sửa kết quả Read của các file luật bắt buộc, tắt Remote Control và bật telemetry sẵn.

Bước tiếp theo đề xuất là một yêu cầu `improve-harness` riêng. Nó thêm ba luật ngắn vào mô tả lựa chọn "Plain / Controlled (STE-lite)" trong `docs-harness/PERSONA.md`, có ghi nguồn Caveman (Apache-2.0):

1. Kiểm tra trước khi gửi: xoá câu mở đầu báo trước việc sẽ làm; xoá câu kết tóm tắt hoặc mời giúp thêm; kiểm tra lại mọi phủ định, đường dẫn và con số.
2. Khi chạy tool: một dòng khi bắt đầu, một dòng mỗi lần đổi giai đoạn, một dòng kết quả.
3. Viết câu đầy đủ khi cảnh báo bảo mật, trước thao tác không đảo ngược, và khi hỏi lại User.

Hai mẫu nên ghi lại để phòng tránh:

- Không bao giờ nén prompt hay `docs/raw-requirements/` của User. Kết quả Adobe cho thấy nén phía input làm câu trả lời kém đi.
- Không đặt proxy nào cắt `tool_result` dưới các lần đọc luật bắt buộc lúc đầu phiên.

Nếu User muốn giảm chi phí thật, đòn bẩy lớn hơn là giảm khoảng 50 KB luật nạp mỗi phiên. Đó là mục tiêu riêng của Harness, không phải việc của Caveman.

Những điểm chưa xác định: chưa có kiểm chứng độc lập cho skill bản 5.x và cho proxy; chưa đọc mã Go để biết Read file Markdown bị trim-2 xếp loại nào; chưa đo token thật mà Harness tốn mỗi phiên.
