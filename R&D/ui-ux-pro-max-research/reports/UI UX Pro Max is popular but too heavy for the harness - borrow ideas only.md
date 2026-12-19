# UI UX Pro Max nổi tiếng nhưng quá nặng cho harness, chỉ nên mượn ý tưởng

**UI UX Pro Max (`nextlevelbuilder/ui-ux-pro-max-skill`) là một bộ skill thiết kế UI/UX cho trợ lý lập trình AI.** Trước khi viết code giao diện, agent chạy `scripts/search.py`, một bộ tìm kiếm BM25 viết bằng Python. Bộ này tra các bảng CSV:
- 80 phong cách.
- 194 bảng màu.
- 74 cặp font.
- 25 loại biểu đồ.
- Hướng dẫn cho 23 stack.

Kết quả là một "design system": layout, phong cách, màu, font, chuyển động và danh sách anti-pattern.

Số liệu chính:
- Repo tạo ngày 2025-11-30. Đến 2026-11-28 có **155.342 sao**, 16.378 fork, chỉ 329 commit và 130 contributor.
- Giấy phép gốc là MIT. Phiên bản npm mới nhất là **2.15.0 (2026-08-13)**.
- Pipeline phát hành bị hỏng từ 2026-08-18 vì npm token hết hạn, nên 115 commit chưa lên npm.

Repo không chỉ có 1 skill. CLI `uipro init` cài **7 skill, 192 file, khoảng 4,7 MB** vào thư mục skill của host. Một số skill phụ gọi `npx shadcn` và API tạo ảnh bên ngoài.

Với repo harness này (416 file, 20 skill), bộ skill này sẽ:
- Gần như nhân đôi số file khi có bản sao trong `.claude/skills/`.
- Tranh trigger với `asset-design-systems` và `asset-design-systems-hallmark`.

Khuyến nghị: **Borrow: không cài. Chỉ mượn một số cơ chế cụ thể vào skill design hiện có, qua `improve-harness`.** Ví dụ: nhãn mức hỗ trợ RTL, ba "nút vặn" variance/motion/density, và vài quy tắc UX không phụ thuộc framework.

Nghiên cứu này được chạy bằng 3 worker `agy` (Gemini 4 Argon High) trong Herdr desktop app, mỗi worker một câu hỏi. Mọi con số được đọc ngày 2026-11-28, tại commit [`11ca2b3`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/11ca2b3), trừ khi ghi ngày khác. Ghi chú nghiên cứu nằm trong [research_notes/](../research_notes/UI%20UX%20Pro%20Max%20is%20popular%20but%20too%20heavy%20for%20the%20harness%20-%20borrow%20ideas%20only/).

## Một bộ tìm kiếm cục bộ trên CSV, không phải một skill đơn lẻ

Skill lõi `ui-ux-pro-max` chỉ dùng thư viện chuẩn của Python 3 và không gọi mạng ([SKILL.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/11ca2b3/.claude/skills/ui-ux-pro-max/SKILL.md)). Nó có thể xuất:
- Design system dạng ASCII, Markdown hoặc JSON.
- Token W3C DTCG hoặc CSS.
- Trang `preview.html`.
- Quy tắc riêng cho từng stack.

Cờ `--persist` ghi kết quả vào `design-system/<project-slug>/MASTER.md` trong project.

Đi kèm skill lõi là sáu skill phụ, lấy từ claudekit ([.claude/skills](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/11ca2b3/.claude/skills)): `banner-design`, `brand`, `design`, `design-system`, `slides` và `ui-styling`. Một số skill phụ có script đọc `.env`, gọi API tạo ảnh bên ngoài, hoặc chạy `npx shadcn` ([shadcn_add.py](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/11ca2b3/.claude/skills/ui-styling/scripts/shadcn_add.py)). Điều này trái với tuyên bố "không mạng, không cài" ở cấp skill lõi.

Repo có 757 file (khoảng 23 MB). Để tránh symlink hỏng trên Windows, repo giữ **ba bản sao vật lý** của `data/` và `scripts/`, đồng bộ bằng `cli/scripts/sync-assets.mjs` và kiểm tra trong CI.

### Context load khác nhau theo host

