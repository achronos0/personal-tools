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
