# Deno Harness Checkup trùng phần lớn với Harness này: mượn mục kiểm tra bộ nhớ và cơ chế rollback, không cài

**Deno Harness Checkup (`deno-harness-checkup`, của DenoMCP) là một file `SKILL.md` duy nhất, viết bằng tiếng Hàn.** Nó bảo agent kiểm tra harness của người dùng theo 12 mục. Phạm vi gồm `CLAUDE.md`, `AGENTS.md`, skill, hook, settings và memory. Agent báo kết quả thành bảng, chỉ sửa những mục người dùng chọn, và sao lưu file trước khi sửa để có thể rollback.

Các con số chính:
- Bản đọc là v3, ngày 2026-11-29.
- File nặng 26.132 byte, dài 153 dòng.
- SHA-256: `c4dc8ab6…dc25`.
- Có 3 phiên bản trong 4 ngày.
- Skill không nằm trong repo GitHub nào.
- Điều khoản của site cho phép dùng lại nếu ghi nguồn, "cùng tinh thần CC BY 4.0".

Tiền đề của tác giả là một phỏng đoán, chưa có kiểm chứng độc lập: "harness đúng về cấu trúc thì agent vẫn khó theo, nên hãy chỉnh harness cho hợp với cách model làm tốt".

Harness này đã có chủ sở hữu cho 10 trên 12 mục. Phần mới thật sự chỉ có hai thứ:
- Mục C2: rule của dự án đang nằm trong auto memory của riêng Claude.
- Cơ chế sao lưu kèm hash cho các file nằm ngoài git.

Khuyến nghị: **Borrow. Đưa mục C2 và định dạng "path:line + một dòng trích" vào `improve-harness`. Giữ cơ chế sao lưu SHA-256 cho các file toàn cục nằm ngoài git. Không cài skill.**

## Skill là một quy trình 8 bước: 4 bước đầu chỉ đọc, 4 bước sau sửa file và sao lưu