- Description của skill lõi dài 495 byte, khoảng 124 token. Description của cả 7 skill cộng lại là 2.678 byte, khoảng 669 token, và luôn được nạp.
- Khi skill chạy, thân `SKILL.md` tốn:
  - Khoảng 4,4k token ở bản plugin.
  - Khoảng 7,5k token ở bản do CLI tạo cho Antigravity, Cursor, OpenCode và 20 host khác.
  - **Khoảng 14,9k token ở bản cho Claude Code và Codex**, vì CLI chèn thêm `quick-reference.md` (333 dòng, có tiêu đề tiếng Trung) chỉ cho hai host này ([template.ts](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/11ca2b3/cli/src/utils/template.ts#L52-L78)).
- Không có hook nào chặn hay điều hướng lại Read, Grep hoặc các bước đọc đầu phiên.

## Cài một lệnh cho 25 host, nhưng ghi rất nhiều file

Có 5 đường cài:
- `uipro init`.
- `uipro init --legacy`.
- Plugin marketplace của Claude Code hoặc `.agents`.
- `gh skill install`.
- `stack/scripts/setup.sh`.

`uipro init` và plugin **không ghi `AGENTS.md`, `CLAUDE.md`, settings, hook hay `.mcp.json`** ([template.ts](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/11ca2b3/cli/src/utils/template.ts#L175-L208)). Đây là điểm tốt hơn nhiều công cụ khác. Nhưng một lệnh `uipro init --ai <host>` luôn cài cả 7 skill, tổng 192 file, kể cả 31 file test và fixture.

CLI hỗ trợ 25 host qua template JSON. Giữa các host có 5 điểm khác:
- Thư mục gốc. `antigravity`, `codex`, `openclaw` và `universal` dùng chung `.agents/skills/`.
- Có chèn `quick-reference.md` hay không.
- Có frontmatter YAML hay không.
- Có tách skill khỏi data hay không. Ví dụ `amazonq` để rule trong `.amazonq/rules/`.
- Gọi dưới dạng skill hay workflow. `kiro` và `roocode` chạy như `/ui-ux-pro-max`.

Hai điểm khác cần biết:
- File mẫu [`stack/.claude/settings.json`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/11ca2b3/stack/.claude/settings.json#L1-L15) đặt `"enableAllProjectMcpServers": true` cho mọi MCP server của project, ở phiên bản `@latest`.
- `cli/src/utils/extract.ts` gọi `powershell` hoặc `unzip` mà không chống Zip Slip.

## Sao rất nhiều, commit ít, phát hành đang hỏng

| Chỉ số | Giá trị | Nguồn |
| :--- | :--- | :--- |
| Sao / fork / watcher | 155.342 / 16.378 / 608 | [GitHub API](https://api.github.com/repos/nextlevelbuilder/ui-ux-pro-max-skill) |
| Commit / contributor | 329 / 130; hai maintainer chính (`viettranx`, `mrgoonie`) chiếm 31,3% | GitHub API |
| Issue và PR mở | 50 issue, 38 PR | GitHub API |
| Lượt tải npm | khoảng 1,12 triệu trong một năm (`ui-ux-pro-max-cli` cộng gói cũ `uipro-cli`) | [npm API](https://api.npmjs.org/downloads/point/last-year/ui-ux-pro-max-cli) |
| Phiên bản npm | 2.15.0 (2026-08-13); 115/329 commit sau mốc này chưa phát hành | [npm](https://registry.npmjs.org/ui-ux-pro-max-cli) |
| Kiểm thử | 21 module test Python lõi, 9 spec Playwright, 6 workflow GitHub Actions | clone tại `11ca2b3` |

Có 155k sao nhưng chỉ có 608 watcher và 329 commit. Tỷ lệ này cho thấy độ nổi tiếng đến từ việc lan truyền: 25 host được quảng cáo, README 9 ngôn ngữ, cộng đồng tiếng Trung và tiếng Việt khuếch đại. Nó không phản ánh chiều sâu kỹ thuật. Đây là suy luận của ghi chú nghiên cứu.

Một benchmark độc lập 100 trang landing (`hylarucoder/benchmark-skill-ui-ux-pro-max`, 325 sao) cho kết quả tích cực với trang mới làm từ đầu. Các issue thì ghi nhận lỗi khi áp lên website có sẵn, và lỗi mật độ trên dashboard dày.

### Giấy phép MIT, nhưng có lớp ngoại lệ

- Repo gốc và gói npm dùng MIT ([LICENSE](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/11ca2b3/LICENSE)).
- Skill phụ `ui-styling` dùng **Apache 2.0**.
- 52 file font `.ttf` dùng SIL OFL 1.1.
- Tarball `ui-ux-pro-max-cli@2.15.0` vẫn còn một dòng **CC-BY-NC-4.0** cũ trong README. Câu hỏi về dùng thương mại các skill phụ vẫn mở ở issue #544.

Repo là kênh dẫn khách của Next Level Builder, một tổ chức ở Việt Nam. Bản Premium ở [uupm.cc](https://www.uupm.cc/) hiện đang tạm dừng.

### Rủi ro an ninh

- `SECURITY.md` hướng người báo lỗi tới private vulnerability reporting, nhưng tính năng này đang tắt.
- `cli/package-lock.json` có 0 lỗ hổng OSV. `gallery/package-lock.json` có 10 gói dính 41 GHSA ([OSV](https://api.osv.dev/v1/querybatch)).
- Ngày 2026-11-28, [issue #614](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/614) báo **ít nhất 9 fork chứa malware**. Các fork này giả mạo một commit của repo gốc và thêm `.vscode/tasks.json` với `"runOn": "folderOpen"`, để chạy node khi người dùng mở thư mục. Repo gốc không bị ảnh hưởng. Bài học là luôn lấy từ `nextlevelbuilder/...`, không lấy từ fork.

## Repo harness: trùng mục đích, nặng gấp nhiều lần

Số đo cục bộ ngày 2026-11-28: repo có 416 file được theo dõi, gồm 330 Markdown, 40 `SKILL.md` (20 skill, mỗi skill có bản sao trong `.agents/skills/` và `.claude/skills/`; skill thứ 21 là `rnd`, chưa commit), 14 Python và 43 HTML. Harness chạy trên bốn host: Claude Code, Codex, OpenCode và Antigravity.

| Mục kiểm tra | Kết quả |
| :--- | :--- |
| Trùng chức năng | `asset-design-systems` (15 file, 124 KB) và `asset-design-systems-hallmark` (19 file, 224 KB) đã phủ phong cách, token và công thức CSS, có kiểm tra tương phản. Target thêm 194 hồ sơ theo loại sản phẩm, 34 mẫu landing, 25 gợi ý biểu đồ và quy tắc theo stack. Target rộng hơn, nhưng mỗi phong cách nông hơn. |
| Ghi vào repo | Cài đặt không ghi `AGENTS.md`, `CLAUDE.md` hay settings. Nhưng thêm 7 skill bằng CLI là đi vòng qua `improve-harness`. Có bản sao thì thành 384 file, khoảng 9,3 MB, gần gấp đôi repo. |
| Truy xuất đầu phiên | Không chặn hay điều hướng lại. |
| Bốn host | Cả bốn đều có template. Codex và Antigravity dùng chung `.agents/skills/`. Claude Code và Codex nhận bản nặng khoảng 14,9k token, các host khác khoảng 7,5k. |
| Context load | Description của 7 skill khoảng 669 token, luôn nạp. Cộng thêm 7 trigger tranh với 2 skill design hiện có. |
| Dữ liệu và chuỗi cung ứng | Skill lõi chạy cục bộ. Skill phụ gọi API ảnh và `npx shadcn`. Bản npm cũ hơn `main` 115 commit. Có fork malware. Trên Windows đã bỏ symlink, nhưng có 72 issue nhắc tới Windows. |
| Giấy phép | MIT, cộng Apache 2.0, OFL, và một dòng CC-BY-NC cũ chưa làm rõ. |

Vì vậy verdict là **Borrow**. Cài đặt không có lợi: thêm 192 file và 7 trigger cạnh tranh, để lấy một kho dữ liệu mà phần lớn trùng mục đích với hai skill có sẵn. Ba thứ đáng mượn, theo ghi chú `alternatives_and_fit.md`:
1. Nhãn `rtl_level` (`full`, `partial`, `caveats`) cho từng phong cách trong references của `asset-design-systems`.
2. Ba nút vặn `variance`, `motion` và `density`, cùng định dạng xuất token W3C DTCG, nếu User cần.
3. Một file tham chiếu nhỏ, chỉ đọc, chứa vài quy tắc UX không phụ thuộc framework từ `ux-guidelines.csv`, ví dụ xử lý IME composition hay giữ lỗi form. Cả ba đều được phép mượn theo MIT.

## Kết luận

UI UX Pro Max là ví dụ khác của khoảng cách giữa số sao và giá trị. 155k sao phản ánh nhu cầu thật về "design cho agent", nhưng repo có 329 commit, phát hành bị kẹt ba tháng, giấy phép có ngoại lệ, và một CLI cài cả bảy skill. Phần cốt lõi khá chắc: tra cứu cục bộ trên CSV, có kiểm thử dữ liệu. Phần này hợp với dự án làm nhiều trang mới từ đầu. Với harness, vốn đã có hai skill design có kiểm chứng, nó trùng nhiều hơn là bổ sung.

Bước tiếp theo đề xuất: nếu User muốn, chạy `improve-harness` cho một thay đổi nhỏ trong `asset-design-systems`: thêm nhãn RTL và vài quy tắc UX đã chọn, ghi nguồn là `11ca2b3`. Không cài `uipro`. Cần lưu ý thêm: bản cho Claude Code nặng hơn các host khác khoảng 7k token. Mẫu "tối ưu theo host" này là thứ harness nên đo khi xét bất kỳ skill nhiều host nào.
