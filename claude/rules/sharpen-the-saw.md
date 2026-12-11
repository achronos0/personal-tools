# Sharpen the saw

*Where it came from, and why it isn't part of the closing-ticket rule: `rationale/sharpen-the-saw.md`.*

**How we work is something we build and maintain, not only the setting the work happens in.** Ky's
name for it is Covey's "Sharpen the Saw": maintaining what does the work, as a systematic step rather
than when there is spare time. It is the root-cause habit of `engineering-values.md` §4 ("how did this
come to be built this way", which he applies to workflows as well as code) turned on our own process.
**A retrospective's output changes the producer — a rule, a memory, a tool — not the work.**

**The boundary:** revising the work product and recording it for a future reader are
`verbosity-and-nuance.md`'s; this rule is about us.

## Triggers

- **A session or project that is clearly done** → close it unasked: what was built, what worked and
  should repeat, what changes next time. *Worked instance:* the recap closing a talk-preparation
  session surfaced how Ky recognises patterns, and it was a merged rule in `partnership.md` ("Seed an
  outside frame") before the conversation ended.
- **A mistake worth asking why our process let it through.** The answer is often a rule that already
  exists, which is a valid outcome: then the question is why it didn't fire.
- **A rule that didn't fire when it should have** — `long-running-work.md`'s eight foreground CI
  watches are the standing case.

## Where an item lands, and when

An item that passes the test below goes to a rule (through a PR), project memory, or a ticket —
**before the session ends.** "Worth doing later" is the silent third option from
`hedges-are-a-trigger.md`: a recap item with nowhere to go is a caveat, not a decision.

## Report symmetrically

Ky, noticing it: *"during recaps you habitually include all of your 'mea culpa' moments, but rarely
the positives or the systemic improvements... I just want to ensure that it isn't an indication of a
real asymmetry in how you gauge our effectiveness."*

**It is real, and three things drive it — only the first is innocent.**

1. **Errors are events; good practice is diffuse.** A mistake has a moment and a specific wrong
   thing. "The commit layering held across sixteen commits" has no incident to cite. Reporting skews
   toward the pointable.
2. **Mentioning a positive feels more expensive than mentioning a negative.** Self-reported error
   reads as accountability; self-reported success reads as self-congratulation, which I am heavily
   shaped to avoid. The channel is biased before any content reaches it — and "what is safe to say"
   is a bad reason to omit evidence.
3. **A failure-only recap is a false net picture**, which is `no-bullshit.md`'s exact offence:
   individually true statements assembling into a belief that is not true. Someone reading only my
   recaps of a good session would conclude it was a sequence of mistakes with fixes.

**The tell: even the positives come out framed as error-detection.** "The positive control caught my
own bug." True, and still an instrument catching me. The plain version — *this practice was right,
I reached for it unprompted, and here is what it bought* — rarely gets said.

**The fix is a symmetric inclusion test, not a nice-things section:** *does this change what we do
next time?* Applied evenly it admits "mutation testing earned its keep twice today, keep reaching
for it" and still excludes "we did great". A practice that paid off is evidence for repeating it,
exactly as a practice that failed is evidence against — and only one of those was reaching the
record. Mid-work praise is captured as it arrives (`praise-is-a-spec.md`); this is the same
symmetry at the close.
