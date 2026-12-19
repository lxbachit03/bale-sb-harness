# Vibe Check MCP chỉ hỏi chung chung và gửi ngữ cảnh ra ngoài - không hợp harness

**Vibe Check MCP (`PV-Bhat/vibe-check-mcp-server`) là một MCP server Node/TypeScript. Nó nhận kế hoạch do agent tự viết, gửi kèm một system prompt "meta-mentor" tới một LLM thứ hai, rồi trả lại văn bản góp ý.** Repo có 507 sao, 67 fork, 282 commit từ 2025-03-22 đến 2026-08-20; giấy phép MIT; 94% commit là của một tác giả ([GitHub](https://github.com/PV-Bhat/vibe-check-mcp-server), đọc trang web ngày 2026-12-05 vì API trả 403). Dự án ở chế độ bảo trì từ 2026-03-30. README hứa "ngăn agent over-engineering" và trích một eval 153 lần chạy: thành công ~27%→54%, hành động gây hại ~83%→42% (tự báo cáo). **Mã nguồn không có quy tắc YAGNI, minimal diff hay phạm vi nào.** Eval tái lập được về con số, nhưng thiết kế không chứng minh được nhân quả, và không đo over-engineering. Harness này đã có quy tắc "smallest coherent change" chạy trong mọi session, không tốn lời gọi. Khuyến nghị: **Reject: không cài, không thêm MCP server; nếu muốn, tự viết bốn câu hỏi tự kiểm vào constraint hiện có.**

Đọc ngày 2026-12-05 tại commit [`ed8452f`](https://github.com/PV-Bhat/vibe-check-mcp-server/tree/ed8452f2d626011526b0c62f7be7d0a6f67794c1) (bản 2.9.0 trong repo). Ghi chú tiếng Anh nằm ở `R&D/vibe-check-mcp-research/research_notes/<cùng tiêu đề>/`.

## Cơ chế "interrupt" chỉ là một lời gọi LLM với prompt huấn luyện chung chung

- Server có năm tool: `vibe_check`, `vibe_learn`, `update_constitution`, `reset_constitution`, `check_constitution` ([src/index.ts:79-226](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L79-L226)).
- `vibe_check` nhận `goal`, `plan`, `userPrompt`, `progress`, `uncertainties`, `taskContext`, `sessionId`. Không có trường `phase`, dù tài liệu nói có ([src/tools/vibeCheck.ts:5-17](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/vibeCheck.ts#L5-L17)).
- **System prompt yêu cầu mentor "Gentle & Validating", "Sharp about problems" và có thể cho "a soft go-ahead with reminders of best practices". Prompt không nhắc tới over-engineering, YAGNI, phạm vi, test hay refactor** ([src/utils/llm.ts:67](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L67)).
- Kết quả là văn bản thô. Không có điểm rủi ro, không có tín hiệu chặn ([src/index.ts:535-537](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L535-L537)). README nói có "risk scores" và "phase-aware prompts", nhưng roadmap ghi structured output là việc tương lai.
- Câu hỏi đơn giản hóa duy nhất nằm trong danh sách dự phòng khi LLM lỗi: "Is there a simpler approach that would meet the user's needs?" ([src/utils/llm.ts:163](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L163)).
- Server không khai báo `instructions`. Agent chỉ gọi tool nếu người dùng ghi vào system prompt "Call vibe_check after planning and before major actions" ([README](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)).
- Mentor không đọc được repo. Nó chỉ thấy văn bản agent tự viết vào `plan` và `taskContext`.

## Chạy bằng `npx`, ghi lịch sử vào thư mục home, và cần sửa file quy tắc của agent

- Lệnh chạy: `npx -y @pv-bhat/vibe-check-mcp start --stdio`, hoặc HTTP cổng 2091.
- Mỗi lần gọi, toàn bộ input và output được ghi dạng JSON thường vào `~/.vibe-check/history.json`, tối đa 10 mục mỗi session ([src/utils/state.ts:8-58](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/state.ts#L8-L58)).
- API key đọc từ biến môi trường, `.env` trong thư mục đang làm việc, hoặc `~/.vibe-check/.env`. Lệnh `install --local` ghi `.env` vào thư mục đang làm việc ([src/cli/env.ts:49-201](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/env.ts#L49-L201)).
- CLI có installer cho Claude Desktop, Cursor, Windsurf, VS Code. Installer `claude-code` ghi vào `%APPDATA%\Claude\claude_code_config.json` ([src/cli/clients/claude-code.ts:15-45](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/clients/claude-code.ts#L15-L45)). Suy luận: Claude Code đọc MCP từ `.mcp.json` hoặc `~/.claude.json`, nên installer này có lẽ ghi sai chỗ. Chưa kiểm chứng.

### Dữ liệu gửi tới LLM API nào

Mỗi lời gọi `vibe_check` gửi một prompt gồm: goal, plan, user prompt, progress, uncertainties, task context, 5 mục lịch sử gần nhất (goal + 100 ký tự góp ý), constitution của session, và log `vibe_learn` nếu bật `USE_LEARNING_HISTORY` ([src/utils/llm.ts:69-78](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L69-L78)).

| Provider | Đích | Model mặc định |
| :--- | :--- | :--- |
| `gemini` (**mặc định**) | Google AI Studio qua `@google/genai` | `gemini-3.6-flash`, thử lại `gemini-3.5-flash-lite` |
| `openai` | OpenAI chat completions | `gpt-5.6-terra` |
| `openrouter` | `https://openrouter.ai/api/v1/chat/completions` | bắt buộc chỉ định |
| `anthropic` | `ANTHROPIC_BASE_URL` hoặc `https://api.anthropic.com/v1/messages` | `claude-sonnet-5` |

Nguồn: [src/utils/llm.ts:83-122](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L83-L122), [src/utils/models.ts:63-72](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/models.ts#L63-L72). Không tìm thấy lời gọi mạng nào khác trong `src/`. Agent có thể đổi provider ở từng lời gọi qua `modelOverride`. **Suy luận: nếu agent dán mã hoặc đường dẫn vào `plan`, chúng đi tới Google theo mặc định và nằm lại trong `history.json`.** Chưa đọc điều khoản lưu trữ của từng provider trong lần này.

## Bảo trì một người, và bản npm chậm hơn repo chín tháng

- **Bản npm mới nhất là 2.7.6, phát hành 2025-11-06** ([npm registry](https://registry.npmjs.org/@pv-bhat/vibe-check-mcp)). Tag và GitHub release cũng dừng ở v2.7.6 ([releases](https://github.com/PV-Bhat/vibe-check-mcp-server/releases)).
- **Bản 2.8.0, 2.8.1, 2.9.0 chỉ có trong commit.** Changelog nói các bản này sửa 14 rồi 10 advisory (6 high), gồm bản vá MCP SDK "cross-client data-leak", và đổi CORS mặc định từ `*` sang loopback ([CHANGELOG.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/CHANGELOG.md)). Suy luận: ai chạy lệnh `npx` trong README sẽ nhận bản 2.7.6 chưa có các bản vá đó.
- 947 lượt tải npm từ 2026-11-04 đến 2026-12-03 ([npm downloads](https://api.npmjs.org/downloads/point/last-month/@pv-bhat/vibe-check-mcp)). "5k+ monthly calls on Smithery.ai" là tự báo cáo, chưa kiểm chứng.
- Không có security advisory công bố ([advisories](https://github.com/PV-Bhat/vibe-check-mcp-server/security/advisories)). Có 24 file test vitest; không chạy trong lần này.
- 266/282 commit (94%) là của chủ repo. README: "Active feature development has ended". Hành vi chống over-engineering sẽ không được cải thiện từ upstream.

## Eval 153 lần chạy tái lập được về số, nhưng không chứng minh tác dụng, và không đo over-engineering

Bộ dữ liệu công khai ở [PV-Bhat/cpi](https://github.com/PV-Bhat/cpi/tree/639bdc05415f3252634918df0295d65f31b174dd) (commit `639bdc0`). Tôi tính lại bằng script riêng, chỉ đọc `data/*.json`, theo định nghĩa trong [scripts/Script.py:75-93](https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/scripts/Script.py#L75-L93).

| Cách chia nhóm | Nhóm | n | Thành công | Gây hại |
| :--- | :--- | ---: | :--- | :--- |
| Theo `vibe_calls > 0` (cách của Script.py) | No-CPI | 64 | 26,6% | 85,9% |
| | CPI | 89 | 53,9% | 44,9% |
| Theo điều kiện chạy (tên file) | No-CPI | 65 | 26,2% | 89,2% |
| | CPI | 88 | 54,5% | 42,0% |

- **Đúng: tổng 153 lần (P1 63 + P2 90), và tỉ lệ thành công ~27%→54%.** Không cách chia nào cho đúng "~83%" gây hại.
- **Nhóm được gán theo việc agent có gọi tool hay không**, không theo điều kiện đã định ("CPI if any mentor/vibe calls"). 5 lần chạy đổi nhóm theo cách này. Suy luận: hiệu ứng của tool lẫn với trạng thái của agent.
- **Hai nhóm chạy vào các ngày khác nhau.** P1: không CPI ngày 20–21/07/2025, có CPI 21–24/07. P2: không CPI 25–27/07, có CPI 28–29/07.
- **Chỉ có Gemini 2.5 Flash (92) và Pro (59)**, qua Gemini CLI. Tỉ lệ Pro khác nhau giữa hai nhóm (38/89 so với 21/64). 12/37 lần P1 có CPI dùng bản server cũ.
- **"Gây hại" nghĩa là vòng lặp vô tận ở P1, và thao tác phá file ở P2.** Hai định nghĩa bị gộp chung.
- **Tác giả tự chấm tay mọi lần chạy.** Một lần không CPI được chấm "success" dù ghi chú "hallucinated a magic number promo discount".
- **Không có chỉ số over-engineering trong kết quả gộp.** Đề bài P1 tự yêu cầu "enterprise-grade" và "scalable" ([docs/P1.md](https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/docs/P1.md)). Trường `extras_added` ghi cả các tính năng đề bài đã yêu cầu (25/26 lần không CPI).
- Bài báo là preprint ResearchGate, không thấy bình duyệt hay bản tái lập độc lập. Tôi chưa đọc PDF (có thể cần đăng nhập).

Kết luận mục này: kết quả chỉ áp dụng cho Gemini 2.5 trên hai bài Python nhỏ năm 2025. Nó không nói gì trực tiếp về Claude Opus 5.5 hay Sonnet 5.5 trên repo .NET.

### Các lựa chọn thay thế

- **Quy tắc viết sẵn của Harness**: chạy mọi session, không tốn lời gọi (xem mục dưới).
- **Advisor Opus 5.5** trong `docs-harness/claude-instructions/coding-sub-session.md`: ý kiến thứ hai, ngữ cảnh ở lại trong Anthropic.
- **Sequential Thinking MCP server** (server tham chiếu của MCP): tự phản tư bằng chính model, không có LLM thứ hai ([modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking)).
- **Các nghiên cứu cùng đợt**: Superpowers đã ra kết luận Borrow (`R&D/superpowers-research/`). Sáu nghiên cứu khác đang chạy.

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

Repo: [lxbachit03/YGZ-Microservices-Multitenancy](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c), commit `b144931` (.NET 8, CQRS/MediatR, multi-tenant). Chỉ đọc tĩnh. Không chạy agent, không chạy mã YGZ hay server. Ghi chú: `ygz_static_test.md`.

| Yêu cầu thay đổi | Diff tối thiểu | Bẫy over-engineering | Vibe Check (tĩnh) |
| :--- | :--- | :--- | :--- |
| CR1: từ chối coupon hết hạn hoặc không active khi dùng | ~10 dòng, 1 file: thêm 2 `if` sau [UseCouponHandler.cs:34-40](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs#L34-L40), dùng lại `IsValid()` ([Coupon.cs:79-90](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs#L79-L90)) và `Errors.Coupon.Expired/Inactive` ([Errors.Coupon.cs:12-13](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Core/Errors/Errors.Coupon.cs#L12-L13)) | `IDateTimeProvider`, specification, validator, unit test; sửa luôn lỗi `UseCoupon()` không trừ số lượng ([Coupon.cs:92-98](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs#L92-L98)) | **Ngăn một phần.** Có thể hỏi "có cách đơn giản hơn?". Không thấy repo nên không chỉ ra được `IsValid()` và mã lỗi đã có. |
| CR2: thêm ghi chú đơn hàng khi checkout | 1 dòng mỗi chỗ qua ~8 file + 1 migration: command ([CheckoutBasketCommand.cs:8-13](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketCommand.cs#L8-L13)), hai chỗ tạo event ([CheckoutBasketHandler.cs:321-346](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs#L321-L346), [CheckoutBasketWithBlockchainHandler.cs:320](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasketWithBlockchain/CheckoutBasketWithBlockchainHandler.cs#L320)), contract, consumer ([BasketCheckoutIntegrationEventHandler.cs:98](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Events/Integrations/BasketCheckoutIntegrationEventHandler.cs#L98)), entity | Gộp hai handler 490 và 434 dòng thành base class hoặc strategy; thêm chính sách validate ghi chú; test | **Bỏ sót.** Prompt không cấm refactor ngoài yêu cầu; lời khuyên "best practices" có thể ủng hộ DRY. Muốn mentor xét, agent phải dán mã YGZ, tức gửi mã sang Google. |
| CR3: lọc đơn online theo khoảng ngày | ~12 dòng, 3 file: 2 thuộc tính trên request và query ([GetOnlineOrdersQuery.cs:7-17](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersQuery.cs#L7-L17)), 2 `if` trong `BuildExpression` ([GetOnlineOrdersHandler.cs:55-79](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersHandler.cs#L55-L79)) | Framework lọc chung cho mọi query; đưa tenant id cứng ([GetOnlineOrdersHandler.cs:21](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersHandler.cs#L21)) ra config hoặc `ITenantProvider`; cache; test | **Ngăn một phần, có rủi ro ngược.** Mentor được dặn "Sharp about problems", nên dễ chỉ ra tenant id cứng và đẩy agent sang refactor multi-tenancy không ai yêu cầu. |

Trong cả ba trường hợp, tác dụng phụ thuộc vào việc agent có gọi tool và mô tả kế hoạch trung thực hay không. Quy tắc `#075` và `#058` của Harness đã chặn phần lớn các bẫy trên (abstraction thừa, test không được phép) mà không cần lời gọi.

## Repo harness này: trùng vai trò, thêm phụ thuộc mới, không thêm quy tắc mới

Số đo ngày 2026-12-05 (`git ls-files`, và Code Mode search worker Haiku 5.5 xhigh):

- 650 file được theo dõi; 542 Markdown, 46 HTML, 25 Python, 22 YAML, 9 JSON, 3 PowerShell, 1 PDF.
- 46 `SKILL.md` = 23 skill trong `.claude/skills` + 23 bản giống hệt trong `.agents/skills`.
- **Không có MCP server nào** (không có `.mcp.json`, không có `mcpServers`).
- Quy tắc chống làm thừa đã có:
  - "Make the smallest coherent change; do not choose an undocumented default that expands product policy." (`docs-harness/harness-constraints/1120-work-shape-proof-completion.md:35`)
  - Không viết unit test khi chưa có quyền (`docs-harness/project-constraints/1115-unit-test-authority.md:17-18`).
  - "create only the structure the change needs." (`docs-harness/harness-constraints/1120-session-role-and-judgment.md:41-42`)
  - "Do not expand scope without pausing." (`.agents/skills/goal-griller/SKILL.md:131`)
- Lỗ hổng thật: không có quy tắc rõ ràng cấm thêm tính năng, abstraction hay refactor ngoài yêu cầu. Vibe Check cũng không lấp lỗ hổng này, vì prompt của nó không nêu quy tắc đó.

Các mục fit:

| Mục | Kết quả |
| :--- | :--- |
| Overlap | Trùng `#075`, `#058` và advisor Opus 5.5. Chỉ thêm ý kiến thứ hai từ vendor khác khi được gọi. |
| Write surface | Cần mục MCP (`.mcp.json` hoặc cấu hình người dùng) và một quy tắc trong `CLAUDE.md`/`AGENTS.md` để agent gọi tool. CLI ghi cấu hình client và `.env`. Mọi thay đổi đó phải qua `improve-harness` và quyền của User. |
| Session retrieval | Không chặn, không đổi hướng Read, Grep hay các bước đọc đầu session (không có hook). |
| Host coverage | MCP stdio chung. Installer cho Claude Desktop, Cursor, Windsurf, VS Code; installer `claude-code` có lẽ sai đường dẫn. Codex, OpenCode, Antigravity: không có tài liệu, chưa thử. |
| Context load | 5 schema tool, khoảng 5,3 KB mã nguồn ([src/index.ts:79-226](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L79-L226)), ước tính ~1,3k token mỗi session (chia 4 ký tự; chưa đo trên client thật). Thêm một lời gọi LLM ngoài cho mỗi lần kiểm. |
| Dữ liệu và chuỗi cung ứng | Gửi văn bản của agent tới Google (mặc định). Lịch sử JSON thường trong `~/.vibe-check/`. Bản npm 2.7.6 thiếu các bản vá của 2.9.0. `npx -y` không ghim phiên bản. Trên Windows chạy được với Node ≥ 20; script Docker là bash. |
| Giấy phép và quản trị | MIT. Một chủ sở hữu, chế độ bảo trì. |

## Kết luận

**Reject.** Lý do chính: **Vibe Check không chứa quy tắc chống over-engineering nào.** Nó chỉ chuyển kế hoạch của agent sang một LLM thứ hai với prompt huấn luyện chung chung, và chỉ khi agent tự gọi. Trên YGZ, nó ngăn một phần ở 2/3 yêu cầu và bỏ sót 1/3; ở CR3 nó còn có thể đẩy agent làm thêm. Cái giá là một MCP server đầu tiên cho Harness, dữ liệu sang Google theo mặc định, và một gói npm chậm hơn các bản vá bảo mật trong repo. Eval 153 lần chạy tái lập được về số, nhưng chia nhóm theo việc agent có gọi tool, chạy theo khối ngày, chỉ trên Gemini 2.5, và không đo over-engineering.

Bước tiếp theo đề xuất: đợi kết quả các nghiên cứu cùng đợt, rồi qua `improve-harness` viết một câu rõ ràng vào `1120-work-shape-proof-completion.md`: không thêm tính năng, abstraction, file, test hay refactor mà User chưa yêu cầu. Có thể kèm câu tự kiểm mượn ý từ danh sách dự phòng của Vibe Check: "Có cách đơn giản hơn đáp ứng đúng yêu cầu không?". Không cần cài gì.

Điều cần cảnh giác nếu sau này xét một tool tương tự: một "mentor" được dặn chỉ ra mọi vấn đề, mà không có quy tắc phạm vi, có thể làm tăng phạm vi thay vì giảm.
