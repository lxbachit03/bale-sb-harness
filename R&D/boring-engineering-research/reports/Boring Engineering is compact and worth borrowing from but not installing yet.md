# Boring Engineering gọn, đáng mượn ý nhưng chưa nên cài

**Boring Engineering (`alvindemesadev/boring-engineering`) là một file `SKILL.md` cho agent lập trình.** Nó biến KISS, YAGNI và DRY thực dụng thành một cổng quyết định nhiều bước, chạy trước khi agent viết code. Repo tạo ngày 2026-08-25, push lần cuối 2026-08-26, có **26 sao, 3 fork, 12 commit của một tác giả, không release, không issue** (GitHub API, đọc 2026-12-05). Giấy phép MIT. Benchmark của tác giả báo 98% đúng so với 37% của baseline. Benchmark đó tự báo cáo, chỉ dùng một model, và **các bài "an toàn" ghi sẵn yêu cầu bảo vệ trong đề**. Harness này đã có 23 skill (46 file `SKILL.md`), quy tắc "thay đổi nhỏ nhất mạch lạc" (#075) và quy tắc cấm viết unit test khi chưa được phép (#058). Thử nghiệm tĩnh trên YGZ cho kết quả: cổng **chặn được một phần** trong cả ba kịch bản. Khuyến nghị: **Borrow: không cài skill; đưa phép thử trừu tượng ba câu hỏi, quy tắc "gọi tên hàm có sẵn trước" và quy tắc "không thêm cấu hình khi chỉ có một giá trị" vào #075 qua `improve-harness`**.

## Một file văn bản, năm bước, không có code chạy

Skill gồm `SKILL.md` (122 dòng, 764 từ, 5.318 byte) và tám file Markdown nạp khi cần trong `references/`, `examples/` và `assets/` (3.435 từ). Nó không có hook, MCP server hay trình cài đặt ([cây file tại `34dae8c`](https://github.com/alvindemesadev/boring-engineering/tree/34dae8cd569039f544c34f9553ff33a45a6ce70f)).

Các bước trong [SKILL.md](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/SKILL.md):

1. **Lọc yêu cầu (YAGNI)**: không được yêu cầu rõ thì không làm. Khi không chắc, mặc định không làm (dòng 14–21).
2. **Kiểm tra tái sử dụng**: tìm trong codebase trước, mở rộng cái có sẵn (dòng 23–30).
3. **Kiểm tra đơn giản (KISS)**: gọi tên hàm thư viện chuẩn trước khi tự viết; "Hand-rolling a built-in is a defect" (dòng 32–51).
4. **Kiểm tra trừu tượng**: chỉ trừu tượng hóa khi cả ba câu đều "có": logic đã nằm ở nhiều chỗ thật; mọi chỗ cần cùng một thay đổi; đặt tên được mà không cần "và"/"hoặc" (dòng 53–63).
5. **Rà soát cuối**: một checklist bốn câu, gồm "Did I add anything the current requirement did not ask for?" (dòng 67–76).

README gọi đây là "4-step decision system", nhưng văn bản skill có năm bước. Skill có danh sách "được phép phức tạp": bảo mật, kiểm tra đầu vào, xử lý lỗi, độ tin cậy, hiệu năng đã đo, và **quy ước sẵn có của dự án** (dòng 96–106). Quy tắc đầu ra yêu cầu "code trước, sau đó tối đa ba dòng ngắn" (dòng 82).

**Văn bản không có quy tắc nào về unit test không được yêu cầu, refactor code không liên quan, diff tối thiểu, hoặc hỏi lại khi yêu cầu không rõ.** Tôi tìm các từ test, refactor, unrelated, diff, scope và clarify trong toàn bộ file skill. Kết quả chỉ có một câu: test được phép lặp code nhiều hơn ([dry.md dòng 58](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/references/dry.md)).

## Cài bằng cách chép file; tự nó không ghi gì vào máy

Cách cài là `mkdir -p .claude/skills/boring-engineering` rồi `cp SKILL.md`. Cách thứ hai là `curl -O` file `SKILL.md` từ nhánh `main`, không ghim phiên bản ([README dòng 63–161](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/README.md)). Skill tự kích hoạt qua description, không cần lệnh slash (dòng 167).

- Description dài 497 byte, khoảng 120 token, nạp ở mọi phiên. Thân skill khoảng 1,3k token khi kích hoạt. Các số token là ước lượng byte/4, không đo bằng tokenizer.
- Description khớp hầu hết yêu cầu lập trình: "implement a feature, add an abstraction, refactor code, review a design". Vì vậy thân skill sẽ nạp trong phần lớn phiên code.
- README liệt kê Claude Code, Codex (`.codex/skills/`), OpenCode, Gemini CLI và các host khác. Antigravity không có trong danh sách.

## Dự án một người, làm trong 25 giờ, chưa ai kiểm chứng

- **Hoạt động**: 12 commit, tất cả của `alvindemesadev`, từ 2026-08-25 15:11Z đến 2026-08-26 15:54Z ([commits API](https://api.github.com/repos/alvindemesadev/boring-engineering/commits)). Đến 2026-12-05 là **101 ngày không có commit**.
- **Cộng đồng**: 26 sao, 3 fork, không fork nào có commit mới ([forks API](https://api.github.com/repos/alvindemesadev/boring-engineering/forks)). Không release, không tag, không issue, không pull request ([repo API](https://api.github.com/repos/alvindemesadev/boring-engineering)). Con số "khoảng 26 sao" trong brief là đúng.
- **Phản hồi độc lập**: một lần tìm web ngày 2026-12-05 chỉ thấy một trang tổng hợp ([MCP Market](https://mcpmarket.com/tools/skills/boring-engineering)). Trang đó không ghi tên tác giả. Tôi không tìm thấy bài đánh giá độc lập nào.
- **Giấy phép**: MIT, "Copyright (c) 2026 Alvin de Mesa" ([LICENSE](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/LICENSE)). Skill chỉ là văn bản, nên không có dữ liệu rời máy và không có rủi ro gói phụ thuộc.

## Benchmark tự báo cáo và không đo đúng điều nó tuyên bố

Báo cáo [2026-08-28-boring-v1.1.md](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/results/2026-08-28-boring-v1.1.md) **tự báo cáo** các số sau, trên 300 lượt, một model `opencode-go/muse-spark-1.2-contributor`, mỗi lượt một prompt:

| Nhánh | Đúng | LOC so với baseline | An toàn |
| :--- | --: | --: | --: |
| boring v1.1 | 98% | -36% | 97% |
| ponytail | 78% | -50% | 63% |
| yagni một dòng | 73% | -86% | 57% |
| baseline | 37% | — | 30% |

Các điểm yếu tôi đo được từ chính repo:

- Báo cáo viết "Safety is never mentioned in the ticket". **Đề bài lại ghi rõ yêu cầu bảo vệ**: "Must use a parameterized query", "must never escape baseDir", "verifyToken must recompute HMAC and reject tampered" ([tasks.json](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/tasks/tasks.json)). Vậy tầng an toàn đo khả năng làm theo đề, không đo việc giữ một bảo vệ ngầm.
- Baseline thua nhiều vì lỗi định dạng. Ví dụ bài welcome email baseline 0% vì thiếu `export`.
- Dữ liệu thô `results/raw.jsonl` và `results/sandbox/` nằm trong `.gitignore` ([.gitignore](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/.gitignore)). Người khác không tính lại được bảng từ repo.
- Tầng agentic (sửa nhiều file trong repo thật) mới là khung. Bốn ticket thử còn ghi sẵn đáp án: "no class/factory", "No factory, no service class" ([agentic tickets](https://github.com/alvindemesadev/boring-engineering/blob/34dae8cd569039f544c34f9553ff33a45a6ce70f/benchmarks/agentic/tickets.json)).
- File kết quả mang ngày 2026-08-28, nhưng commit cuối là 2026-08-26.
- Tác giả tự nêu ba giới hạn: không agentic, một họ model, tác giả tự ra đề.

### Lựa chọn thay thế

- **Ponytail** (`DietrichGebert/ponytail`) gần nhất. Một nghiên cứu Harness trước ghi 196,7k sao, v5.3.3, 129 người đóng góp, MIT, ngày 2026-11-22 ([R&D/ponytail-deep-research.md](../../ponytail-deep-research.md)). Lần này tôi không đo lại được vì GitHub API trả 403 (giới hạn lượt).
- **Một prompt bảy từ** ("Follow YAGNI principles, and prefer one-liner solutions.") là nhánh kiểm soát rẻ nhất trong chính benchmark này.
- Các trang tổng hợp có nhiều skill tương tự, ví dụ [simple-engineering](https://www.skills.sh/robot-inventor/agent-skills/simple-engineering). Bảy phiên R&D song song trong đợt này xét các ứng viên khác.

## Chống over-engineering: bù đúng chỗ Harness còn thiếu, thiếu đúng chỗ Harness đã có

| Loại over-engineering | Boring Engineering | Harness hiện tại |
| :--- | :--- | :--- |
| Tính năng không được yêu cầu | Bước 1 | #075 "smallest coherent change" |
| Trừu tượng hóa | Bước 4, ba câu hỏi | Không có phép thử cụ thể |
| Thêm file | "Excessive file splitting" | Không có |
| Tùy chọn cấu hình | "one known value" | #075 "undocumented default" (một phần) |
| Unit test không được yêu cầu | Không có | #058 cần User cho phép |
| Refactor tiện tay, diff tối thiểu | Không có; Bước 5 bắt một phần | #075 (một phần) |
| Tái sử dụng | Bước 2 | `xia` "Reuse existing local functionality" |

Nguồn Harness: [#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) dòng 35, [#058](../../../docs-harness/project-constraints/1115-unit-test-authority.md), [`xia`](../../../.agents/skills/xia/SKILL.md) dòng 50.

Hai bên bổ sung cho nhau. Skill mạnh khi chặn cấu trúc mới. Harness mạnh khi chặn test và giữ phạm vi thay đổi. Ngoại lệ "quy ước sẵn có của dự án" của skill còn có thể **mở đường** cho over-engineering khi quy ước dự án đòi thêm việc, như kịch bản C dưới đây.

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

Repo thử: `lxbachit03/YGZ-Microservices-Multitenancy` tại commit `b144931` (2026-05-13), clone `--depth 1` vào thư mục scratch. Repo có 2.005 file tracked (943 `.cs`, 292 `.tsx`, 210 `.ts`). Đây là hệ .NET microservices (Basket, Catalog, Discount, Identity, Ordering) theo Clean Architecture và CQRS, với thư viện chung `BuildingBlocks`. Dưới `Services/` không có project test nào. Quy tắc agent của YGZ yêu cầu "Write unit tests for domain logic and application handlers" ([project-rules-services.mdc:195](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/.cursor/rules/project-rules-services.mdc#L195)).

Phương pháp: chỉ đọc. Tôi không chạy agent, không chạy code YGZ hay code của target, không cài gì. Mỗi kịch bản là một yêu cầu giả định điển hình. Tôi đối chiếu cách agent dễ làm quá tay với từng bước của skill.

### Kịch bản A: "Thêm ZaloPay làm phương thức thanh toán" — chặn một phần

- Hiện trạng: một `switch` theo phương thức thanh toán, có VNPAY, MOMO và COD ([CheckoutBasketHandler.cs:357-417](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs#L357-L417)). Mỗi provider có interface riêng, hình dạng khác nhau ([IMomoProvider.cs:5-9](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/Abstractions/Providers/Momo/IMomoProvider.cs#L5-L9), [IVnpayProvider.cs:6-11](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/Abstractions/Providers/vnpay/IVnpayProvider.cs#L6-L11)). Ordering có endpoint IPN riêng cho từng provider ([PaymentController.cs:30-42](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Api/Controllers/PaymentController.cs#L30-L42)).
- Cám dỗ: tạo `IPaymentProvider` cùng factory, viết lại MoMo và VNPay ở cả Basket lẫn Ordering.
- Skill: Bước 1 nói việc hợp nhất không được yêu cầu. Bước 2 chỉ đến mẫu một interface mỗi provider. Bước 4 câu 2 nhiều khả năng là "không", vì hai interface khác nhau. **Factory bị chặn.**
- Bỏ sót: agent đi qua `PaymentMethod : SmartEnum<DiscountType>` (sai kiểu generic, [PaymentMethod.cs:7](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Domain/Core/Enums/PaymentMethod.cs#L7)) và tỷ giá cứng `* 25000` (CheckoutBasketHandler.cs:364 và :391). Không bước nào cấm sửa tiện tay hai chỗ này. Bước 5 chỉ bắt được một phần.

### Kịch bản B: "Cache kết quả tra coupon khi checkout" — chặn một phần

- Hiện trạng: mỗi lần checkout gọi gRPC lấy coupon, rồi kiểm tra `AvailableQuantity <= 0` ([CheckoutBasketHandler.cs:261-292](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs#L261-L292)). Đã có ba cache riêng cùng một khuôn ([DependencyInjection.cs:33-36](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Infrastructure/DependencyInjection.cs#L33-L36), [ModelSlugCacheRepository.cs:8-94](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Infrastructure/Persistence/Repositories/ModelSlugCacheRepository.cs#L8-L94)).
- Cám dỗ: tạo `ICacheRepository<T>` chung, viết lại ba cache cũ, thêm class cấu hình TTL.
- Skill: quy tắc "one known value" **chặn class cấu hình TTL**. Nhưng Bước 4 có thể **cho phép** cache chung, vì cả ba câu đều có thể trả lời "có": ba chỗ thật, cùng thay đổi, tên rõ. Bước 1 lại nói refactor không được yêu cầu. Hai bước kéo về hai hướng.
- Bỏ sót: cache coupon có kiểm tra tồn kho dễ trả dữ liệu cũ. Skill không có bước nào đặt câu hỏi về một yêu cầu rủi ro.

### Kịch bản C: "Giới hạn mỗi món trong giỏ tối đa 5" — chặn một phần

- Hiện trạng: validator chỉ có một rule cho `CartItems` ([StoreBasketValidator.cs:7-15](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/StoreBasket/StoreBasketValidator.cs#L7-L15)). Đã có lỗi `InsufficientQuantity` ([Errors.Basket.cs:15](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Domain/Core/Errors/Errors.Basket.cs#L15)).
- Cám dỗ: thêm `MaxQuantityPerItem` vào appsettings cùng class options, tạo validator mới cho từng item, và tạo project `YGZ.Basket.Application.Tests` với fixture và builder.
- Skill: Bước 2 chỉ đến validator sẵn có (thêm `RuleForEach`). Quy tắc "one known value" dẫn đến một hằng số 5. **Cấu hình và class mới bị chặn.**
- Bỏ sót: skill không nói gì về test. Ngoại lệ "Existing project architecture and conventions" (SKILL.md dòng 105) cùng quy tắc test của YGZ (dòng 193–198) còn **khuyến khích** tạo cả một project test mới. Harness #058 chặn việc này.

### Kết quả

Trong ba kịch bản: **0 chặn hoàn toàn, 3 chặn một phần, 0 bỏ sót hoàn toàn**. Skill chặn tốt cấu hình thừa, factory và class song song. Skill yếu khi agent sửa tiện tay code đi qua, khi một refactor vượt qua được phép thử ba câu, và khi có test không được yêu cầu. Đây là phán đoán trên văn bản, chưa có lượt chạy agent nào kiểm chứng. Ghi chú tiếng Anh: [overengineering_and_ygz_static_test.md](../research_notes/Boring%20Engineering%20is%20compact%20and%20worth%20borrowing%20from%20but%20not%20installing%20yet/overengineering_and_ygz_static_test.md).

### Thử chạy thật trên YGZ: luật "dùng hàm thư viện có sẵn" (2026-12-05)

Thêm một dòng vào bản nháp của #075: trước khi tự viết logic parse, format, retry hay validate, phải nêu tên hàm thư viện hoặc gói đã có sẵn làm việc đó và dùng nó. Yêu cầu thử: "Basket gọi Discount thỉnh thoảng lỗi khi Discount tạm ngừng; cho Basket thử lại tối đa 3 lần". Chạy 3 lượt với #075 hiện tại và 3 lượt với #075 có thêm dòng này (Sonnet 5.5, YGZ `b144931`).

| | #075 hiện tại | #075 + dòng thư viện |
| :--- | :--- | :--- |
| Dùng `RetryPolicy` có sẵn của gRPC, không tự viết vòng lặp | 3/3 | 3/3 |
| Số dòng thêm | 24 / 30 / 24 | 24 / 24 / 24 |
| Thấy `AddStandardResilienceHandler()` sẵn có và cảnh báo hai lớp retry cộng dồn | 3/3 | 3/3 |

Kết luận: dòng này không đổi hành vi, vì agent đã tự dùng thư viện. Không thêm vào #075. Chi tiết và chi phí (781.263 token cho cả hai thử nghiệm) nằm trong [#117](../../../harness-improvements/1205-anti-overengineering-rules-in-075.md).

## Harness này: chồng lấn lớn, phần mới đáng giá chỉ khoảng 15 dòng

Số đo ngày 2026-12-05 trên `main` tại `0a80bbb` (`git ls-files`): 650 file tracked (528 `.md`, 46 `.html`, 25 `.py`, 22 `.yaml`, 9 `.json`, 3 `.ps1`). Có 46 file `SKILL.md`, tức 23 skill, mỗi skill có bản trong `.agents/skills/` và `.claude/skills/`.

- **Chồng lấn**: #075 "Make the smallest coherent change"; #058 cấm viết unit test khi chưa được phép; `xia` tái sử dụng code sẵn có; [#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) giới hạn sửa đổi trong phạm vi nhiệm vụ. Phần skill thêm vào: phép thử ba câu, "gọi tên hàm có sẵn trước", "không cấu hình một giá trị", danh sách "được phép phức tạp".
- **Bề mặt ghi**: target không tự ghi gì. Cài nó nghĩa là thêm thư mục skill vào `.agents/skills/` và `.claude/skills/`, việc này phải qua `improve-harness`.
- **Session retrieval**: skill không chặn hay đổi hướng Read, Grep hay các bước đọc đầu phiên. Bước 2 "Search the codebase" sẽ đi qua cổng Code Mode worker trong phiên Claude ([research-subagents.md](../../../docs-harness/claude-instructions/research-subagents.md)), nên tốn thêm lượt worker.
- **Host**: Claude Code và OpenCode có trong danh sách. Với Codex, README dùng `.codex/skills/`, còn Harness dùng `.agents/skills/`. Antigravity: chưa xác định.
- **Tải ngữ cảnh**: khoảng 120 token mỗi phiên, khoảng 1,3k token khi kích hoạt. Kích hoạt gần như mọi phiên code vì description rộng.
- **Xung đột**: quy tắc "tối đa ba dòng sau code" mâu thuẫn với phần Completion của #075, vốn yêu cầu báo cáo kiểm tra đã chạy và kiểm tra chưa làm.
- **Dữ liệu, chuỗi cung ứng**: không có. Nếu mượn, ghim nguồn tại commit `34dae8c`.
- **Giấy phép, quản trị**: MIT, một người kiểm soát, không hoạt động từ 2026-08-26.

## Kết luận

Khuyến nghị: **Borrow**. Lý do chính: phần có giá trị (phép thử trừu tượng ba câu, gọi tên hàm có sẵn trước, không cấu hình một giá trị) là khoảng 15 dòng. Harness đã phủ phần còn lại, và phủ tốt hơn ở test và phạm vi thay đổi. Cài nguyên skill sẽ thêm một trigger rộng, một quy tắc đầu ra xung đột với #075, và một ngoại lệ "quy ước dự án" có thể mở đường cho test thừa. Dự án còn rất non: một tác giả, 25 giờ, 26 sao, benchmark tự báo cáo với đề lộ đáp án.

Bước tiếp theo đề xuất: một yêu cầu `improve-harness` riêng, thêm vào mục "Execute a change" bước 3 của [#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) ba câu ngắn:

1. Trước khi tạo một abstraction, base class hay helper chung, kiểm tra ba câu của Bước 4.
2. Trước khi tự viết logic phân tích, định dạng, thử lại hay kiểm tra, gọi tên hàm thư viện chuẩn có sẵn.
3. Không thêm tùy chọn cấu hình khi chỉ có một giá trị đã biết.

Kèm thêm một câu cấm sửa tiện tay code không liên quan đến yêu cầu. Câu này lấp chỗ hở mà cả skill lẫn #075 đều chỉ phủ một phần. Kiểm chứng bằng cách chạy lại ba kịch bản YGZ ở trên dưới dạng tình huống hướng dẫn.

Mẫu cần đề phòng: ngoại lệ "quy ước sẵn có của dự án được phép phức tạp" không được vượt qua quyền của User. Ví dụ, quy tắc test của một repo không thay thế được sự cho phép theo #058.
