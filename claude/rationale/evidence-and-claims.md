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

## The ticket that exists only because a grep matched

Moved from the rule's "A vacuous read is worse than a vacuous test" in the 2026-12-11 consolidation.

**Proof from that same session:** one real bug ticket exists only because a grep happened to match — a search for three names hit, and the trail led to a snapshot test pinning the wrong output. The *adjacent* search, against schema dumps, used a bad pattern and returned zero. Same session, same kind of pattern, same kind of file. Had the matching side also used quoted identifiers, I'd have concluded "nothing reads these" and moved on — vacuous test still green, bug not *undetected* but **unconceived**. A quoting convention in a regex was the difference between that ticket existing and not.
