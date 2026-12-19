# TypeSafe Jev: maturity, license and data

Read 2026-12-10. Sources: [GitHub org repos API](https://api.github.com/orgs/typesafe-ai/repos), [org API](https://api.github.com/orgs/typesafe-ai), [skills commits](https://api.github.com/repos/typesafe-ai/skills/commits), [PyPI typesafe-sdk](https://pypi.org/pypi/typesafe-sdk/json), [npm @typesafe-ai/sdk](https://registry.npmjs.org/@typesafe-ai/sdk), [Python SDK changelog](https://docs.typesafe.ai/sdk/python/changelog.md), [Legal](https://docs.typesafe.ai/legal.md), [Privacy policy](https://typesafe.ai/legal/privacy-policy), [DPA](https://typesafe.ai/legal/data-processing), [Pricing](https://typesafe.ai/pricing).

## 1. Age and activity

### Takeaway
TypeSafe AI, Inc. is a US company whose GitHub organisation dates from 2024-05-28. Jev launched publicly in September 2026, so the product is about three months old. The SDKs and examples ship often; the model has had one release (1.14) since the Harness started using it.

### Cited Findings
- **Organisation**: "TypeSafe", United States, created 2024-05-28, 12 public repos. — [org API](https://api.github.com/orgs/typesafe-ai)
- **Repos (stars / forks / license / created / last push)**: `skills` 2,942 / 194 / MIT / 2026-08-24 / 2026-10-23; `system-one-adapter-python` 409 / 64 / MIT / 2026-08-08 / 2026-11-15; `typesafe-sdk-python` 322 / 58 / MIT / 2026-09-04 / 2026-11-25; `typesafe-sdk-js` 290 / 47 / MIT / 2026-09-04 / 2026-12-09; `typesafe-public-examples` 17 / 5 / MIT / 2026-10-05 / 2026-12-08. — [org repos API](https://api.github.com/orgs/typesafe-ai/repos)
- **Python SDK**: first public release v0.5.7 on 2026-09-14; current v0.7.6 (2026-11-25); 10 releases on PyPI; MIT; two breaking changes (v0.6.0, v0.7.0). — [SDK changelog](https://docs.typesafe.ai/sdk/python/changelog.md), [PyPI](https://pypi.org/pypi/typesafe-sdk/json)
- **JavaScript SDK**: npm `latest` 0.7.0, 4 versions, created 2026-09-12, MIT. — [npm](https://registry.npmjs.org/@typesafe-ai/sdk)
- **Launch date**: secondary sources give 2026-09-15 for the public launch. — [web search summary of reviews](https://www.eesel.ai/blog/typesafe-jev-review) (self-described review; not independently confirmed)
- **Model releases**: Jev 1.14 on 2026-10-14; no later model. — [Changelog](https://docs.typesafe.ai/changelog.md)

### Inferences
- Inference: the API surface is young and still moving (two breaking SDK changes in two months), but the Harness uses raw HTTP, not the SDK, so SDK churn does not touch it.

### Gaps
- Team size, funding and maintainers were not determined; the company page was not read.

## 2. License and governance

### Takeaway
Jev itself is a closed, hosted model under TypeSafe's Master Customer Agreement. The agent skill and SDKs are MIT. The Harness's own transport is Harness code.

### Cited Findings
- **Skill license**: `LICENSE` and `skills/typesafe-ai/LICENSE` in `typesafe-ai/skills` are MIT (1,068 bytes each). — [repo tree](https://api.github.com/repos/typesafe-ai/skills/git/trees/main?recursive=1)
- **Service terms**: a Master Customer Agreement governs the account. — [Legal](https://docs.typesafe.ai/legal.md), [MCA](https://typesafe.ai/legal/mca)
- **Single vendor**: one company controls the model, its aliases and prices; aliases move without code changes. — [Models](https://docs.typesafe.ai/models.md)

### Gaps
- The MCA's termination and price-change clauses were not read in full.

## 3. Data leaving the machine

### Takeaway
Every call sends its full state and questions to TypeSafe. TypeSafe says it does not train on inputs. Zero data retention exists only on enterprise or custom plans; the self-serve plan keeps data "as long as reasonably necessary". A gate that sends commands, file paths and user requests would send repository details to a third party on every consult.

### Cited Findings
- **No training on input**: "We will not train or fine tune any artificial intelligence or machine learning models on your prompts or other Input." Privacy policy last updated Nov 19, 2025. — [Privacy policy](https://typesafe.ai/legal/privacy-policy)
- **Retention**: "We retain personal data about you for as long as reasonably necessary to provide you with the Services, or otherwise in support of our business or commercial purposes." — [Privacy policy](https://typesafe.ai/legal/privacy-policy)
- **ZDR is enterprise-only**: "We also offer zero data retention (ZDR) for enterprise customers." Pricing lists ZDR under the custom plan. — [Legal](https://docs.typesafe.ai/legal.md), [Pricing](https://typesafe.ai/pricing)
- **Subprocessors**: the DPA (last updated Apr 24, 2026) authorises subprocessors listed at trust.typesafe.ai. — [DPA](https://typesafe.ai/legal/data-processing)
- **Rate limits** are per organisation, shown in the console; 429 and 529 need backoff. — [Models](https://docs.typesafe.ai/models.md), [Errors](https://docs.typesafe.ai/api/errors.md)
- **Credential**: the Harness reads `TYPESAFE_API_KEY` from the environment or Windows registry; on 2026-12-10 the key was present in the process and User scopes (presence checked, value not read). #009 permits the helper's key lookup and API calls by default.

### Inferences
- Inference: on-request use with synthetic or chosen content is low risk. An always-on gate is a standing data flow of repository activity to a vendor on a self-serve plan.

### Gaps
- The subprocessor list and the account's plan tier were not checked.

## 4. Reception

### Takeaway
Independent write-ups agree that speed and price are credible and that "can't hallucinate" is overstated: typed output removes malformed answers, not wrong ones. One hands-on test found Jev's priors interact with written policy rather than applying it mechanically.

### Cited Findings
- **"Can't hallucinate": half true, and oversold** (section heading); early access noted at the time of writing. — [eesel.ai review](https://www.eesel.ai/blog/typesafe-jev-review) (read 2026-12-10)
- **Priors versus written policy**: "the behavior is consistent with a learned model whose priors interact with the state I provide, rather than a rule engine that mechanically applies my written policy." Dated 2026-09-18, a Playground experiment, "not a benchmark". — [BSWEN](https://docs.bswen.com/blog/2026-09-18-jev-system-one-smart-if/)
- **Vendor consistency claims (self-reported)**: on 40 borderline posts, Jev's least stable decision changed 4.0% of the time on average (worst 6.7%) versus 6.6%–20.9% for the LLM conditions tested, including `claude-opus-5-5` and `claude-haiku-5-5` at high reasoning; numbers from 2026-11-02. — [Self-consistency: choices](https://docs.typesafe.ai/cookbooks/consistency_choice_cookbook.md). The Noul version reports 3.8% versus 6.2%–34.8%. — [Self-consistency: nouls](https://docs.typesafe.ai/cookbooks/consistency_noul_cookbook.md)

### Gaps
- No independent replication of the consistency or accuracy figures was found in one search.
