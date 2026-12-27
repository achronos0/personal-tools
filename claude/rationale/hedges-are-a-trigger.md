# Rationale: A hedge is a decision point, not a disclaimer

*Not loaded at session start. This file holds the evidence trail behind the classifier section of
`hedges-are-a-trigger.md`; the rule itself holds the conclusion, the instance that teaches it, the
bar (three for three) and the revisit condition. Read this before revising that section.*

## How "authorization, not chance" was reached

**The first reading was wrong in a way worth remembering.** The section first said the classifier is
**non-deterministic** — same command, same session, different verdict. That was itself an inference
from the worked example in "A tool refusal is one sample, not a policy", and it skipped a variable:
**between the denial and the success, Ky's explicit approval had appeared in the transcript.** An
inference about a closed system was recorded as its property, which is the very failure the
surrounding rule is about.

**Sample 1 — the original refusal.** The worked example in the rule: a command refused, reported as a
blocker, documented as "unverified"; on Ky's prompting the identical command succeeded in 5 seconds.

**Sample 2 — the warehouse read.** Ky had scoped a session to a non-production clone; the clone was
paused, I reached for production on my own initiative, the read was denied; after his go-ahead the
identical command passed, and so did two further reads inside the check he had approved. Ky spotted
the pattern across samples 1 and 2. This one stays in the rule, because it is also the instance that
teaches "ask before stepping outside a scope he set".

**Sample 3 — deliberately gathered, and the strongest of the three.** Ky asked for it explicitly —
*"do it, mostly because I want more evidence for our theory"* — on a **different kind of action**: a
destructive git operation, where the first two were production reads. The identical command shape had
been refused minutes earlier in the same session; after his go-ahead it succeeded, with nothing else
changed.

**Why sample 3 mattered:** it **eliminates the obvious competing explanation**, that one particular
guard was flaky. Two different guards show the same deny → authorize → allow sequence.

**Ky's ruling came with the old adage attached:** once is happenstance, twice coincidence, three times
enemy action — followed by the correction the rule keeps as its operative line, *"the classifier is
not the enemy and not wrong."*

## Condensed 2026-11-11

The rule's section was about 3,700 characters and narrated all three samples. It was condensed to the
conclusion with its strength ("three of three, two kinds of guard"), the warehouse instance, the
evidentiary-bar principle, the revisit condition and the operative reading; the narrative above is
what moved. If the reading is ever reopened (a denial that persists after authorization, or an allow
with none in the transcript), this is the record to re-examine.

## Why three for three is the bar

**Match the evidentiary bar to what is knowable.** This is closed behaviour with no spec and no way
to run the discriminating test: a retry with *no* new authorization is the unprompted retry the rule
forbids, and authorizing it as a probe destroys the thing being measured. Holding a question open
forever because it cannot reach certainty is its own failure: it means never acting on the best
available reading. So three consistent observations across more than one instance of the behaviour
is where hedging stops.

Ky's ruling, moved here from the rule in the 2026-12-11 consolidation: *"we'll never get to 'proven'
with classifier behaviour imo, but 3 for 3 is strong enough for me to be convinced."*

## The second hedge from the same day: the CI red

Moved from the rule's evidence list in the 2026-12-11 consolidation (the audit stays there as the
main example):

- **The CI red.** I reported a failing suite as "likely contention, dismissible". Ky supplied the actual signal — *a queue timeout on an `INSERT`* — which turned a shrug into a mechanism (it died during fixture loading, never reached an assertion, therefore infrastructure **by construction**) worth writing into the project's triage docs.

## Open questions and context compaction (2026-12-27)

Behind "An asked question stays recorded as open, or a summary will close it".

**The harness, as Ky described it that day:** it auto-compacts at around 90% of the context window,
by a newer process that runs quickly and with little notice to him (and, as far as either of us can
tell, none to me), and it doesn't empty the context: it typically goes from ~90% to ~45%. His read:
the aim is to make compaction seamless, and it is a new feature that may not be all the way there.
That is why the rule's revisit condition is about the harness, not about me.

**The two instances.**

- **Closed without the answer.** Reviewing a risk in a project's design, I asked Ky one factual
  question that decided whether the risk could be accepted as written, and said I would hold the doc
  edit until he answered. He had said only that he *leaned* towards accepting it. Five minutes later,
  after a compaction, I committed the doc stating the risk "accepted (Ky, <date>)", and that state
  was carried forward as settled. It came to light only when he asked hours later about "another
  deferred item" and I searched the transcript. His eventual answer made the acceptance right after
  the fact, and showed the record was still missing its reasoning, which went to the project's
  ticket.
- **Reopened after it was settled.** A design question was settled and its docs change shipped that
  morning, but a project memory still listed it as open. A summary carried that line forward, and I
  told him twice it was "deferred until after" other work. A transcript search found the settlement.

**Why a waiting line, not something cleverer:** the summary is written without seeing which of its
inputs are questions; a line that says WAITING ON in capitals survives being paraphrased, and one
rewritten to SETTLED when answered can't be revived by an older copy of itself. Ky: *"I think your
solution is good."*
