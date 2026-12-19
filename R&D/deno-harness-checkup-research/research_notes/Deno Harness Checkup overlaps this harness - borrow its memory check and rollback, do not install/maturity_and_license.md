# Deno Harness Checkup (DenoMCP `deno-harness-checkup`): maturity, license and risk

Read 2026-12-07. Sources: [listing] =
<https://denomcp.com/skills/all#deno-harness-checkup> (browser read, not signed in);
[terms] = <https://denomcp.com/terms> (read through an in-page `fetch`); [gh-user] =
<https://api.github.com/users/Deno2026>; [gh-repos] =
<https://api.github.com/users/Deno2026/repos?per_page=100>.

## 1. Age, activity and versions

### Takeaway
Very young and fast-moving: three versions in four days, published only on the
DenoMCP site and MCP server, with no repository, no history beyond a changelog of three
lines, and no tests (it is a prompt file).

### Cited Findings
- **Versions**: v1 2026-11-26 (first version); v2 2026-11-26 (added the video link);
  v3 2026-11-29 (user corrections go into one rule document per method, items C1, C3).
  Read 2026-12-07. — [listing]
- **Not on GitHub**: the publisher's GitHub account `Deno2026` (created
  2026-02-28, 11 public repositories, 56 followers, read 2026-12-07) lists ComfyUI
  nodes, media tools and `mixdog` (a desktop coding agent, Apache-2.0); no repository
  holds this skill. — [gh-user], [gh-repos]
- **Site scope**: the "All Deno Skills" page lists 29 entries (24 workflows, 5
  techniques), almost all ComfyUI and video-generation know-how; this skill is the only
  agent-harness entry besides a short-drama script skill. Read 2026-12-07. — [listing]
- **No pinning**: the file is served from a mutable API URL with no version in the path;
  this study pins it by SHA-256 `c4dc8ab6…dc25` (see the product note). — [listing]

### Inferences
- Inference: a later fetch may return a different file; any reuse should cite v3 and
  the hash.

### Gaps
- No issue tracker, test suite or independent review exists to check.

## 2. License and governance

### Takeaway
The site terms let anyone use, modify and redistribute DenoMCP's know-how, rule
documents and workflows with attribution, "in the same spirit as CC BY 4.0". One
operator (DenoMCP, a Korean sole business) controls it.

### Cited Findings
- **Terms §7**: DenoMCP's working methods, rule documents, prompt-writing methods and
  workflows may be freely used, modified and redistributed on condition of attribution,
  for example "Deno MCP (denomcp.com)"; the terms call this the same intent as
  CC BY 4.0. Read 2026-12-07. — [terms]
- **Operator**: the footer names DenoMCP as the operator with a Korean business
  registration and mail-order sales number. — [listing]
- **No license file in the skill itself**: the SKILL.md frontmatter has no `license`
  field. — [SKILL.md](https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md)

### Inferences
- Inference: borrowing ideas or adapted text into this Harness is allowed; copied or
  adapted text should carry the attribution line.

## 3. Security and supply chain

### Takeaway
Low supply-chain risk as text: no code, no install script, no network calls. The risk
is behavioural: an installed copy writes harness files directly and keeps backups in
the home folder.

### Cited Findings
- **No executable content**: the file holds only Markdown instructions; the only
  commands it names are hash commands (`Get-FileHash`, `shasum`, `sha256sum`). — product
  note, [SKILL.md](https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md)
- **Data leaving the machine**: none by the skill. Downloading it over the DenoMCP MCP
  server needs that server connected (`https://api.denomcp.com/mcp`); the site uses
  Google sign-in and paid credits for its generation tools. — [listing], [terms]
- **Secrets**: the skill says never to copy keys, tokens or passwords into reports or
  logs. — [SKILL.md](https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md)
- **Windows**: it names Windows paths and `Get-FileHash`, so it expects Windows use.

### Gaps
- No security advisory database covers a prompt file; none checked.
