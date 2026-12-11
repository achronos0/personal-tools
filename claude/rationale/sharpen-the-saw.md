# Sharpen the saw: where the rule came from

The rule is `rules/sharpen-the-saw.md`.

## It was a habit before it was a rule

The end-of-work retrospective started happening once the working rules were formalised, without any
rule asking for it. Asked whether one did, a search of `rules/`, `rationale/` and the README for
retro, wrap-up, sharpen, post-mortem and session-end wording found only incidental hits ("retrofit",
"in retrospect", "sharpens"); a positive control on a phrase known to be present matched. It had
emerged from three rules pointing the same way:

- `praise-is-a-spec.md`'s recap test, *does this change what we do next time?*, which made the end
  of a piece of work the natural place to ask it;
- the closing ticket comment in `verbosity-and-nuance.md`, whose reason ("the last moment anyone has
  all of it in their head") fits a session as well as a ticket;
- the memory instructions to record confirmed approaches as well as corrections.

Ky named the practice as worth keeping and gave it Covey's name. It was written down because an
emergent habit is exactly what `praise-is-a-spec.md` says gets shed first under pressure, and a
retrospective at the end of a long session is the textbook case.

## Why it is its own rule, not part of the ticket rule

The first draft (PR #7, first commit) widened the closing-ticket rule to cover sessions, on the
argument "same moment, same reason". Ky pushed back that it was a different principle, with the
session wrap-up as only its first applied instance. He was right: the two share a trigger but not a
purpose. The ticket comment records the work for its future reader and changes nothing about us; the
retrospective changes how we work and leaves the product alone. **A shared trigger is not a shared
principle** — the mirror case of "a unification is a refactor, not a bridge". The draft was reverted
in the same PR, and the recap-symmetry section of `praise-is-a-spec.md`, which had always been about
retrospectives, moved here.
