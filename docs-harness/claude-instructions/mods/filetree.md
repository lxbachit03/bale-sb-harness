# filetree

An IDE-style file tree pane for the session's working directory: git status per file and
folder, lines changed, the branch with ahead and behind counts, and a shimmer on the files
Claude reads (purple), writes (orange) and commits (green). The User can select or mark
entries and refer to them in the prompt, search by name or content, preview files and
diffs, and guard a file or folder from Claude's edits with `x`. `/filetree` shows or hides
the pane; all settings are in `/config` under filetree.

- Plugin: `filetree@claude-code-filetree`, user scope. Needs Claude Code 2.1.306 or newer
  and git.
- Source: public third-party repository
  [data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree),
  MIT, by Kurt Buhler. Version 0.10.1 (commit `09a1d38`, 2026-12-09) was read before the
  first install here: no network calls.
- What it does to a session: hooks on Read, Edit, Write, NotebookEdit, Bash, PowerShell,
  Grep and Glob mark files in the tree. A hook denies an Edit, Write or NotebookEdit only
  on a path the User guarded, and asks the User about a shell command that names one. On
  each prompt it adds the selected or marked tree entries to the prompt context.

Every step below needs the User's yes for this mod in this session (see
[README.md](README.md)).

## Install

1. `claude plugin marketplace add data-goblin/claude-code-filetree` (skip when
   `claude plugin marketplace list` already shows `claude-code-filetree`).
2. `claude plugin install filetree@claude-code-filetree --scope user`. An
   `Unrecognized key: "options"` error means Claude Code is older than 2.1.287: tell the
   User to run `claude update`.
3. Configure: run `echo '{"work":"off"}' | claude plugin configure filetree@claude-code-filetree --values-stdin`.
   Follow work runs `/cd` into another git repository after Claude writes there twice in
   a few minutes, and the clones under `mock-sources/` are such repositories. Leave the
   other options at their defaults unless the User names one.
4. Done when `claude plugin list` shows `filetree@claude-code-filetree` enabled and
   `claude plugin configure filetree@claude-code-filetree --json` shows `"work": "off"`.
   The mod loads in sessions started after the install; tell the User to open a new
   session to see the pane.

## Update

1. Read the hook files of the new commit before updating (`hooks/register.tsx` and what
   it imports), for network calls, new denials or new writes. Report a change to the User
   and update only after the User's yes.
2. `claude plugin marketplace update claude-code-filetree`, then
   `claude plugin update filetree@claude-code-filetree`. Check that `work` is still `off`.

## Remove

`claude plugin uninstall filetree@claude-code-filetree`, then
`claude plugin marketplace remove claude-code-filetree`; this marketplace ships only
filetree.
