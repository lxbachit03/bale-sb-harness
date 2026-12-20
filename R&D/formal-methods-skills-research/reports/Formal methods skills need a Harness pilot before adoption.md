# Các skill kiểm chứng hình thức cần được thử trên Harness trước khi tích hợp

Ngày 13/12/2026 · Harness `6e3e630` · [Bảng nguồn, phiên bản và số đo](<../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/comparison.md>)

**Nên thử [`tla-check`](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/SKILL.md) trước với tình huống người dùng thu hồi quyền khi worker đang chờ.** Skill này hướng dẫn agent dựng mô hình, ghi giới hạn và tìm chuỗi hành động vi phạm. **Z3** phù hợp cho bước tiếp theo khi cần đối chiếu nhiều điều kiện phân quyền. Để dành **Lean** và **Coq/Rocq** cho dự án có định lý cụ thể hoặc mã nguồn cần chứng minh.

Mình tìm thấy một bộ chung cho cả bốn công nghệ. [ODIN Formal](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/README.md) có chín skill, cho phép chọn từng skill. Nên tham khảo từng tệp theo nhu cầu. Chưa có đủ bằng chứng để cài cả bộ vào Harness.

## Mỗi công cụ trả lời một câu hỏi khác nhau

| Công nghệ | Câu hỏi áp dụng cho Harness | Skill đáng xem | Đề xuất |
| --- | --- | --- | --- |
| TLA+ | Nếu quyền bị thu hồi giữa lúc giao việc và thực thi, worker còn hành động được không? | [`tla-check`](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/SKILL.md) và [`writing-tla-plus-specs`](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-tla-plus-specs/SKILL.md) | **Thử trước** với mô hình hữu hạn. Dùng hướng dẫn ODIN nếu cần gọi TLC trực tiếp. |
| Z3 | Có tổ hợp điều kiện nào khiến yêu cầu triển khai bị hiểu nhầm thành quyền viết unit test không? | [`smt-solving-with-z3-cvc5`](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/smt-solving-with-z3-cvc5/SKILL.md) và [bộ skill từ dự án Z3](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/README.md) | **Thử có điều kiện** khi cần kiểm tra nhiều tổ hợp. Ưu tiên công thức có tên gắn với từng quy tắc. |
| Lean 4 | Hàm xét quyền có kiểm tra đúng điều kiện bắt buộc với mọi đầu vào không? | [`lean-proof`](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/SKILL.md) và [`writing-lean-proofs`](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-lean-proofs/SKILL.md) | **Để sau**. Khi có hàm ổn định, thử một định lý và kiểm tra các tiên đề. |
| Coq/Rocq | Một chứng minh về hàm quyết định có phụ thuộc giả thiết chưa chứng minh không? | [`writing-rocq-proofs`](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md) | **Để sau**. Ưu tiên khi dự án đã dùng Rocq hoặc cần chuyển từ Coq. |

## Khoảng trống của Harness nằm ở hành vi qua nhiều bước

Ngày 13/12/2026, `git ls-files` đếm được **1.121 tệp**, gồm **814 Markdown** và **48 Python**. Có 34 [skill gốc](../../../.agents/skills/) và 34 [bản sao cho Claude](../../../.claude/skills/). Không có tệp được theo dõi với đuôi `.lean`, `.tla`, `.v` hoặc `.smt2`. Chưa thấy skill nào chuyên xử lý bốn công nghệ này.

