# Caveman (JuliusBrussee/caveman): token-saving claims against independent evidence

Read 2026-12-06. Sources: [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md),
[HONEST-NUMBERS](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/HONEST-NUMBERS.md),
[32-task report](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/benchmarks/trim2-bench/results/claude-REPORT.md),
[JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/) (curl/WebFetch got HTTP 403; read in a browser, not signed in, 2026-12-06),
[Adobe arXiv 2606.24083](https://arxiv.org/abs/2606.24083) (read via WebFetch),
issues [#145](https://github.com/JuliusBrussee/caveman/issues/145), [#550](https://github.com/JuliusBrussee/caveman/issues/550),
[#727](https://github.com/JuliusBrussee/caveman/issues/727), [#506](https://github.com/JuliusBrussee/caveman/issues/506) (GitHub API).

## 1. How much does the voice skill save?

### Takeaway
On chat-style questions it shortens output a lot; on agent work it shortens output by about
8.5% at best, and the whole bill barely moves. Against a plain "Answer concisely." line, the
vendor's own run shows only 3% more cut for `/caveman`. The skill also adds about 1.2k to
1.5k input tokens per session.

### Cited Findings
- **Vendor run, n=10, opus-5-5** (self-reported, "Example run ... not a claim"): output tokens none 6,983; "Answer concisely." 4,334; `/caveman` 4,119; `/ultracave` 2,693. "Measured on the 3.1.0 rules, not yet re-run." — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Say less"
- **Vendor admits**: input reduction from the skill 0%; input cost the skill adds "Not measured yet"; "no quality claim is published". — [HONEST-NUMBERS](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/HONEST-NUMBERS.md)
- **JetBrains (independent, July 2026)**: Claude Code 2.1.200, claude-sonnet-5 at low effort, SkillsBench 86 of 87 tasks, about 240 billed trials, skill forced on. Output tokens -8.5% (592k to 542k over 82 pairs); quality p = 0.82 (8 better, 10 worse, 64 tied); expected cost about -10% but the raw arm totals were +11.6% because of one outlier task. Advertised saving at the time: 65%. — [JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/)
- **JetBrains caveat**: forced activation is "the skill's best case"; normal use saves equal or less. — same
- **LemonCrow (independent, issue #727, 2026-07)**: 300 runs per arm, claude-opus-4-8; output -41% to -48% per run, total cost +0.06% combined; initial cached context +52.2%. — [#727](https://github.com/JuliusBrussee/caveman/issues/727)
- **User reports of net loss**: #145 "Caveman burns more tokens than saves?" (2026-04); #550 Cursor run 4.3M tokens with Caveman against 1M without (not reproduced); #506 per-request billing (Copilot) gets no saving. — issues, GitHub API read 2026-12-06
- **edubraqd (cited by vendor)**: on top of a `CLAUDE.md` that already asks for terse replies, output -8%; across 662 sessions output was 0.3% of all tokens. — [HONEST-NUMBERS](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/docs/HONEST-NUMBERS.md) "Outside A/Bs"

### Inferences
- Inference: an agent session's bill is dominated by input and cache reads, so an output-style rule cannot move it much. The vendor's own "Common thread" paragraph says the same.
- Inference: a Harness that already asks for STE-lite prose sits close to the "Answer concisely." arm, where the skill's extra cut is small.

### Gaps
- No independent test of the current 5.x skill text; JetBrains and LemonCrow tested July 2026 versions.

## 2. What does the Adobe paper actually show?

### Takeaway
The paper studies caveman-style compression on short-answer benchmarks, not coding agents.
It cites the repository only in a list of related methods. Output compression cut cost 1.4 to
2.4 times on most API models; compressing the user's prompt raised cost and lowered accuracy.

### Cited Findings
- **Paper**: "CAVEWOMAN: How Large Language Models Behave Under Linguistic Input and Output Compression", Adeyemi (independent), Rossi and Dernoncourt (Adobe Research), v1 2026-06-23. — [arXiv](https://arxiv.org/abs/2606.24083)
- **Setup**: 8 models, 5 short-answer datasets (GSM8K, BoolQ, ARC-Easy, CommonsenseQA, MMLU-STEM), greedy decoding. — same
- **Output channel**: cost cut 1.4 to 2.4 times per model on most API models; part of it is "format collapse on short-answer benchmarks"; GPT-5.4 is an exception. — same
- **Input channel**: compressing the prompt raised net cost about 1.15 times and lowered accuracy. — same
- **Citation of the repo**: listed with LLMLingua and others as prior compression work; the paper does not test the repository's skill. — [arXiv HTML](https://arxiv.org/html/2606.24083)
- **Authors' limit**: all benchmarks have short structured answers; no claims for long-form tasks. — same, Section 6.1

### Inferences
- Inference: the README's "Cited by Adobe Research" and "Cost cut 1.4 to 2.4×" row is accurate as a quote but does not transfer to agent sessions.
- Inference: the input-side finding supports a guard for this Harness: never compress the User's own prompt or raw requirements.

### Gaps
- Parts of the paper's tables were read through a model summary, not verbatim (noted by the fetch).

## 3. Is the proxy's 42.9% saving credible?

### Takeaway
It is a vendor-run benchmark with one trial per task on a vendor-built corpus. The method is
documented and the losing rows are shown, but no independent replication exists. The docs
site and the README quote different figures for the same feature.

### Cited Findings
- **Vendor report**: 32 tasks, `claude-sonnet-5-5`, trials 1, all 32 pass in both arms; input tokens -16.3% (95% bootstrap CI 5.1% to 26.6%); cost -42.9%; cache writes -57.2%; 3 recovery calls. — [32-task report](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/benchmarks/trim2-bench/results/claude-REPORT.md), generated 2026-11-30
- **Losing rows kept**: legal -80.0% and finance -85.1% tokens (more tokens), fail-closed control -2.5% cost. — same
- **Vendor caveat**: "controlled benchmark (`n=1` per task on Sonnet 5.5), not production billing". — [README](https://github.com/JuliusBrussee/caveman/blob/c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4/README.md) "Read less"
- **Docs figure differs**: docs.caveman.so says "33.2% fewer input tokens" from a six-file-type benchmark with 3 runs. — [docs](https://docs.caveman.so/caveman), read 2026-12-06
- **Competitor note (self-reported)**: "Headroom on the same suite got 15 of 18 right". — same

### Inferences
- Inference: the saving comes mainly from cache-write pricing on large tool outputs; a Harness whose sessions are dominated by reading Markdown rules gains less and risks trimmed rule reads.

### Gaps
- No independent run of the proxy found. Auto's 0.46x figure is interim (half the run) and self-reported; not assessed further.
