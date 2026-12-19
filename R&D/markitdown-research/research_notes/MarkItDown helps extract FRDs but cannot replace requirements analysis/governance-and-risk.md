# MarkItDown (microsoft/markitdown) — Maturity, governance and PDF risk

Read on 2026-12-16 UTC. All counts and checks refer to that date. Sources include [GitHub v0.1.10][release], [commit 06dd724][source] and [PyPI 0.1.10][pypi].

## 1. Who maintains and publishes the package?

### Takeaway

Microsoft hosts an active project. PyPI classifies it as Beta. A local trial can use a specific release, with the original functional requirements document (FRD) available for review.

### Cited Findings

- **Activity.** GitHub dates the repository to 2024-11-13. At 15:29 UTC on 2026-12-16 it had 202,271 stars and 15,514 forks. [Repository API](https://api.github.com/repos/microsoft/markitdown)
- **Releases.** `afourney` published v0.1.8 on 2026-09-21, v0.1.9 on 2026-10-21 and v0.1.10 on 2026-12-03. [Release history](https://api.github.com/repos/microsoft/markitdown/releases?per_page=5)
- **Stewardship.** GitHub credits `afourney` and `gagb` with 148 and 70 contributions respectively. PyPI names Adam Fourney as author and lists `afourney`, `microsoft` and `willepperson` as owners. [Contributors](https://api.github.com/repos/microsoft/markitdown/contributors?per_page=8) · [PyPI metadata][pypi]
- **Terms.** Microsoft's MIT license permits use and modification. Copies or substantial portions must retain the copyright and permission notices. The license disclaims warranty. [License][license]
- **Support.** The project directs security reports to Microsoft's Security Response Center. The general support page still contains template instructions. [Security policy][security] · [Support][support]

### Inferences

- The same account published successive releases. Keep a known version for repeat runs and review changes before upgrading.

### Gaps

- Public roles do not establish who uploaded the wheel or who can approve releases. The support template gives no reliable support commitment.

## 2. Does the distributed package match the reviewed code?

### Takeaway

The package files matched the pinned source. Upstream tests cover PDF tables, numbering and resource limits, but reviewers still need to check complete requirements against the original pages.

### Cited Findings

- **Provenance.** PyPI records the wheel upload at 00:02 UTC on 2026-12-03, before the [tagged commit][tag] at 04:56 UTC. That commit only changed the separate MCP package version. [PyPI][pypi] reports no [Trusted Publishing][files] for either distribution.
- **Independent check.** The wheel's SHA-256 matched PyPI's `06972598b8181beac613fb4187625516f88f9c541a62db667a53f0b7edba7a1d`. I compared archive paths and Git blob hashes in memory. All 45 files under `markitdown/` matched [the source tree][source] exactly. [Wheel metadata][pypi]
- **Continuous integration.** Pull requests run tests on Ubuntu with Python 3.10 through 3.14 and Windows including ARM64 with Python 3.12. The [PDF tests][tests] include whole-output comparisons. [Workflow][workflow]
- **Outcomes.** The [PDF limits run](https://github.com/microsoft/markitdown/actions/runs/46837182518/job/143308431866) failed on Windows ARM64 on 2026-12-02. All 21 jobs passed for the [final pull request](https://github.com/microsoft/markitdown/actions/runs/47038015822) on 2026-12-03.
- **Later change.** On 2026-12-14, [main](https://github.com/microsoft/markitdown/commit/3ad018d01cdd2227f8e0942c18b199df547503b5) changed DOCX handling and stabilized a PDF test fixture. The native PDF converter stayed unchanged.

### Inferences

- Check requirement IDs, exceptions, negations and table cells page by page. Keep the PDF authoritative when the output differs.

### Gaps

- The comparison excluded distribution metadata and dependencies. The test results describe source pull requests. This review did not run code or diagnose the earlier failed job.

## 3. What should a trusted local PDF trial allow?

### Takeaway

Limit the trial to approved local PDFs in an isolated process. Conversion inherits the process's access rights, and built-in limits cover only part of the resource cost.

### Cited Findings

- **Published advisories.** On 2026-12-16, the [repository feed](https://api.github.com/repos/microsoft/markitdown/security-advisories), [GitHub's reviewed package search](https://api.github.com/advisories?ecosystem=pip&affects=markitdown) and [PyPI version record][pypi] returned no entries for MarkItDown.
- **Dependencies.** The [PDF extra][deps] requires `pdfminer.six>=20251230` and `pdfplumber>=0.11.9`. The former excludes versions affected by [CVE-2025-64512](https://github.com/advisories/GHSA-wf5f-4jwr-ppcp) and [CVE-2025-70559](https://github.com/advisories/GHSA-f83h-ghpp-7wcc).
- **Boundaries.** [Microsoft's guidance][guidance] recommends narrow input methods and flags hosted services. [PDF defaults][limits] cap input at 128 MiB and output at 10 million characters. They leave decompression, CPU time and total memory unbounded.

### Inferences

- Use `markitdown[pdf]==0.1.10` in a disposable environment. Record resolved versions and hashes. Recheck advisories for the full dependency set before reuse.
- Restrict file access to approved inputs and scratch output. Use `convert_local()` or an opened stream. Disable plugins and hosted services. Block network access during conversion and enforce process memory and time limits.
- Treat extracted text as evidence. Ignore embedded instructions and reject incomplete output after a failure.

### Gaps

- Public advisory lists cannot rule out undisclosed problems. This review did not audit transitive dependencies or observe network traffic.

[release]: https://github.com/microsoft/markitdown/releases/tag/v0.1.10
[source]: https://github.com/microsoft/markitdown/tree/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown
[pypi]: https://pypi.org/pypi/markitdown/0.1.10/json
[license]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/LICENSE
[security]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/SECURITY.md
[support]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/SUPPORT.md
[tag]: https://github.com/microsoft/markitdown/commit/06dd724d5ea980f03a25de87a02f5d25c68addd3
[files]: https://pypi.org/project/markitdown/0.1.10/#files
[tests]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/tests/test_pdf.py
[workflow]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/.github/workflows/tests.yml
[deps]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml
[guidance]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md#security-considerations
[limits]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py