Nguồn là [SKILL.md](https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md), đọc ngày 2026-12-07 qua built-in browser, không đăng nhập. Trang [listing](https://denomcp.com/skills/all#deno-harness-checkup) là app shell, nên phải đọc bằng browser.

- **Ba giới hạn cứng.**
  - Bước kiểm tra chỉ đọc.
  - Trước khi sửa, agent sao lưu từng byte và đối chiếu SHA-256.
  - Agent rollback được bất cứ lúc nào, và sao lưu cả trạng thái ngay trước khi rollback.
- **Bước 2 – Tìm.** Agent xác nhận những gì thật sự được nạp bằng lệnh của app (`/context`, `/memory`, `/skills`). Sau đó nó lần theo một **tác vụ đại diện**, từ lúc bắt đầu đến kết quả.
- **Bước 3 – 12 mục, chia ba nhóm.**
  - A, đọc gì và khi nào: nạp toàn bộ lúc khởi động; lệnh "đọc hết"; đường dẫn tới tài liệu; một rule nằm ở nhiều chỗ.
  - B, làm sao để rule được theo: câu dặn dò; rule mắng mỏ tích tụ; độ nặng của checkpoint; một cặp mắt thứ hai.
  - C, bộ nhớ và phạm vi: rule mất ngữ cảnh; nơi lưu memory; sau compaction; nhiều agent.
- **Định dạng phát hiện.** Mỗi phát hiện ghi `path:line` và một dòng trích nguyên văn. Không thấy gì thì ghi 0. Agent không được thêm phát hiện cho đủ số lượng.
- **Bước 5–8 – Sao lưu và rollback.** Bản sao lưu nằm ở `~/.harness-backup/<YYYY-MM-DD_HHMMSS>_<project>/`, ngoài mọi repo. Thư mục chứa `files/`, `MANIFEST.json` (ghi SHA-256 trước và sau khi sửa), `RESTORE.md` và `PATCHLOG.md`. `RESTORE.md` tự đủ, nên một agent không có skill vẫn rollback được.

## Không có code, nhưng skill tự ghi thẳng vào file harness

- Lúc kiểm tra, skill không ghi gì.
- Khi sửa, nó ghi vào các file người dùng chọn và vào thư mục sao lưu dưới home.
- Nếu cài, nó hỏi cài cho dự án hay cho người dùng. Nếu đã có skill cùng tên, nó cho xem diff trước khi thay.
- Skill không chạy lệnh git nào làm đổi trạng thái (`reset`, `checkout`, `stash`, `clean`). Nó không chép key hay token vào báo cáo.
- Bản sao lưu dành cho harness nằm ngoài git. Trong repo này, git đã giữ lịch sử các file được track. Cơ chế sao lưu chỉ có ích với file toàn cục, ví dụ `~/.claude/settings.json`, auto memory, hoặc `mcp_config.json` của Antigravity. (Suy luận.)

## Skill còn rất mới và URL nguồn thay đổi được; license cho phép mượn nếu ghi nguồn

- **Phiên bản.** v1 và v2 ra ngày 2026-11-26. v3 ra ngày 2026-11-29 và chuyển "lời người dùng sửa" vào một tài liệu rule cho từng phương pháp. Nguồn: [listing](https://denomcp.com/skills/all#deno-harness-checkup).
- **Không có repo.** Tài khoản [GitHub Deno2026](https://api.github.com/users/Deno2026) tạo ngày 2026-02-28, có 11 repo công khai và 56 follower (số đọc ngày 2026-12-07). Phần lớn repo là node ComfyUI và công cụ media. Không repo nào chứa skill này.
- **Không ghim phiên bản.** File phát từ một API URL có nội dung thay đổi được. Nghiên cứu này ghim bản đã đọc bằng SHA-256.
- **License.** [Điều khoản §7](https://denomcp.com/terms) cho phép dùng, sửa và phân phối lại phương pháp, tài liệu rule và prompt, với điều kiện ghi nguồn "Deno MCP (denomcp.com)".
- **Quản trị.** Một nhà vận hành duy nhất là DenoMCP, một doanh nghiệp tư nhân ở Hàn Quốc. Site chủ yếu bán dịch vụ tạo video. Skill này là một trong 5 mục "Techniques".

## Harness này đã có chủ sở hữu cho 10/12 mục; mục C2 là chỗ hở thật

Số đo cục bộ ngày 2026-12-07, main `0508ec3`:
- 861 file được track.
- 33 skill, mirror thành 66 `SKILL.md`.
- Không có `CLAUDE.md`.
- Lượng nạp khi khởi động một session Claude là **43.049 byte** (đo bằng `wc -c` các file Session retrieval đọc).

| Mục của Deno | Đã có ở Harness | Deno thêm được gì |
| :--- | :--- | :--- |
| A1, A2: nạp lúc khởi động | `improve-harness` ("Always-loaded text"), record #064 | A2 coi việc đọc bắt buộc là lỗi (xung đột, xem bên dưới) |
| A3, A4: đường dẫn, rule trùng | INDEX Routing, `writing-for-agents` | Phép lần theo tác vụ đại diện |
| B1–B3: câu dặn dò, lịch sử, checkpoint | `writing-for-agents`, #075 | Cột bằng chứng (file, dòng, giá trị) ngay trước hành động |
| B4: cặp mắt thứ hai | `cross-review` (#128), replay | — |
| C1, C3, C4: ngữ cảnh, compaction, nhiều agent | record `## Purposes`, `compact-before-task.md`, #074 | Trích lời người dùng ngay cạnh rule |
| **C2: nơi lưu memory** | **chưa thấy** | **Kiểm tra rule dự án nằm trong auto memory** |
| Sao lưu kèm SHA-256 | git (chỉ với file được track) | Rollback cho file toàn cục |

Tôi tự áp 12 mục lên Harness này, ở chế độ chỉ đọc. Chi tiết nằm trong [checkup_dry_run.md](../research_notes/Deno%20Harness%20Checkup%20overlaps%20this%20harness%20-%20borrow%20its%20memory%20check%20and%20rollback,%20do%20not%20install/checkup_dry_run.md). Kết quả:
- **C2 (thật).** Bốn trên sáu memory của Claude cho repo này là rule dự án: commit thẳng lên main, giữ replay rẻ, quy trình Code Mode, dùng mock-sources. **Antigravity, Codex và OpenCode không đọc được bốn rule này.** Đính chính ngày 2026-12-07 (replay của #132): User đã chọn giữ rule mock-sources chỉ trong memory (2026-12-05), còn mục Code Mode là memory đã cũ chứ không đặt sai chỗ. Vậy chỉ còn hai rule cần chuyển: commit thẳng lên main và giữ replay rẻ.
- **A1.** `coding-sub-session.md` (3.027 B) và `prd-research-sub-session.md` (1.648 B) được nạp trong mọi session Claude. Cả 7 persona trong `PERSONA.md` (4.524 B) cũng được nạp, dù chỉ một persona được chọn. Tổng cộng khoảng 8 KB, tức khoảng 19% lượng nạp khởi động (suy luận).
- **A2 (thiết kế có chủ ý).** `AGENTS.md:3-6` và `INDEX.md:9-11` buộc chạy đủ Session retrieval cho mọi yêu cầu. Deno sẽ đề xuất cắt chỗ này. Đó là quyết định thiết kế của User, không phải lỗi.
- **Phát hiện nhỏ.** A4: rule trên lặp ở hai file. B1: chữ "**NEVER**" ở `PERSONA.md:7`. B2: "Change history" trong #009 được nạp mỗi session.
- **Không có phát hiện (0).** A3, B3, B4, C1, C3, C4.

Các mục kiểm tra độ phù hợp:
- **Ghi file.** Skill sửa trực tiếp `AGENTS.md`, `CLAUDE.md`, skill, hook, settings và memory. Nó ghi log vào `~/.harness-backup/`, không ghi vào `harness-improvements/`. Cách này đi vòng qua [#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md), vốn yêu cầu mọi thay đổi harness đi qua `improve-harness`.
- **Session retrieval.** Skill không chặn Read hay Grep. Nhưng tiền đề A2 của nó trái với Session retrieval bắt buộc.
- **Trigger.** Skill kích hoạt bằng "check my harness". Câu này đụng `harness-check`, skill mà INDEX giao cho mọi yêu cầu kiểm tra trạng thái Harness.
- **Host.** Skill viết cho Claude Code và Codex. Nó không nhắc Antigravity hay OpenCode. Các lệnh như `/context` chỉ có trên Claude Code và Codex.
- **Context.** Nếu cài ở dạng model-invoked, mô tả 267 ký tự tiếng Hàn tốn khoảng 150–250 token mỗi session. Thân skill tốn khoảng 8–12k token khi gọi. Cả hai số là ước tính, chưa đếm bằng tokenizer.
- **Ngôn ngữ.** Thân skill bằng tiếng Hàn. Tài liệu agent của Harness viết bằng tiếng Anh, nên phải dịch và ghi nguồn.
- **Dữ liệu và chuỗi cung ứng.** Skill không có code và không gửi dữ liệu ra ngoài. URL nguồn thay đổi được, nên cần ghim bằng hash.

## Kết luận

**Verdict: Borrow.** Lý do chính: Harness đã có chủ sở hữu cho gần hết các mục. Cài nguyên skill sẽ đi vòng qua `improve-harness`, tranh trigger với `harness-check`, và đẩy theo hướng cắt Session retrieval, một quyết định thuộc về User.

Đề xuất bước tiếp theo (mỗi việc là một `improve-harness` riêng, chỉ làm khi User yêu cầu):
1. **Thêm "Memory location"** vào danh sách session-review của `improve-harness` §1. Mục này tìm rule dự án chỉ nằm trong auto memory của một host, rồi chuyển rule vào tài liệu dự án và để lại một con trỏ trong memory. Áp dụng ngay cho bốn rule C2 ở trên.
2. **Mượn định dạng phát hiện.** Mỗi phát hiện ghi `path:line` và một dòng trích, không thấy thì ghi 0, không thêm cho đủ số. Định dạng này dùng trong cùng danh sách đó.
3. **Tùy chọn: sao lưu kèm hash.** Trước khi Harness sửa một file toàn cục ngoài git (settings, memory, MCP config), sao lưu nó kèm SHA-256 và một file `RESTORE.md`.
4. **Tùy chọn: cắt lượng nạp A1.** Chuyển `coding-sub-session.md` và `prd-research-sub-session.md` sang dạng nạp khi cần. Việc này tiếp nối record #064.

Ghi nguồn khi mượn: "Deno MCP (denomcp.com), deno-harness-checkup v3".

Hạn chế của nghiên cứu này:
- Chưa xem video gốc.
- Chưa đếm token bằng tokenizer.
- Lần chạy thử 12 mục chỉ đọc các file khởi động và auto memory. Nó chưa lần theo một tác vụ đại diện, và chưa tìm C2 trên toàn repo.
