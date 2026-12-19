# Taste Skill là bộ kit dựng website nặng: nên học ý tưởng, không nên cài vào harness

**Taste Skill (`Leonxlnx/taste-skill`) là một Agent Skill tên `design-taste-frontend`, giúp agent dựng hoặc làm lại website công ty, rồi kiểm tra trang trong Chrome headless trước khi bàn giao.** Repo tạo ngày 2026-02-19. Ngày 2026-12-06 repo có **126.261 sao**, 8.576 fork, giấy phép **MIT**, và gần như chỉ một người duy trì (Leonxlnx viết 280 trên khoảng 326 đóng góp) ([GitHub API](https://api.github.com/repos/Leonxlnx/taste-skill); [contributors](https://api.github.com/repos/Leonxlnx/taste-skill/contributors?anon=1)). Bản đọc là commit `952435f` trên `main`, skill bản 2.5.1. Tuyên bố chính là trang "đạt mức figma.com và x.ai". Đây là tuyên bố tự báo cáo: không tìm thấy đánh giá độc lập nào về chất lượng đầu ra ([README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md); [Tessl evals](https://tessl.io/registry/skills/github/Leonxlnx/taste-skill/design-taste-frontend/evals)). Repo harness này có **828 file được theo dõi, 664 file Markdown, không có dự án website hay Node nào**. Repo đã có ba skill phong cách thiết kế. Khuyến nghị: **Borrow: không cài Taste Skill vào harness; đưa ba mẫu có tên của nó vào các skill `asset-design-systems*` qua `improve-harness`.**

## Nó là cả một bộ kit dựng website, không phải bộ quy tắc phong cách

Taste Skill có một `SKILL.md` dài 381 dòng (30.968 ký tự). Skill kèm 22 file tham chiếu, 12 script Node và khoảng 1.600 file tài nguyên ([SKILL.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)). Thư mục skill nặng **36,7 MB**; riêng ảnh chiếm 12,1 MB (đếm cục bộ trên bản clone, 2026-12-06). Agent phân loại doanh nghiệp thành sáu loại: `software`, `gaming`, `tech`, `product`, `service`, `place`. Loại doanh nghiệp quyết định bố cục trang. Hiệu ứng shader và cảnh cuộn chỉ dành cho trang công nghệ.

Skill có nguyên tắc **"Deal, never choose by taste"**. Các script `start.mjs`, `deal.mjs` và `moments.mjs` chọn ngẫu nhiên bảng màu, cặp font, kiểu hero và hiệu ứng từ thư viện. Mỗi lần chọn được ghi vào file lịch sử `.taste-skill/*.json`, để các trang không giống nhau. Chín "house rules" thắng mọi quy tắc khác: không chú thích dưới ảnh, mỗi section đúng một màn hình, hai lề bằng nhau, ảnh thật, icon thật. Danh sách "Never" cấm màu tím hoặc oải hương, cấm fade-in khi cuộn, cấm đánh giá bịa ([SKILL.md, mục 6](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)).

Các script `consistency.mjs`, `check.mjs`, `perf.mjs`, `shoot.mjs` và `copy-lint.mjs` mở trang trong Chrome headless ở nhiều độ rộng. Mỗi quy tắc có tên và cho kết quả PASS, WARN hoặc FAIL. `gate.mjs` giữ agent chưa được kết thúc khi còn FAIL sửa được, tối đa ba vòng ([README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md)). Giá trị của skill nằm ở việc dựng cả một website. Repo này không có việc đó.

## Cài vào là có thêm một Stop hook, và skill ghi nhiều file vào dự án

Có bốn cách cài: `npx skills add`, plugin Claude Code, plugin Codex, hoặc `install.sh` (tạo symlink, hoặc junction trên Windows) ([README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md); [install.sh](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/install.sh)). Điểm quan trọng nhất với harness là phần frontmatter của `SKILL.md`. **Frontmatter khai báo một hook `Stop`** chạy `node gate.mjs --hook claude`, timeout 600 giây ([SKILL.md dòng 14-19](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md)). Theo chính tài liệu của skill, Claude Code bật hook này "once the skill is invoked" ([gate.md](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/references/gate.md)). Hook này không đi qua `improve-harness`, và User không duyệt một thay đổi settings nào.

Khi không có build nào (`.taste-skill/build.json`), hook thoát ngay. Ngoại lệ: hook chặn một lần nếu có trang tasteskill chưa được "arm". Khi có build, hook trả `{"decision":"block"}` cho đến khi trang qua kiểm tra. Một sổ ghi giới hạn số lần chặn (số vòng + 4 cho mỗi build, hoặc 30 lần trong 6 giờ), để hook không giữ agent mãi ([gate.mjs](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/scripts/gate.mjs)). Trong một build, skill ghi thư mục `.taste-skill/`, profile Chrome, ảnh chụp, `share.jpg` và một bản sao của kit vào dự án. Skill không ghi `AGENTS.md`, `CLAUDE.md` hay file quy tắc.

Khi chạy, skill cần Node 22+, Chrome, Edge hoặc Chromium, và tùy chọn ffmpeg. Các script gọi Google Fonts, jsDelivr, Wikimedia và picsum (grep URL trong `scripts/*.mjs` tại `952435f`). Issue [#211](https://github.com/Leonxlnx/taste-skill/issues/211) (đang mở) cho biết README nói thiếu về truy cập mạng trong lúc Stop hook chạy.

## Phổ biến nhưng non: một người duy trì, phát hành dồn dập, lỗi bảo mật chưa phát hành bản sửa

Repo có 9 bản phát hành từ v2.0.0 (2026-10-13) đến v2.5.1 (2026-11-07) ([releases API](https://api.github.com/repos/Leonxlnx/taste-skill/releases)). Bản 2.5.0 dời 11 skill cũ sang hai repo khác, gộp một skill và bỏ một skill. Issue [#193](https://github.com/Leonxlnx/taste-skill/issues/193) báo 2.5.0 xóa một file mà skill khác còn dẫn tới. CI chỉ kiểm tra frontmatter, mã hóa UTF-8 và cú pháp script (`node --check`). CI không chạy các bộ kiểm tra trang ([check-skills.yml](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/.github/workflows/check-skills.yml)). README có vị trí tài trợ trả phí và một link affiliate Kimi.

Về bảo mật, issue [#202](https://github.com/Leonxlnx/taste-skill/issues/202) (mở 2026-11-11) báo hai lỗi. Thứ nhất, server cục bộ phục vụ được file ngoài thư mục gốc qua symlink. Thứ hai, Chrome headless mở cổng debug không xác thực (`--remote-debugging-port=0`). Bản clone xác nhận cờ này ở `shoot.mjs` dòng 321. Ngày 2026-12-04, người duy trì trả lời rằng bản sửa nằm trên nhánh `v2.5.4`. **Ngày 2026-12-06, nhánh đó chưa vào `main`**: nhánh đi trước 68 commit và đi sau 7 commit ([compare API](https://api.github.com/repos/Leonxlnx/taste-skill/compare/main...cd3c24f)). Cách cài mặc định lấy `main` không ghim phiên bản; mục Codex marketplace ghi `"ref": "main"`.

### Kiểm định của registry không đồng nhất

Gen Agent Trust Hub chấm một commit cũ là **Fail, CRITICAL** (phân tích ngày 2026-11-02). Lý do gồm tải ngoài, chạy lệnh, bề mặt prompt injection gián tiếp, và file `library/sites.json` có hai URL bị đưa vào danh sách đen ([audit](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend/security/agent-trust-hub)). Người duy trì cho biết file đó đã bị xóa ở 2.5.0. Issue [#233](https://github.com/Leonxlnx/taste-skill/issues/233) đóng ngày 2026-12-03. Bản clone tại `952435f` không còn file đó. Snyk ghi "Warn" ([skills.sh](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend)). Tessl ghi "Failed to scan" cho `952435f` ([Tessl](https://tessl.io/registry/skills/github/Leonxlnx/taste-skill/design-taste-frontend/security)).

## Tuyên bố chất lượng chưa được kiểm chứng; ý tưởng riêng là cổng kiểm tra trước khi bàn giao

Bằng chứng chất lượng duy nhất là bốn ảnh chụp từ "earlier v2 runs" và một video ra mắt. Cả hai đều do tác giả chọn ([README](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/README.md)). Trang chủ chỉ có một demo từ "3 FAIL, 2 WARN" xuống "0 FAIL" ([tasteskill.dev](https://www.tasteskill.dev/)). Tìm kiếm web ngày 2026-12-06 chỉ ra các trang registry và thư mục liệt kê skill. Không có trang nào tự chạy thử skill ([Enterprise DNA](https://enterprisedna.co/directories/skills/design-taste-frontend)). Con số 870,2K lượt cài trên skills.sh do registry tự báo cáo. 126k sao đo mức chú ý, không đo chất lượng.

Các lựa chọn gần nhất:

| Lựa chọn | Dạng | Số liệu (2026-12-06) | Liên quan tới harness |
| :--- | :--- | :--- | :--- |
| Taste Skill | Bộ kit dựng website + checker + Stop hook | 126.261 sao, MIT, 36,7 MB | Không có website để dựng |
| `anthropics/skills` `frontend-design` | Skill nguyên tắc, 71 dòng, 9.390 byte | Repo 204.995 sao | Từng có trong phiên Desktop 2026-11-15, không có ngày 2026-11-23 |
| `nextlevelbuilder/ui-ux-pro-max-skill` | Danh mục 80 phong cách | 159.727 sao, MIT | Đã Borrow thành `asset-design-systems-uiux-promax` (#109) |
| `pbakaus/impeccable` | Skill thiết kế | 122.825 sao, Apache-2.0 | Chưa nghiên cứu |

Nguồn: [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), [API anthropics/skills](https://api.github.com/repos/anthropics/skills), [API ui-ux-pro-max](https://api.github.com/repos/nextlevelbuilder/ui-ux-pro-max-skill), [API impeccable](https://api.github.com/repos/pbakaus/impeccable), [docs/tools/claude/README.md](../../../docs/tools/claude/README.md). Không lựa chọn nào khác có checker trình duyệt với Stop hook chặn. Đó là phần riêng của Taste Skill.

## Repo harness này: không có việc cho bộ kit, nhưng có chỗ cho ba mẫu

Số đo cục bộ ngày 2026-12-06, tại `main` `27c092f`, do worker tìm kiếm Code Mode thực hiện:

- **Kích thước:** 828 file được theo dõi: md 664, html 46, yaml 42, py 35. Không có `package.json`, `.js`, `.ts`, `.css` hay cấu hình framework nào được theo dõi.
- **Skill:** 32 `SKILL.md` trong `.agents/skills`, giống hệt 32 file trong `.claude/skills`.
- **Hook:** `.claude/settings.json` chỉ có một hook `PreToolUse` (cổng tìm kiếm), không có Stop hook.
- **Lịch sử cài:** record #093 ghi Taste Skill là "user skill `taste-skill` new" trong phiên Desktop 2026-11-23 ([1123-claude-catalog-refresh.md](../../../harness-improvements/1123-claude-catalog-refresh.md)). Ngày 2026-12-06, `~/.claude/skills/` không còn thư mục đó. Lý do gỡ không được ghi lại.

Kiểm tra độ phù hợp:

- **Trùng lặp:** `asset-design-systems` (117 dòng), `asset-design-systems-hallmark` (121 dòng) và `asset-design-systems-uiux-promax` (52 dòng) đã giữ việc "phong cách cho trang HTML, artifact hoặc UI" ([asset-design-systems](../../../.agents/skills/asset-design-systems/SKILL.md)). Mô tả của Taste Skill kích hoạt mỗi khi agent dựng, thiết kế, làm lại hay review một landing page. Hai mô tả sẽ tranh nhau. Quy tắc cũng xung đột: Taste Skill cấm màu tím, còn theme Hallmark `lumen` là "violet-black night console" ([hallmark SKILL.md dòng 24](../../../.agents/skills/asset-design-systems-hallmark/SKILL.md)).
- **Bề mặt ghi:** Stop hook trong frontmatter bật khi skill được gọi, không qua `improve-harness`. Codex và Antigravity cần sửa tay `.codex/hooks.json` hoặc `.agents/hooks.json`. Mọi thay đổi như vậy cần quyền của User theo [#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).
- **Truy xuất đầu phiên:** không có hook `PreToolUse`. Skill không chặn Read, Grep hay các bước đọc bắt buộc đầu phiên. Stop hook chỉ chặn việc kết thúc lượt khi có build `.taste-skill`.
- **Độ phủ host:** Claude Code tự bật hook. Codex và Antigravity phải thêm hook bằng tay. OpenCode chỉ được nhắc trên trang chủ, repo không có file nào cho nó. claude.ai lỗi khi tải lên vì thư mục vượt 30 MB ([#244](https://github.com/Leonxlnx/taste-skill/issues/244)).
- **Tải ngữ cảnh** (ước tính, khoảng 4 ký tự mỗi token): mô tả 970 ký tự, khoảng 240 token mỗi phiên. Thân `SKILL.md` khoảng 7,7k token khi gọi. Năm file tham chiếu bắt buộc đọc trước trang đầu tiên (121.767 byte) thêm khoảng 30k token.
- **Dữ liệu và chuỗi cung ứng:** cài từ `main` không ghim. Bản sửa #202 chưa phát hành. Skill gọi mạng tới font, icon và ảnh. Skill cần Node 22 và Chrome; repo này không có Node.
- **Giấy phép và quản trị:** MIT, dễ học ý tưởng. Một người duy trì, có tài trợ trả phí.

Ba mẫu đáng học, theo thứ tự giá trị:

1. **Cổng kiểm tra có giới hạn trước khi bàn giao.** Mở trang đã dựng trong trình duyệt, liệt kê FAIL có tên quy tắc, giới hạn số vòng, và có sổ ghi để không giữ agent mãi. Các skill phong cách đã có `preview.py` và `contrast.py`. Có thể thêm một bước kiểm tra trang dựng xong, dưới dạng bước trong skill, không phải hook.
2. **Danh sách dấu hiệu "trang do AI làm".** Ví dụ: chú thích dưới ảnh, fade-in mỗi section, đánh giá bịa, logo vẽ giả. Danh sách này thành guardrail trong file tham chiếu của các skill phong cách. Bỏ quy tắc "cấm tím", vì quy tắc đó xung đột với Hallmark.
3. **Chọn ngẫu nhiên có lịch sử.** Khi User không nêu phong cách, chọn từ danh sách và ghi lịch sử, để các trang liên tiếp không giống nhau.

## Kết luận

Kết luận: **Borrow.** Lý do chính: Taste Skill là bộ kit 36,7 MB để dựng website công ty. Repo này không có website để dựng. Skill còn thêm một Stop hook ngoài `improve-harness`, chạy code từ `main` không ghim, và bản sửa lỗi bảo mật #202 chưa được phát hành. Phần có giá trị là cách làm, không phải bộ kit.

Bước tiếp theo đề xuất: một yêu cầu riêng qua `improve-harness` để thêm mẫu 1 và 2 vào `asset-design-systems` và `asset-design-systems-hallmark`. Phạm vi: một bước "kiểm tra trang trước khi bàn giao" có giới hạn vòng, và một danh sách dấu hiệu chung trong file tham chiếu. Không thêm hook, không cài Node. Mẫu 3 có thể làm sau, nếu User muốn menu tự chọn.

Nếu User cần dựng một website công ty thật ở repo khác, có thể cài Taste Skill ở cấp dự án đó. Khi đó nên ghim một tag đã phát hành chứa bản sửa #202 (từ v2.5.4 trở đi). Đó là quyết định ngoài harness này.

Điều cần đề phòng: skill có hook trong frontmatter bật ngay khi được gọi. Trước khi cài bất kỳ skill nào từ ngoài, nên đọc khóa `hooks:` trong frontmatter của nó.

Ghi chú nghiên cứu (tiếng Anh): [product-and-architecture](../research_notes/Taste%20Skill%20is%20a%20heavy%20website%20kit%20to%20borrow%20from,%20not%20to%20install%20in%20the%20harness/product-and-architecture.md), [maturity-license-and-risk](../research_notes/Taste%20Skill%20is%20a%20heavy%20website%20kit%20to%20borrow%20from,%20not%20to%20install%20in%20the%20harness/maturity-license-and-risk.md), [claims-and-independent-evidence](../research_notes/Taste%20Skill%20is%20a%20heavy%20website%20kit%20to%20borrow%20from,%20not%20to%20install%20in%20the%20harness/claims-and-independent-evidence.md), [alternatives-and-fit](../research_notes/Taste%20Skill%20is%20a%20heavy%20website%20kit%20to%20borrow%20from,%20not%20to%20install%20in%20the%20harness/alternatives-and-fit.md).

Chưa xác định được: chất lượng thực của trang dựng ra (`rnd` không chạy code của target); khi nào Claude Code tắt hook trong frontmatter của skill (trang tài liệu đã đọc không nói); nội dung bản sửa `v2.5.4` (chưa đọc từng dòng); lý do User gỡ skill sau ngày 2026-11-23. Kiểm tra link ngày 2026-12-06: mọi link cục bộ đều tồn tại; 31 trên 33 link web (không tính GitHub API) trả mã 200. Hai trang trả lỗi với `curl`: `mcpservers.org` (403) và `skills.sh` (hết thời gian chờ). Trang `skills.sh` đã được đọc bình thường qua công cụ fetch cùng ngày.
