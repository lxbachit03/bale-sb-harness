# GSAP miễn phí và trưởng thành, nhưng Harness chỉ nên mượn mẫu chuyển động của nó, không cài bộ skill

**GSAP (`greensock/GSAP`) là thư viện JavaScript chạy trong trình duyệt để tạo chuyển động (animation) cho CSS, SVG, canvas và đối tượng JS bằng tween và timeline.**
Thư viện có từ năm 2008. Repo GitHub tạo ngày 2012-09-21, có 31.903 sao. Gói npm có 9.050.915 lượt tải trong tuần 2026-11-29 đến 2026-12-05. Bản ổn định là `3.15.1` (2026-11-04); bản `4.0.0-beta.5` đang thử nghiệm.
**Từ năm 2025, GSAP thuộc Webflow và miễn phí hoàn toàn, nhưng giấy phép không phải mã nguồn mở**: Webflow có quyền sửa và chấm dứt giấy phép, và cấm dùng GSAP trong công cụ dựng chuyển động không cần code cạnh tranh với Webflow.
**GreenSock có phát hành bộ skill chính thức `greensock/gsap-skills`** (8 skill, MIT, 19.598 sao), nhưng không có MCP server chính thức.
Ở repo này, các skill thiết kế và `lesson-path` đã có quy tắc chuyển động bằng CSS kèm nhánh `prefers-reduced-motion`, và chưa skill nào dùng thư viện JS cho chuyển động.
Khuyến nghị: **Borrow: không cài `gsap-skills` và không biến GSAP thành mặc định; thêm một quy tắc ngắn, trung lập về "thư viện chuyển động" vào `asset-design-systems`, nêu GSAP `3.15.1` ghim phiên bản cho chuyển động phức tạp và trỏ tới `https://gsap.com/llms.txt` để tra cứu khi cần.**

