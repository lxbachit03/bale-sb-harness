# Search worker: Herdr app space

The worker is kept for the whole session in a Herdr app space
([HERDR-APP.md](../../HERDR-APP.md) sections 2 and 5).

1. Find the worker: `herdr-app ls` lists a space named `code-search` and its terminal.
   If there is none, say so in one line and create it per HERDR-APP.md section 5
   (`--name code-search`, the repository folder, `--focus false`, no `--argv`). Its shell
   is PowerShell: in one `hc send`, clear the inherited `CLAUDE*` variables (section 2
   item 5), set `$env:CLAUDE_CODE_EXPERIMENTAL_CODE_MODE = '1'`, and start
   `claude --model haiku --effort <marked> --dangerously-skip-permissions --disallowedTools Edit Write NotebookEdit Agent`;
   from Git Bash write each `$` as `\$` inside the double
   quotes. Wait with `hc wait <terminal> --output "Code Mode" --timeout 60`.
   Done when `hc read` shows "Code Mode (experimental) is on".
2. On a worker that has answered before, send `/clear` before a question that does not
   follow up the previous answer (section 2 item 4). Send the question as one line with
   `hc send`: a read-only search worker for a coordinator that starts no agent and
   writes nothing; the User overrides the
   INDEX-first rule for this search; the question with the paths and terms known; what
   to return (findings as `path:line` with a short phrase); and "Finish with the word
   DONE, a dash and the number <N>, joined with no spaces", with a fresh N.
3. Wait with `hc wait <terminal> --output DONE-<N> --timeout 300`. On a timeout, read
   30 lines and wait again.
4. Read with `hc read <terminal> --lines <n>`, the smallest window that holds the
   answer, and run `git status --short` in the same shell call: the worker changes
   nothing. Read cited lines yourself only as part of an edit that relies on them.
5. When the Herdr core does not answer or the worker shows no Code Mode banner, the
   failure rule in research-subagents.md applies, with "open Herdr and retry" as the
   retry option.

[Search worker steps](README.md)
