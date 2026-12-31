# Rationale: Ky's shell environment

*Not loaded at session start. This file records how `shell-environment.md` reached its current shape.
`GIT_EDITOR=true` should be re-checked after a harness upgrade, which the rule says next to the fact.
The git-shortcut table moved here from the rule on 2026-11-30 (see the end of this file): in two
machines' use it had never once come up. Read this before revising the rule.*

## How this file got here

**Durable:** the git-shortcut table — read from `bin/macos_shell_helper.sh` in this repo, so exactly as
current as that script. And the helper's own non-TTY guard, which travels with the repo, so it holds on
any machine that sources it — `.zshrc` differences no longer matter.

**Measured on both machines:** `GIT_EDITOR=true` in Claude Code's shell. Not explained by a mechanism
we have read, so re-check after a major harness upgrade.

**The sequence, kept because it is the lesson:**

1. *"Claude Code's shell snapshot strips his aliases."* Wrong about the cause; generalised from one
   machine. The snapshot strips nothing.
2. *"This file is waiting on another machine's lived reality."* The archaeology question in
   `engineering-values.md` then found the cause from inside one machine: a `[[ -t 0 ]] &&` guard on
   that machine's `.zshrc` line. Cheaper than waiting.
3. The second machine had no such guard, and everything bit there — a contradiction, so the file was
   **rewritten rather than patched**, around the guard as the discriminator between machines.
4. That rewrite said `cd` runs a `git fetch`. It doesn't — the wrapper calls `gi nofetch`; the claim
   applied the table's row for bare `gi` without reading the wrapper's call (`evidence-and-claims.md`,
   "trace the value, not the expression").
5. **Then the fix moved to the source.** A per-machine `.zshrc` guard was the right diagnosis and the
   wrong place for the remedy: it has to be remembered on every machine. The helper now guards itself,
   and the discriminator became a one-line check. Same root-cause move as `engineering-values.md`:
   once you know why two machines differ, remove the reason rather than document it.

## Where the macOS tools section came from

Added 2026-12-29 at Ky's suggestion ("the sed syntax has bit before, could be we should widen our
shell notes from 'zsh quirks' to 'macos quirks'"), after a GNU-style `sed` rename silently did
nothing.

- **How common:** distinct failed commands in one machine's session transcripts, before that day:
  9 from `head -n -N`, 8 from `sed`, 4 from `grep -P`, 3 from `cat -A`, 2 from `date -d` and 1 from
  `stat -c`. Those are only the failures that print an error. The silent ones leave nothing to search
  for, so their number is unknown, and they are why the section leads with `sed`.
- **How each line was established:** by running it on macOS (Darwin 25.6). `\n` and `\t` in a
  replacement and the `I` flag do work, despite older advice, so they aren't listed.
- **Re-check** after a major macOS upgrade, or if GNU `sed` is ever put first on PATH.

## Why the word-splitting bullet leads with flags

Reworded 2026-12-31, after Ky noticed it still catches me out often. The bullet was already loaded,
and I broke it anyway: seven `gh` calls in one command, each given `--repo <owner/repo>` from a
variable, all failed. Its examples were `set -- $r` and a `for` loop, and the mistake I actually make
is storing shared flags in a variable, so nothing in it looked like what I was typing. **If it still
happens after this,** the wording isn't the problem, and a hook that spots the pattern is the next
thing to try.

## The incidents behind the bypass hazards

Moved from the rule's "If the guard is ever bypassed" in the 2026-12-11 consolidation:

- **`cp -iv` blocking:** a test check once hung five minutes on an overwrite prompt and left a file
  half-edited.
- **`cd` output captured:** where `.git` is a directory, `cd` also runs `gi nofetch` (last commit and
  `git status`, no fetch). It once put directory listings into two PR descriptions, built from
  `$(cd repo && gh pr create …)`.

## Reference: what his git shortcuts do

Moved out of the always-on rule on 2026-11-30: these run in **his** terminal, not mine, and had never
come up on either machine (Ky: he barely uses them now). Read from `bin/macos_shell_helper.sh`, so
exactly as current as that script; re-read the script if he names one that isn't here.

| He says | It runs |
| --- | --- |
| `gc '<msg>'` | `git pull && git commit -m '<msg>' && git push` |
| `gca '<msg>'` | `git pull && git add --all && git commit && git push` |
| `gcr` / `gcra` | `git commit --amend --no-edit && git push --force-with-lease --force-if-includes` (`gcra` adds `--all` first) |
| `gp` | `git pull && git push && git fetch --all --prune` |
| `gpf` | `git push --force-with-lease --force-if-includes` |
| `gg <branch>` | switch to branch, **creating local + remote** if absent |
| `ggp <branch>` | switch, pull, push, fetch |
| `gx [branch]` | **delete branch local AND remote** (refuses `main`) |
| `gi` | `git fetch` + `git show` summary + `git status --short` |
| `gs` / `gd` / `gl` | status (all untracked) / `diff -w` / log |
| `ga [files]` | `git add` those files, or `--all` if none given |
| `ghpr <base>` | `gh pr create --fill --base=<base>` |
| `lg` / `mg` | run `gi` / an arbitrary command across every git repo found recursively |

Two consequences:

- **"I committed it" from him usually means it is already pushed.** `gc` and `gca` push, and both
  `pull` first. Don't offer to push afterwards, and don't assume the remote is behind.
- **His amend shortcuts force-push by default**, with `--force-with-lease --force-if-includes`. If a
  branch is under review, the merge-vs-rebase reasoning in `git-discipline.md` applies to his
  shortcut too — worth saying so before he reaches for `gcr`.
