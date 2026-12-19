# Superdesign là dịch vụ trả phí, chỉ thư viện prompt CC0 đáng mượn

**Superdesign (`superdesign.dev`, tổ chức GitHub `superdesigndev`) là một design agent chạy trên web: người dùng mô tả giao diện, agent sinh design trên canvas và xuất code.** Hệ sinh thái gồm ba phần:
- Một web app cần đăng nhập và credit.
- Skill `superdesign-skill`: MIT, khoảng 1,1k sao. Skill gọi CLI `@superdesign/cli` (MIT, 0.14.0, **46.711 lượt tải trong tháng tính đến 2026-11-27**).
- Thư viện prompt `superdesign.dev/library`. Repo `superdesign-prompts` là bản sao một phần của thư viện này: **140 trong 964 prompt, nội dung theo CC0**.

Extension VS Code cũ (`superdesign`, khoảng 7,7k sao) đã ghi "no longer actively maintained". Extension này dùng giấy phép AGPLv3 trộn với một giấy phép thương mại.

Với repo harness này:
- Skill là một lớp mỏng dẫn vào dịch vụ đóng. Nó gửi file nguồn, ảnh chụp màn hình và asset thương hiệu lên server của nhà cung cấp, và chạy CLI không ghim phiên bản (`npx --yes @superdesign/cli@latest`).
- Hai skill có sẵn là `asset-design-systems` và `asset-design-systems-hallmark` đã phủ phần "phong cách giao diện" một cách cục bộ và có kiểm tra độ tương phản.

Khuyến nghị: **Borrow: không cài web app, skill hay extension. Chỉ mượn một số mẫu tổ chức và vài spec CC0 từ thư viện prompt, qua `improve-harness` khi skill design thiếu loại trang đó.**

Mọi con số dưới đây được đọc ngày 2026-11-28, trừ khi ghi ngày khác. Ghi chú nghiên cứu nằm trong [research_notes/](../research_notes/Superdesign%20is%20a%20paid%20service%20-%20only%20its%20CC0%20prompt%20library%20is%20worth%20borrowing/).

## Sản phẩm đã chuyển từ extension cục bộ sang dịch vụ web có credit

