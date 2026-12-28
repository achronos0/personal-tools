# Evidence and claims: the session behind "the probe answers what WOULD be true"

The rule is `rules/evidence-and-claims.md`, section "The probe answers 'what WOULD be true'".

The probes were ~20 lines of `node --expose-gc -e` and ~25 lines of `hrtime` benchmark, neither
committed, under a minute each. One of them deleted a feature (the cache told in
`rules/mechanisms-earn-their-place.md`).

**The scoreboard.** Four claims reasoned to, four wrong:

- a module cycle that did not exist;
- a cost that ignored 88% of itself;
- a bound described as safe that was 134 MB;
- a worst case reported as typical.

Four things measured, four right, two of them cross-checked two ways. Not one reasoned magnitude
survived, and not one measured one failed.

## The rule failing to fire on a character budget (2026-12-11)

Two estimates in one session, both of what a rules change would do to the always-on budget, both
made before reading the passages involved, both high:

- moving the session-close habit into its own rule: estimated at a few hundred characters net; it
  cost ~2,050;
- a set of moves for a consolidation pass: estimated to free ~1,900; it freed ~1,050, because half
  the passages turned out, once read, to be worked examples that must stay.

**Each was a decision turning on a number, which is the rule's trigger, and `wc -c` on the passages
would have taken seconds.** The likely reason it didn't fire: every example in the rule is about
the cost of machinery (memory, latency, a bound), so a character count didn't register as a
magnitude to measure. No rule text was changed for this. **Revisit if it happens a third time:**
then the trigger's wording needs to name sizes and counts of our own artifacts, not only runtime
costs.

## The ticket that exists only because a grep matched

Moved from the rule's "A vacuous read is worse than a vacuous test" in the 2026-12-11 consolidation.

**Proof from that same session:** one real bug ticket exists only because a grep happened to match — a search for three names hit, and the trail led to a snapshot test pinning the wrong output. The *adjacent* search, against schema dumps, used a bad pattern and returned zero. Same session, same kind of pattern, same kind of file. Had the matching side also used quoted identifiers, I'd have concluded "nothing reads these" and moved on — vacuous test still green, bug not *undetected* but **unconceived**. A quoting convention in a regex was the difference between that ticket existing and not.

## Positive controls beyond tests, confirmed (2026-12-28)

Ky, unprompted: *"your habit of always ensuring a positive control (for **everything** not just
when writing tests) is working very well [...] helps to save you time, helps with my own confidence
in our work."* The instances from that one afternoon, none of them a test:

- **A CI failure that "looks like us".** Running the failing test on the base branch, then again
  with the suspected cutoff widened, turned a suspicion into a confirmed cause in minutes: the test
  passed only with the wider cutoff. Without the second run the cause would have been an inference.
- **A search that silently didn't run.** A loop over 558 remote branches looking for a file printed
  nothing, including for the branch known to hold it. That known branch was the control: the loop
  was broken (a zsh quirk), and the rerun found the one expected hit. The conclusion happened to
  stand, but before the control it was a broken search's zero.
- **A text search across branches** paired each target string with one known to exist everywhere,
  so "absent from these branches" meant something.
- **A new lint script** was run first on a file known to contain the warning it exists to show.
- **A probe's own failures.** Simulating a later date failed 16 tests; reading one showed its dates
  were relative to today, so the failures came from the probe, not from time.

**Why it matters to him, not only to accuracy:** a claim that arrives with its control is one he
can accept without re-deriving it. That is the confidence half, and it compounds over a session.
