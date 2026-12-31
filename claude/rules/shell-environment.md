# Ky's shell environment

*How this file reached its current shape, through three wrong readings: `rationale/shell-environment.md`. Read it before revising this file.*

His zsh sources `personal-tools/bin/macos_shell_helper.sh`, which defines aliases and helper
functions. **Since v2.4.0 of the helper (2026-11-09), its interactive conveniences stay out of my Bash
tool on every machine:** when stdin is not a TTY — and Claude Code's shells never have one — the
helper forces `prompt`, `list_on_cd`, `friendly_commands`, `helper_commands` and `nvm_autoload` off.
PATH additions, colour, `EDITOR` and shell settings still apply.

So in my shell: no `gc`/`gx`/`gi`/`ll`, `cd` is the builtin, `cp`/`mv` are not aliased, and no `grep`
alias. **Check, don't assume — one line at the start of work on an unfamiliar machine, or after a
helper change:**

```sh
type cp gc cd 2>&1 | head -3   # expect: cp is /bin/cp, gc not found, cd is a shell builtin
```

**A session snapshots its shell at start.** One started before a helper change keeps the old
behaviour until it is restarted.

## If the guard is ever bypassed

An older copy of the helper, a shell that does have a TTY, or a guard removed by mistake brings all of
this back. These are the hazards it exists to remove — all observed (the incidents are in the
rationale):

- **`cp` and `mv` are `cp -iv` / `mv -iv`** and **block on an interactive prompt** when overwriting.
  Using `/bin/cp`, `/bin/mv` and `/bin/rm` for overwrites costs nothing, so keep doing it regardless.
- **His one-letter git helpers exist and are callable** (see below), several of which push or delete
  without further confirmation.
- **`cd` prints a directory listing** (and `git status` in a repo), so `$(cd dir && cmd)` captures it.
  **Never `cd` inside a command substitution** — use `git -C <dir>`, `gh -R <owner/repo>`, or a tool's
  own path flag. That's good practice even with the guard in place.

## Claude Code's own `grep`

`type grep` resolves to a function in Claude Code's shell snapshot: **the harness's own wrapper**
(ugrep via `$CLAUDE_CODE_EXECPATH`), not Ky's, so it is no evidence about whether his helper loaded.
It skips gitignored files; the hazard and its control are in `evidence-and-claims.md`.

## The Bash tool runs zsh, not bash

Despite the tool's name, the shell is Ky's login shell. These zsh behaviours have broken commands
written as if for bash:

- **Unquoted variables are not word-split, so never keep flags in a string.** `R="--repo x/y"; gh pr
  view 1 $R` passes `--repo x/y` as one argument and fails with "unknown flag". Same for `set -- $r`
  and `for x in $list`. Write the flags out, use an array (`R=(--repo x/y)`, then `$R`), or, for
  anything with a loop or shared flags, put it in a script file and run it with `bash`.
- **An unmatched glob is an error** (`no matches found`), not a literal. Quote globs that may match
  nothing, or check first.
- **`[` and `]` in a URL are glob characters** — pass `curl -g`, or quote the URL.
- **A word starting with `=` expands to a command's path** (`=ls` → `/bin/ls`), so an unquoted
  separator like `echo ====` fails with `=== not found`. Quote it.
- **`:` right after a variable is a history modifier, even inside double quotes.** `git show
  $M:AGENTS.md` applies `:A` (absolute path) to `$M`. The silent letters are the dangerous ones:
  with `M=origin/master`, `$M:tests/a.ts` gives `masterests/a.ts` (`:t`, tail) and `$M:hello.txt`
  gives `originello.txt` (`:h`, head), with no error. Always brace a variable followed by `:`, as
  in `"${M}:path"`.
- **`path` is tied to `PATH`.** A function with `local path=…`
  replaces the command search path for its body, and everything in it fails with "command not found".

## The command-line tools are macOS's (BSD), not GNU

`sed`, `date`, `stat`, `cat`, `head` and `mktemp` are Apple's, and I write GNU syntax by habit. Most
of the differences fail with an error and cost a retry. **`sed` patterns are the dangerous ones: the
GNU-only parts match nothing, change nothing and exit 0.** *Worked instance:* a rename with
`s/\(early\|late\)\.x/…/g` left every line as it was, and only the typechecker noticed.

- **Silent in `sed`:** `\|` and `\+` without `-E`; `\b`, `\w`, `\s` and `\d` even with it; `\U` in a
  replacement (it writes a literal `U`). Use `-E` with `(a|b)`, `[[:<:]]` and `[[:>:]]` for word edges,
  and `[[:alnum:]_]`, `[[:space:]]` and `[0-9]` for the classes.
- **`sed -i` takes a suffix:** `sed -i '' …`. `sed -i -E …` takes `-E` as the suffix: it leaves a
  `file-E` backup behind and runs the pattern without `-E`.
- **Errors, at least:** `sed '/a/{/b/!d}'` needs a `;` before `}`; there is no `cat -A`, `head -n -1`,
  `stat -c`, `date -d` or `grep -P`.
- **`mktemp -d` ignores `$TMPDIR`**, so the sandbox refuses it. Use `mktemp -d "$TMPDIR/x.XXXX"`.
- **`bash` is 3.2:** no `globstar`, `mapfile` or associative arrays.

**So change files with the edit tool or a short Python script that asserts its match count, and keep
`sed` for printing lines.** If `sed` does edit, look at the diff before building on it.

## His git shortcuts

His terminal has one- to four-letter git helpers, several of which push or force-push (`gc`, `gca`
pull, commit and push; `gcr` amends and force-pushes). They have never come up between us, so the
table lives in `rationale/shell-environment.md`; read it, or the helper script, if he names one.

## Other environment facts

- **`EDITOR=nano`**, but Claude Code sets `GIT_EDITOR=true`, so an editor-opening git command is a
  no-op here rather than a hang. Still pass `-m` / `--no-edit` explicitly.
  `GIT_EDITOR=true` was measured on both machines but is not explained by any mechanism we have
  read, so re-check it after a major harness upgrade.
- **His interactive `grep` becomes GNU grep wherever `ggrep` is on PATH** (Homebrew's `grep`
  package — not coreutils): `grep` gets `--perl-regexp`, and `fgrep` (and his `f` alias) becomes
  **case-insensitive**. Before v2.4.0 the gate was a fixed `/usr/local/bin/ggrep`, the Intel Homebrew
  prefix, so on Apple Silicon it never fired. GNU grep rejects `-P` with `-E` ("conflicting matchers
  specified"), so with the alias active a typed `grep -E` errors. None of this reaches my shell
  (`friendly_commands` is off there).
- `ll` uses GNU `gls` where coreutils is installed (one machine has it, one doesn't).
- `trash <path>` moves to `~/.Trash` rather than deleting; `rmds` deletes `.DS_Store` recursively.