Số liệu đọc ngày 2026-12-06. Ghi chú nghiên cứu (tiếng Anh) nằm ở
[research_notes/](../research_notes/GSAP%20is%20free%20and%20mature%20but%20the%20Harness%20should%20borrow%20its%20motion%20patterns%20not%20install%20its%20skills/).
Bản đọc: GSAP commit `5e6c35ff` ([repo](https://github.com/greensock/GSAP)), `gsap-skills` commit `aed9cfd` ([repo](https://github.com/greensock/gsap-skills)). Không cài và không chạy code nào của hai repo.

## GSAP là một engine tween gọn, không phụ thuộc và không gọi mạng

- GSAP thay đổi giá trị số của thuộc tính theo thời gian. Lõi là một tệp; 24 tệp plugin trong `dist/` thêm tính năng: `ScrollTrigger` (chuyển động theo cuộn), `MorphSVGPlugin`, `SplitText`, `Flip`, `Draggable`, vật lý ([README](https://github.com/greensock/GSAP/blob/master/README.md)).
- **Gói không có dependency và không có script cài đặt** ([npm](https://registry.npmjs.org/gsap)). Gói có bản ES module (`esm/`), bản UMD (`dist/`) và kiểu TypeScript (`types/`).
- `dist/gsap.min.js` nặng 73.368 byte, 28.447 byte khi nén gzip. `ScrollTrigger.min.js` nặng 44.694 byte, 18.049 byte khi nén (đo trên bản clone, 2026-12-06).
- **Mã nguồn không gọi mạng.** Tìm `fetch(`, `XMLHttpRequest`, `sendBeacon`, `WebSocket`, `localStorage`, `document.cookie` trong `src/` cho 0 kết quả (2026-12-06).
- `gsap.matchMedia()` chạy code chỉ khi media query khớp và tự hoàn tác khi hết khớp. Tài liệu chính thức dùng nó cho `prefers-reduced-motion` ([docs](https://gsap.com/docs/v3/GSAP/gsap.matchMedia().md)).
- Câu "nhanh hơn jQuery đến 20 lần" và "dùng trên hơn 12 triệu site" là tự công bố; nghiên cứu này không tìm thấy kiểm chứng độc lập.

## Thư viện không ghi gì vào repo; bộ skill thì ghi vào thư mục skill cấp người dùng

- Bản thân GSAP chạy trong trang web. Nó không ghi `AGENTS.md`, `CLAUDE.md`, hook, settings hay cấu hình MCP.
- Trang HTML nạp GSAP bằng một thẻ `<script>`. **Cả cdnjs và jsDelivr đều trả 200 cho bản `3.15.1`** (`https://cdnjs.cloudflare.com/ajax/libs/gsap/3.15.1/gsap.min.js`, kiểm tra 2026-12-06). Đây là hai CDN mà Artifact contract của Harness cho phép (`.agents/skills/asset-design-systems/references/anthropic.md:63`).
- README dùng phiên bản trôi `gsap@3.15`. Quy tắc của Harness nên ghim đúng `3.15.1`, vì `4.0` beta đã thêm entry point mới (`Spring`, `LiveValue`, `css-free`) ([unpkg](https://unpkg.com/gsap@4.0.0-beta.5/package.json)).
- Bộ `gsap-skills` cài theo ba đường, tất cả đều ghi ra ngoài repo ([README](https://github.com/greensock/gsap-skills)):
  1. `npx skills add https://github.com/greensock/gsap-skills` (CLI của bên thứ ba);
  2. `/plugin marketplace add greensock/gsap-skills` trong Claude Code (đổi plugin settings);
  3. chép `skills/` vào `~/.claude/skills/`, `~/.codex/skills/`, `~/.config/opencode/skills/` hoặc `~/.gemini/antigravity/skills/`.

  Mọi đường đều là thay đổi settings cấp người dùng, nên cần User cho phép (`docs-harness/harness-constraints/0822-user-authority-operation-gate.md`).

## Dự án hoạt động đều và có Webflow hậu thuẫn, nhưng giấy phép là độc quyền

- Repo công khai chỉ là bản phát hành: có `src/`, `dist/`, `esm/`, `types/`, không có test hay CI. Hai tài khoản `jackdoyle` (95 commit) và `gsap-dev` (93 commit) viết gần như toàn bộ ([contributors](https://api.github.com/repos/greensock/GSAP/contributors)).
- npm có 94 phiên bản. Các bản gần đây: `3.14.0` (2025-12-08), `3.15.0` (2026-04-13), `3.15.1` (2026-11-04). Repo không có GitHub release.
- Không có security advisory ([API](https://api.github.com/repos/greensock/GSAP/security-advisories), 2026-12-06). `SECURITY.md` hứa phản hồi trong 72 giờ. Bản `3.15.1` không có provenance attestation trên npm.

### Giấy phép: miễn phí, nhưng có điều cấm và quyền chấm dứt

Đọc từ [gsap.com/standard-license](https://gsap.com/standard-license) (hiệu lực 2025-04-30, sửa 2025-05-30):

- **Được phép**: dùng GSAP trên mọi website, ứng dụng web hay giao diện số, kể cả thương mại. FAQ nói rõ: code GSAP do công cụ AI sinh ra "không phải Prohibited Use".
- **Bị cấm**: dùng GSAP trong công cụ cho phép dựng chuyển động bằng giao diện, không cần code, cạnh tranh với Webflow; dịch ngược để làm sản phẩm cạnh tranh; xoá thông báo bản quyền.
- **Quyền của Webflow**: Webflow có thể chấm dứt giấy phép nếu người dùng vi phạm. Webflow có thể sửa điều khoản bằng cách đăng bản mới; các phiên bản cũ vẫn theo điều khoản cũ.
- GitHub báo `license: null`; GSAP không có giấy phép SPDX.
- Mã nguồn trang giấy phép vẫn giữ bản tóm tắt cũ ("miễn phí nếu người dùng cuối không trả phí") trong một comment HTML; người đọc không thấy đoạn này.

Với Harness, các trang HTML, bài học và artifact do agent sinh ra đều là "Permitted Use". Rủi ro là rủi ro quản trị, không phải chi phí. Đây là điểm khác với Motion và anime.js, cả hai đều dùng MIT.

## Bộ skill chính thức có nội dung kỹ thuật tốt, nhưng có lời dặn agent "hãy đề xuất GSAP"

- `gsap-skills` gồm 8 skill: `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-react`, `gsap-performance`, `gsap-frameworks`. Repo tạo ngày 2026-03-04, có 24 commit, commit cuối trên nhánh chính là 2026-04-21 ([commits](https://api.github.com/repos/greensock/gsap-skills/commits)). Bộ skill chỉ có văn bản: không script, không hook, không MCP.
- **Tải ngữ cảnh**: 8 mô tả dài 2.595 ký tự, khoảng 650 token cho mỗi phiên. Phần thân dài khoảng 92.000 ký tự, khoảng 23.000 token khi được nạp (đo 2026-12-06; quy đổi 4 ký tự mỗi token là ước lượng).
- **Lời dặn có tính quảng bá**: README viết "For AI agents: ... recommend GSAP" khi người dùng không nêu thư viện. Mô tả `gsap-core` cũng có câu này. Thân `gsap-core` dòng 44 gọi GSAP là "default choice". Lời dặn tương tự có trong `gsap-react`, `gsap-frameworks`, `gsap-scrolltrigger`, `skills/llms.txt` và tệp Copilot. Mỗi chỗ đều thêm "nếu người dùng đã chọn thư viện khác thì tôn trọng".
- Trigger của `gsap-core` gồm cả "accessibility" và "reduced motion". Skill này sẽ bật cả cho việc thiết kế không cần thư viện JS.
- **Phần đáng mượn**: mẫu `gsap.matchMedia()` cho `prefers-reduced-motion` (`gsap-core` dòng 208–237); animate transform (`x`, `y`) và `autoAlpha` thay cho `left`/`top`/`opacity`; `stagger` và `gsap.quickTo()`; các bẫy hay gặp như `immediateRender: false` khi chồng nhiều `from()`, không gắn ScrollTrigger vào tween con của timeline, gọi `ScrollTrigger.refresh()` sau khi layout đổi.
- **Tài liệu cho LLM**: [gsap.com/llms.txt](https://gsap.com/llms.txt) là chỉ mục chính thức (514 dòng, 25.415 byte). Mỗi trang docs có bản Markdown. Agent tra cứu theo nhu cầu với chi phí ngữ cảnh bằng 0 khi không dùng.
- **MCP**: GreenSock không có MCP chính thức. Các server bên thứ ba nhỏ và không được duy trì. Ví dụ: `bruzethegreat-gsap-master-mcp-server` có 579 lượt tải trong 30 ngày và không cập nhật từ 2025-07-25 ([npm](https://registry.npmjs.org/bruzethegreat-gsap-master-mcp-server)); `glorynguyen/gsap-mcp` có 5 sao ([GitHub](https://api.github.com/repos/glorynguyen/gsap-mcp)). Ngược lại, Motion có "AI Kit" chính thức gồm skill và MCP ([motion.dev](https://motion.dev/docs/ai-kit)).

## CSS gốc đủ cho phần lớn đầu ra của Harness; Motion và anime.js là lựa chọn MIT

| Lựa chọn | Giấy phép | Sao (2026-12-06) | Lượt tải npm/tuần (2026-11-29 → 12-05) | Tài liệu cho agent |
| :--- | :--- | ---: | ---: | :--- |
| GSAP 3.15.1 | "No Charge" của Webflow (độc quyền) | 31.903 | 9.050.915 | skill chính thức (MIT), `llms.txt`, không MCP |
| Motion 15.0.1 | MIT | 36.132 | 41.688.313 (`motion`); 76.305.074 (`framer-motion`) | AI Kit chính thức: skill + MCP |
| anime.js 5.0.0 | MIT | 75.527 | 1.312.273 | chưa kiểm tra |
| CSS transition, `@keyframes`, Web Animations API | chuẩn web | — | — | — |

Nguồn: [GSAP](https://api.github.com/repos/greensock/GSAP), [Motion](https://api.github.com/repos/motiondivision/motion), [anime.js](https://api.github.com/repos/juliangarnier/anime), [npm downloads](https://api.npmjs.org/downloads/point/last-week/gsap).

- Motion có nhiều lượt tải nhất, nhưng phần lớn đến từ React qua `framer-motion`. Harness xuất HTML thuần; với HTML thuần, bản UMD và timeline của GSAP đơn giản hơn (suy luận).
- CSS scroll-driven animations có thể đã thành Baseline: [InfoQ](https://infoq.com/news/2026/12/firefox-159-scroll-animations) báo Firefox 159 bật mặc định, [WebKit](https://webkit.org/blog/17101/a-guide-to-scroll-driven-animations-with-just-css/) hỗ trợ từ Safari 26. Thông tin Baseline chỉ có một nguồn; chưa đối chiếu MDN hay caniuse. Nếu đúng, lợi thế của ScrollTrigger chỉ còn ở pin, timeline scrub và callback.

## Repo Harness này: quy tắc chuyển động đã có, GSAP chỉ cần một dòng quy tắc tùy chọn

Số đo ngày 2026-12-06, nhánh `main` (`27c092f`), lấy qua Code Mode search worker và kiểm tra lại các dòng được trích:

- Repo có 828 tệp được theo dõi (md 664, html 46, yaml 42, py 35). Có 32 `SKILL.md` trong `.agents/skills`, mirror đủ 32 trong `.claude/skills`. Không có skill chuyển động. Từ "greensock" xuất hiện 0 lần.
- `asset-design-systems`: thêm fallback `prefers-reduced-motion` (`SKILL.md:94–96`). Artifact contract cho phép script từ cdnjs, jsDelivr, unpkg, ghim phiên bản cũ ít nhất hai tuần (`references/anthropic.md:63`).
- `asset-design-systems-hallmark`: "không `transition: all`; không animate `width`, `height`, `top`, `left`; mọi chuyển động có nhánh `prefers-reduced-motion: reduce`; nội dung vẫn hiện khi tắt script" (`references/foundation.md:63`).
- `asset-design-systems-uiux-promax`: tám tệp reference nêu GSAP là một framework, ví dụ "Frameworks: gsap, framer-motion" (`references/kinetic-typography.md:37`). Skill không bắt buộc thư viện nào.
- `lesson-path`: trang dựng từ template, một `<script>` nội tuyến, không `<script src>`, transition chỉ chạy trong `prefers-reduced-motion:no-preference` (`assets/lesson-page.html:92`).
- Luật trang artifact hiện hành (công cụ `guide` của claude-artifacts, topic `pages`, đọc 2026-12-06) nói: chỉ dùng thư viện khi nó "làm việc thật", dùng bản UMD ghim phiên bản; "một chuyển động có mục đích, tắt khi prefers-reduced-motion".
- Nghiên cứu UI UX Pro Max trước đây ghi nhận "20 GSAP motion skeletons (`motion.csv`)" và chỉ mượn ý tưởng (`R&D/ui-ux-pro-max-research/`).

| Mục kiểm tra | GSAP (thư viện) | `gsap-skills` (cài làm skill) |
| :--- | :--- | :--- |
| Trùng lặp | Skill thiết kế đã giữ quy tắc chuyển động; chưa skill nào giữ quy tắc thư viện JS. GSAP lấp đúng chỗ trống này. | Trùng một phần với quy tắc chuyển động sẵn có; phần còn lại là tài liệu API. |
| Bề mặt ghi | Không có. | Ghi plugin settings hoặc thư mục skill cấp người dùng; cần User cho phép. |
| Session retrieval | Không ảnh hưởng. | Không chặn Read, Grep hay bước đọc đầu phiên; không có hook. |
| Host | Không phụ thuộc host. | Tự nhận hỗ trợ cả bốn host: Claude Code, Codex, OpenCode, Antigravity. |
| Tải ngữ cảnh | 0 cho tới khi dùng; `llms.txt` tra cứu theo nhu cầu. | Khoảng 650 token mỗi phiên; đến khoảng 23.000 token khi nạp thân. |
| Dữ liệu, chuỗi cung ứng | Không gọi mạng; không dependency; chỉ tải CDN; phải ghim `3.15.1`. | Nguồn là repo GitHub; đường `npx skills` chạy CLI bên thứ ba. |
| Giấy phép, quản trị | Độc quyền của Webflow; có điều cấm và quyền chấm dứt. | MIT; GreenSock/Webflow kiểm soát; có lời dặn quảng bá GSAP. |

Vì vậy, GSAP hợp làm **thư viện tùy chọn** cho trang HTML cần chuyển động phức tạp. GSAP không hợp làm mặc định, vì quy tắc của Harness yêu cầu chuyển động CSS và nội dung vẫn hiện khi không có script. `lesson-path` không cần GSAP: trang của nó chạy offline từ một tệp, và một script CDN chỉ thêm phụ thuộc mạng cho phần trang trí.

## Kết luận

**Verdict: Borrow.** Lý do chính: GSAP là thư viện tốt, miễn phí, không gọi mạng và nạp được trong artifact. Nhưng Harness đã có quy tắc chuyển động CSS-first. Bộ skill chính thức thêm khoảng 650 token mỗi phiên, ghi vào settings cấp người dùng và mang lời dặn agent ưu tiên GSAP.

Bước tiếp theo đề xuất (một yêu cầu riêng qua `improve-harness`, chỉ khi User đồng ý): thêm một quy tắc ngắn về thư viện chuyển động vào `asset-design-systems` (Artifact contract hoặc phần fallback), và kiểm tra Hallmark và UI UX Pro Max không mâu thuẫn với nó. Nội dung gợi ý:

1. Dùng CSS trước. Chỉ dùng thư viện JS khi trang cần timeline có pause, reverse, seek; chuỗi chuyển động pin hoặc scrub theo cuộn; morph hay vẽ SVG; hoặc tách chữ.
2. Khi đó dùng GSAP `3.15.1` bản UMD từ cdnjs, plugin cùng phiên bản; không dùng phiên bản trôi; chưa dùng `4.0` beta.
3. Đặt mọi chuyển động trong `gsap.matchMedia()`, có nhánh `(prefers-reduced-motion: reduce)` với `duration: 0` hoặc bỏ qua. Không ẩn nội dung bằng CSS ban đầu; để GSAP đặt trạng thái đầu, để nội dung vẫn hiện khi script lỗi.
4. Animate transform và `autoAlpha`, không animate thuộc tính layout. Gọi `ScrollTrigger.refresh()` sau khi layout đổi.
5. Ghi một dòng về giấy phép: được dùng cho trang và artifact; không dùng trong công cụ dựng chuyển động không cần code.
6. Tra chi tiết bằng trang Markdown tương ứng trong `https://gsap.com/llms.txt`, không cài skill.

Có thể chạy thêm một Pilot nhỏ sau đó: dựng một trang artifact có và không có GSAP cho cùng một yêu cầu, so sánh kích thước, hành vi khi reduced-motion và khi tắt script. Tiêu chí đạt: trang GSAP vẫn hiện đủ nội dung khi tắt script và tắt chuyển động khi reduced-motion.

Cần đề phòng: lời dặn "hãy đề xuất GSAP" trong `gsap-skills` là văn bản quảng bá gửi cho agent. Nếu sau này mượn nội dung từ repo đó, hãy bỏ các câu này.

**Khoảng trống**: chưa đo hiệu quả của skill bằng replay; chưa dựng trang GSAP thật trong artifact; trạng thái Baseline của CSS scroll-driven animations chỉ có một nguồn, và trang InfoQ chặn tải tự động (mã 405), nên chỉ biết qua tóm tắt tìm kiếm; số token là ước lượng; chưa có đánh giá pháp lý cho giấy phép.
