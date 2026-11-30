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