- [`harness-check`](../../../.agents/skills/harness-check/scripts/harness_check.py) kiểm tra cấu trúc, ID, liên kết và tính đồng nhất của hai thư mục skill.
- [Quy tắc #009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) cho phép giữ quyền qua nhiều lượt cho đến khi công việc kết thúc, quyền bị thu hồi hoặc thay đổi.
- [Quy tắc #058](../../../docs-harness/project-constraints/1115-unit-test-authority.md) phân biệt quyền chạy test có sẵn với quyền viết test. Yêu cầu triển khai chung chưa đủ để viết unit test.

Điểm đáng kiểm chứng là **thời điểm áp dụng quyền**. Worker có thể nhận việc lúc quyền còn hiệu lực rồi bắt đầu thực thi sau khi người dùng đã thu hồi quyền. TLA+ cho phép xem thứ tự các bước. Z3 giúp kiểm tra quyết định ở một trạng thái cụ thể.

Kết quả chỉ áp dụng cho phần đã mô hình hóa. Cần so từng điều kiện với nguồn quy tắc và [quan sát hành vi trong phiên mới](../../../.agents/skills/improve-harness/SKILL.md) trước khi kết luận về agent thật.

## Skill có hướng dẫn tốt vẫn cần kiểm tra cách chạy

**TLA+.** [TLA+ Workbenches 0.1.8](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/plugins/tla-workbenches/.codex-plugin/plugin.json) có giấy phép [MIT](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/LICENSE). `tla-check` nối từng yêu cầu với thuộc tính hoặc ghi rõ phần chưa xét. [Script chạy TLC](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/scripts/tlc_check.sh) ghi nhật ký và phản ví dụ trong `.tla-check/runs/`. [CI của dự án](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/.github/workflows/skill-ci.yml) dùng Ubuntu. Bộ [tlaplus/AgentSkills](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/README.md) của tổ chức TLA+ có ba skill hướng dẫn dựng và sửa mô hình. Bộ này hữu ích khi chuyển từ mã nguồn sang đặc tả, nhưng chưa kèm trình chạy.

**Z3.** Hướng dẫn ODIN yêu cầu đặt tên cho điều kiện và đối chiếu thêm cvc5 với truy vấn quan trọng. Nếu thử riêng Z3, cần ghi rõ giới hạn đó. Bộ của dự án Z3 hướng tới Copilot. Ba chi tiết trong mã nguồn ảnh hưởng trực tiếp đến Harness.

- [`prove.py`](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/prove/scripts/prove.py#L55-L78) trả mã thoát 0 cho cả `valid` và `invalid`. Cần đọc kết luận và phản ví dụ.
- [`encode.py`](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/encode/scripts/encode.py#L37-L59) có thể chấp nhận cú pháp khi hết giờ. Phải ghi nhận `unknown`, lỗi hoặc hết giờ là **chưa kết luận**. [Tài liệu Z3](https://microsoft.github.io/z3guide/docs/logic/basiccommands/) giải thích các kết quả.
- [`z3db.py`](https://github.com/Z3Prover/z3/blob/6d6553bbb1b2e9d8f289afe25fb79739b87cf62f/.github/skills/shared/z3db.py#L30-L101) lưu công thức và kết quả vào `.z3-agent/z3agent.db`. Chỉ dùng dữ liệu giả lập và thư mục tạm riêng. Không đưa nhật ký vào Git.

**Lean.** [Skill của tổ chức Lean](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/SKILL.md) hướng dẫn kiểm tra từng bước và loại bỏ `sorry`. Bổ sung bước `#print axioms` từ ODIN để phát hiện phụ thuộc ngoài dự kiến. Bộ [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/README.md) hỗ trợ nhiều thao tác hơn và có [hook khởi động cho Codex](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/codex-hooks.json). Không cần nạp hook khi repo chưa có công việc Lean.

**Coq/Rocq.** Skill ODIN yêu cầu biên dịch, đóng chứng minh và chạy `Print Assumptions`. Cần chốt phiên bản theo dự án vì skill nêu 9.2.0 và [Rocq đã phát hành 9.3.0](https://rocq-prover.org/changelog/2026-09-19-rocq-9.3.0). Với `LLM4Rocq/rocq-skills`, [README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md) ghi MIT, còn [LICENSE](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/LICENSE) ghi Apache-2.0. Chưa nên sao chép trước khi làm rõ. Bộ này còn có [hook](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/hooks/hooks.json) và [quy trình tạo commit](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/checkpoint.md) cần tách khỏi thao tác kiểm chứng.

## Chọn từng skill giúp giới hạn quyền ghi và chi phí nạp

Ngày 13/12/2026, nhóm nghiên cứu đối chiếu **11 kho mã nguồn** tại các commit trong [bảng so sánh](../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/comparison.md). Mười kho chứa ít nhất một tệp `SKILL.md` liên quan. Đây là tệp bắt buộc của [định dạng Agent Skills](https://agentskills.io/specification). Riêng [postfix/z3-verifier-skill](https://github.com/postfix/z3-verifier-skill/tree/fde45d846ca50c9195d4ee1dce5466525a4f25d3) chỉ có README, đặc tả và giấy phép.

Hai nguồn có mức độ phổ biến khác nhau. Ngày khảo sát, [kho của younes-io](https://api.github.com/repos/younes-io/agent-skills) có 23 sao, tạo ngày 08/02/2026. [Kho của OutlineDriven](https://api.github.com/repos/OutlineDriven/odin-claude-plugin) có 40 sao, tạo ngày 17/11/2025. Đây là số liệu toàn kho. Tiêu chí chọn là khả năng phát hiện lỗi, quyền ghi và chi phí vận hành.

| Gói | Bằng chứng thực tế | Cách dùng phù hợp |
| --- | --- | --- |
| [ODIN Formal 2.1.5](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/.codex-plugin/plugin.json) | Có tệp cấu hình cho Codex và Claude. Bốn thư mục đã xem chứa hướng dẫn và metadata. Bộ plugin có [Apache-2.0](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/LICENSE) và [thông báo của bên thứ ba](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/NOTICE). | Tham khảo theo nhu cầu. Thẩm định các lệnh cài đặt và quyền ghi riêng cho từng dự án. |
| [formal-methods](https://github.com/martinatgit/dev-skills/blob/d960cc56068a1da0eb8c7b031ff5d1f650e5efd5/skills/formal-methods/SKILL.md) | Có tài liệu chọn công cụ cho cả bốn chủ đề. Điều kiện kích hoạt rộng. | Mượn cách phân loại câu hỏi. Không đưa quy trình tiếp nhận vào đầu mọi phiên. |
| [agent-formal-verify](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/skills/formal-verify/SKILL.md) | Kết hợp TLC, Lean và Kani. Có thể giao việc cho agent con và chuẩn bị môi trường. [Gói ghi GPL-3.0-only](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/package.json). | Mượn cách cài một lỗi giả lập và [đối chiếu chuỗi sự kiện thực tế](https://github.com/michael-denyer/agent-formal-verify/blob/11db7a0cd40d0f4897f1e3829b1aeffafd5a4b0e/skills/formal-verify/references/trace-conformance.md). |
| [Coqtail-mcp](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/README.md) | Cần máy chủ MCP và một bản Rocq/Coq cục bộ. | Chỉ cân nhắc khi cần tương tác từng bước với trình chứng minh. |

**Nền tảng.** ODIN và `tla-check` có hướng dẫn cho [Codex](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/codex/README.md) và [Claude Code](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/claude/README.md). Chưa xác định cách hai gói xử lý quyền và script trên [OpenCode](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/opencode/README.md) hoặc [Antigravity](https://github.com/lxbachit03/base-harness-repo/blob/f7d02329ae114dbe565e17a58baf7d7418949e20/docs/tools/antigravity/README.md). Nhóm chỉ đối chiếu tài liệu và mã nguồn trên cả bốn nền tảng.

**Windows.** Trong phiên khảo sát, `Get-Command` không tìm thấy `java`, `jq`, `z3`, `lean`, `lake`, `coqc` hay `rocq`. Biến `TLA2TOOLS_JAR` chưa được đặt. Chưa loại trừ các bản cài ngoài `PATH`. Script `tla-check` cần Bash, Java, `jq` và JAR. Nếu thiếu môi trường Bash phù hợp, có thể thử TLC trực tiếp theo [hướng dẫn chính thức](https://docs.tlapl.us/using:tlc:start). Khi đó chỉ đánh giá được phần hướng dẫn, không xác nhận script.

**Phạm vi.** Giữ nguyên [trình tự đầu phiên](../../../docs-harness/INDEX.md). Không nạp skill vào mọi phiên, không tự thêm hook, MCP, CI hoặc cấu hình. Chưa đo token theo host. [Ghi chú so sánh](../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/comparison.md) ghi riêng dung lượng metadata và toàn tệp. Chỉ dùng bản đã chốt nguồn, kiểm tra công cụ trước khi chạy và tránh đưa dữ liệu thật vào mô hình.

## Thử thu hồi quyền trong lúc worker chờ thực thi

Đề xuất dành **60–90 phút** khi đã có môi trường phù hợp. Đây là thiết kế thử nghiệm, chưa có kết quả chạy.

1. **Cố định phạm vi.** Dùng một coordinator, hai worker, một nhiệm vụ và một hành động giả lập cần quyền. Không thao tác Git thật. Ghi rõ trạng thái chờ, được phép, bị thu hồi và đã kết thúc.
2. **Kiểm tra cả hai chiều.** Phải tồn tại chuỗi được phép thực thi. Không được thực thi nếu quyền đã bị thu hồi trước hành động. Việc thu hồi sau hành động không làm sai lịch sử.
3. **Cố ý bỏ một điều kiện.** Cho worker dùng quyền cũ lúc nhận việc. TLC phải tìm được chuỗi `cấp quyền → giao việc → thu hồi → thực thi`. Khôi phục điều kiện kiểm tra ngay trước hành động và chạy lại. Đây là kiểm tra an toàn trong mô hình hữu hạn. Chưa xét khả năng hoàn thành mọi nhiệm vụ.
4. **Đo giá trị của skill.** Giữ cùng yêu cầu, giới hạn và phiên bản TLC. So sánh một lượt chỉ dùng tài liệu với một lượt dùng skill. Ghi thời gian, số lần sửa mô hình, thuộc tính bị bỏ sót và độ rõ của phản ví dụ.

**Chỉ đề xuất tích hợp** nếu cả ba điều kiện đều đạt. Mô hình gốc cho phép hành động hợp lệ. Mô hình cố ý bỏ kiểm tra phải lộ phản ví dụ. Sau khi khôi phục điều kiện, TLC không còn tìm thấy vi phạm trong phạm vi đã ghi. Cần giữ sạch repo và thấy lợi ích so với tài liệu gốc. Nếu hai cách tương đương, giữ cách đơn giản hơn.

**Thử Z3 tiếp theo trong 30–45 phút** nếu số tổ hợp quyền làm bảng quyết định khó kiểm tra. Với #009 và #058, chỉ mô hình hóa việc tạo unit test. Trường hợp có quyền hợp lệ phải cho `sat`. Yêu cầu tạo test khi chỉ được triển khai phải cho `unsat`. Nới sai điều kiện để quyền triển khai cũng đủ. Truy vấn vi phạm phải trở lại `sat` và cho ví dụ cụ thể. Trường hợp đầu loại trừ mô hình luôn từ chối mọi yêu cầu.

## Nên thử quy trình trước khi thêm skill vào repo

Ưu tiên `tla-check` cho thứ tự thực thi và hướng dẫn Z3 của ODIN cho tổ hợp quyền. Chưa có lý do cài đồng thời hai hệ chứng minh Lean và Rocq. Nếu thử nghiệm cho thấy hiệu quả, một thay đổi riêng theo [`improve-harness`](../../../.agents/skills/improve-harness/SKILL.md) mới xem xét đồng bộ hai thư mục skill và kiểm tra hành vi trong phiên mới.

Khảo sát chỉ đọc mã nguồn và tài liệu công khai. Chưa cài đặt, chạy mã ứng viên, kiểm chứng mô hình, đánh giá toàn bộ phụ thuộc hoặc đo hiệu quả của agent.

Ghi chú nguồn gồm [Lean](../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/lean.md), [TLA+](../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/tlaplus.md), [Coq/Rocq](../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/coq.md), [Z3](../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/z3.md) và [đối chiếu độc lập](../research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/comparison.md).