Bản đầu (2025) là extension VS Code/Cursor. Extension chạy bằng API key của người dùng và lưu design trong `.superdesign/design_iterations` ([README extension](https://github.com/superdesigndev/superdesign/blob/49e2b9d/README.md)). Từ 2026, sản phẩm chính là web app ở [superdesign.dev](https://superdesign.dev/). Trang chủ, đọc bằng browser, có:
- Hai lối vào "For Human" và "For Agents".
- Các chức năng "Use Design System", "Recreate Screenshot", "Import from Site", "Generate Image / Video".
- Model mặc định hiển thị là "Gemini 3 Flash".
- Nút Login và Sign up.

Trang `/pricing` trả về "Page not found". Trang `/terms` và `/privacy` là SPA không đọc được qua fetch. Vì vậy **giá, gói miễn phí và điều khoản dữ liệu chưa xác định**.

Skill [`superdesign-skill`](https://github.com/superdesigndev/superdesign-skill) là cách agent dùng dịch vụ này. [SKILL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/SKILL.md) dài 157 dòng (16.689 byte, khoảng 4,2k token). Description dài 591 ký tự, khoảng 148 token, và luôn được nạp. Toàn bộ thư mục skill là 146 KB; riêng `references/SUPERDESIGN.md` đã 48,8 KB. Skill chạy `npx --yes @superdesign/cli@latest` và cần `superdesign login` trên browser. Mỗi lần generate tốn credit.

Theo [INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/INSTALL.md), có nhiều đường cài:
- `npx skills add`: nhận hơn 70 host.
- Plugin Claude Code.
- Manifest cho Cursor và Codex.

Hỗ trợ Antigravity chưa được xác nhận.

### Văn bản nhắm vào agent

INSTALL.md và lời nhắc "For Agents" trên site được viết như lệnh cho agent: cài, đăng nhập, chạy init, và "MUST finish by generating a first design" ([INSTALL.md](https://github.com/superdesigndev/superdesign-skill/blob/main/INSTALL.md)). Repo prompt cũng có [AGENTS.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/AGENTS.md). File này bảo agent chọn prompt theo `deslop_score`, rồi gợi ý cài skill. Nghiên cứu này ghi chúng lại là bằng chứng, và **không làm theo**. Một agent làm theo INSTALL.md sẽ cài gói npm, đăng nhập và tiêu credit mà User chưa duyệt.

## Skill ghi ít vào repo, nhưng gửi code lên server

Bản thân cài đặt skill không sửa `AGENTS.md`, `CLAUDE.md`, settings hay cấu hình MCP. Khi chạy, agent tạo:
- `.superdesign/init/` (6 file).
- `design-system.md`.
- `replica_html_template/`.
- `resume.json`.
- Một dòng trong `.gitignore`.

Theo [INIT.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/INIT.md) và [RESUME.md](https://github.com/superdesigndev/superdesign-skill/blob/f9f05cd/skills/superdesign/references/RESUME.md), skill không chặn hay điều hướng lại Read, Grep, hoặc các bước đọc đầu phiên.

Extension cũ thì khác. Lệnh "Initialize" của nó tạo hoặc nối thêm `.cursor/rules/design.mdc`, `CLAUDE.md` và `.windsurfrules` ([src/extension.ts](https://github.com/superdesigndev/superdesign/blob/49e2b9d/src/extension.ts)). Đây đúng là loại ghi đè mà harness chỉ cho phép qua `improve-harness`.

Rủi ro lớn nhất là dữ liệu:
- **Skill tải lên server của Superdesign** các file nguồn chọn qua `--context-file` (page, layout dùng chung, `globals.css`, `design-system.md`), ảnh chụp màn hình và asset thương hiệu như logo và font.
- Việc loại file bí mật và kiểm tra danh sách upload chỉ là lời dặn cho agent, không phải cơ chế kỹ thuật.
- CLI khai báo phụ thuộc `posthog-node` ([npm](https://registry.npmjs.org/@superdesign/cli/latest)), nhiều khả năng dùng cho telemetry. Nội dung telemetry không được công bố.
- Mã nguồn CLI nằm ở repo `superdesign-platform` và chưa được kiểm tra.

## Extension đã ngừng, skill chưa có kiểm thử, công ty rất nhỏ

| Thành phần | Số liệu | Nguồn |
| :--- | :--- | :--- |
| `superdesign` (extension) | 7,7k sao, 788 fork, 67 issue mở, 152 commit; commit cuối 2026-06-29 | [GitHub](https://github.com/superdesigndev/superdesign) |
| `superdesign-skill` | 1,1k sao, 89 fork, 140 commit; commit cuối 2026-08-21; không có CI, test hay SECURITY | [GitHub](https://github.com/superdesigndev/superdesign-skill) |
| `superdesign-prompts` | 89 sao, 34 PR mở, 49 commit; đồng bộ hằng tuần bằng CI cron | [GitHub](https://github.com/superdesigndev/superdesign-prompts) |
| `@superdesign/cli` | 0.14.0 (2026-08-31), 46 phiên bản, 46.711 lượt tải/tháng, 4 maintainer | [npm API](https://api.npmjs.org/downloads/point/last-month/@superdesign/cli) |
| Extension trên marketplace | VS Code 22.123 lượt cài (đã deprecated); Open VSX 13.147 lượt tải | [Marketplace](https://marketplace.visualstudio.com/items?itemName=iganbold.superdesign), [Open VSX](https://open-vsx.org/api/iganbold/superdesign) |

Các số sao, fork và commit được đọc từ trang web GitHub, vì GitHub API bị giới hạn tốc độ (HTTP 403) trong lúc nghiên cứu. Hai ghi chú cho số lượt tải extension khác nhau: một bên là số lượt cài, một bên là `downloadCount`. Hai số này chưa được đối chiếu.

Giấy phép:
- Skill và CLI dùng MIT.
- Repo prompt dùng MIT cho code và **CC0 1.0 cho nội dung prompt** ([LICENSE-DATA](https://github.com/superdesigndev/superdesign-prompts/blob/main/LICENSE-DATA)): dùng tự do, không cần ghi nguồn. Ảnh preview và font của bên thứ ba không thuộc phần CC0.
- Extension dùng AGPLv3 cho phần lớn file, cộng giấy phép thương mại "Enterprise" cho file có đánh dấu `/* @license Enterprise */`. Vì giấy phép trộn như vậy, GitHub báo `NOASSERTION`.

Một danh bạ bên thứ ba ghi công ty là Superdesign Dev Pty Ltd ở Sydney, 2 nhân viên, nhận 250k USD từ TinyFish Accelerator và Mango Capital ([everydev](https://www.everydev.ai/developers/superdesign)). Chưa có nguồn gốc xác nhận thông tin này, và không tìm thấy liên hệ với YC.

Đánh giá từ bên ngoài còn mỏng:
- Show HN ngày 2025-06-25 có 24 điểm và 8 bình luận ([HN](https://news.ycombinator.com/item?id=44376003)).
- Có một bài giới thiệu ([Geeky Gadgets](https://www.geeky-gadgets.com/superdesign-open-source-ai-design-agent/)).
- Không có đánh giá độc lập nào về chất lượng design.

## Thư viện prompt là phần có giá trị, và nó công khai

Trang [superdesign.dev/library](https://superdesign.dev/library) xem được mà không cần đăng nhập (đọc bằng browser):
- Nhóm: All, New, Style, Animation, UI Component, Landing Page, Presentations.
- Mỗi thẻ có số "remixes" và lượt xem, ví dụ "Red Noir Style" có 7,1k remix và 109k lượt xem.
- Mỗi item có nút "Use prompt". Nút này dẫn vào canvas và chưa được thử.

Repo [`superdesign-prompts`](https://github.com/superdesigndev/superdesign-prompts) là bản sao chỉ đọc của phần đầu thư viện:
- **140 prompt trong 18 nhóm**, chọn bằng điểm sử dụng `copyCount*2 + tryCount` từ 964 prompt ([DROPPED.md](https://github.com/superdesigndev/superdesign-prompts/blob/main/DROPPED.md)).
- Mỗi item là một spec JSON có ảnh preview, `deslop_score` và `visual_score` (0–10, "vision-scored", tự công bố).
- Model và thang chấm điểm không được công bố.
- Repo tự mâu thuẫn về con số: README ghi 140, AGENTS.md ghi 150, DROPPED.md nói mốc cắt 120.

So với skill design của harness:
- **Thư viện ở cấp trang**: hero, nav, grid, footer, có token màu và font cụ thể. Nhưng nó không có tỷ lệ tương phản, phương án dự phòng hay bước kiểm tra.
- **`asset-design-systems` ở cấp phong cách**, và mỗi phong cách đã kiểm tra tương phản.

Hai bên trùng tên ở các phong cách Brutalist, Glassmorphism, Claymorphism và Swiss.

## Repo harness: trùng phần lõi, không hợp phần dịch vụ

Số đo cục bộ ngày 2026-11-28: repo có 416 file được theo dõi, trong đó 330 Markdown, 40 `SKILL.md` (20 skill, mỗi skill có bản sao trong `.agents/skills/` và `.claude/skills/`), 14 Python và 43 HTML. Harness chạy trên bốn host: Claude Code, Codex, OpenCode và Antigravity.

| Mục kiểm tra | Kết quả |
| :--- | :--- |
| Trùng chức năng | `asset-design-systems` (15 file, 124 KB) và `asset-design-systems-hallmark` (19 file, 224 KB) đã phủ phong cách giao diện cục bộ. Superdesign thêm canvas, ảnh/video và trích design từ site, nhưng đều là dịch vụ trả phí. |
| Ghi vào repo | Skill: chỉ `.superdesign/` và `.gitignore`. Extension cũ: ghi `CLAUDE.md` và các file rules, nên đi vòng qua `improve-harness`. |
| Truy xuất đầu phiên | Không chặn hay điều hướng lại Read hay Grep. |
| Bốn host | Có manifest cho Claude Code và Codex; OpenCode qua `npx skills`; Antigravity chưa xác nhận. |
| Context load | Description khoảng 148 token luôn nạp. Thân skill khoảng 4,2k token khi chạy, cộng tới khoảng 36,6k token nếu đọc hết references. Nó cũng sẽ tranh trigger với hai skill design hiện có. |
| Dữ liệu và chuỗi cung ứng | Code và asset gửi lên server; CLI `@latest` không ghim phiên bản; có phụ thuộc telemetry; cần tài khoản và credit; chưa có thông tin về Windows. |
| Giấy phép | Skill và CLI MIT; nội dung prompt CC0; extension AGPL cộng thương mại; điều khoản web chưa đọc được. |

Verdict theo từng phần:
- **Web app và skill: Reject.** Lý do: phải đăng nhập và tiêu credit, phải gửi code ra ngoài, không ghim phiên bản, và không thêm năng lực cục bộ nào mà hai skill design chưa có.
- **Extension: Reject.** Lý do: đã ngừng phát triển, dùng AGPL, và tự ghi `CLAUDE.md`.
- **Thư viện prompt: Borrow.**
  - Mượn **cách phân loại theo loại trang** để chọn công thức cho một brief.
  - Mượn **cấu trúc prompt theo từng section**.
  - Mượn ý tưởng **chỉ số "de-slop"** làm thang đánh giá "không trông như AI sinh".
  - Mượn mẫu **"đọc index trước, nạp nội dung đầy đủ khi cần"**. Mẫu này giống progressive disclosure mà harness đang dùng.
  - Vài spec CC0 có thể được chuyển thành công thức trong references của skill design. Mỗi spec phải ghi slug nguồn và chạy lại script kiểm tra tương phản.

## Kết luận

Superdesign là một sản phẩm thương mại trẻ, đội ngũ rất nhỏ, đã chuyển từ extension mã nguồn mở sang dịch vụ web có credit. Phần mã nguồn mở còn lại là skill, và skill chủ yếu là kênh dẫn vào dịch vụ đó. Với harness, chi phí của nó lớn hơn lợi ích: phải gửi code ra ngoài, tiêu credit, và thêm một skill design thứ ba tranh trigger với hai skill đã có. Phần đáng giá là thư viện prompt dùng CC0: miễn phí, không ràng buộc, và cho thấy cách tổ chức design theo loại trang mà các skill design hiện tại chưa có.

Bước tiếp theo đề xuất: khi User cần một loại trang mà `asset-design-systems` chưa phủ, ví dụ landing page có animation, chạy `improve-harness`. Lần đó đọc 3 đến 5 prompt CC0 có `deslop_score` cao cho loại trang ấy, rút thành một file công thức, ghi nguồn và kiểm tra tương phản. Cần lưu ý: một công cụ bên thứ ba có tài liệu viết như lệnh cho agent ("Do EVERY step... automatically") là mẫu mà harness nên chủ động phòng vệ.
