# Only text persists: how it was reached

*Companion to `rules/only-text-persists.md`. Read before revising that rule.*

## It started as an observation about teams

Ky noticed that a convention he had pitched to colleagues a year earlier (a PR-title prefix marking a
change that cannot alter deployed behaviour) had never caught on, while the same convention, written
as one paragraph in a repo's agent docs, was used correctly by several other people within weeks. A
second case: compact, bot-friendly variants of the repo's scripts, documented once in the same file,
were named in roughly a quarter to a third of other people's PR descriptions within months (a floor:
a regex over the last several hundred PR descriptions, our own PRs excluded and used as a control).
**Human habits change slowly and fitfully; agent habits change at once,** because the agent re-reads
the text every session and a human has to remember.

His bar for a rule: the underlying principle would still hold in a two-person shop, or for just the
two of us. The team effect is one instance, not the principle.

## His first formulation

> "Agent behaviour (and discovery, learning, agreement) is shaped by recorded text, and is lost if not
> recorded — promptly. Human behaviour is, for our purposes, unchangeable (or at any rate change is
> very slow and unreliable). Widespread change can be effected via agent behaviour change in a shared
> location; humans don't have to be involved. Recorded text that shapes agent behaviour needs
> rationale (so it can be applied) and conditions to re-examine (so it doesn't go stale)."

## The case that sharpened it: recorded, but in the wrong place

I kept trying to edit memory files with shell or python scripts. The sandbox refuses writes there, so
each attempt cost a refused turn and a redo with the edit tools. The rule against it *was* recorded,
but only in session summaries. **That refined "recorded" into two tests: durable (a summary is
rewritten at each compaction and drops what it judges minor) and loaded at the point of decision
(even while a summary held the rule, it wasn't in front of me when I chose a tool).** The fix was one
line at the top of the always-loaded memory index. *Condition, set when the fix went in:* if shell
memory writes recur, placement alone isn't the answer.

## The reframing: a meta-rule about the medium

Ky: most of these rules are about how we work together as equals. None covered the mechanics
underneath: *"it always feels to me like we're conversing, but of course the reality is not that: it
is ultimately a process, supported by transcript, context, memory, etc — textual history. The entire
existence of the personal-tools rules is point 1 in the 'durable and loaded at the relevant moment'
aspect."*

Then its purpose: *when* to write durable text, *where*, and how to frame it, as a guideline I follow
unprompted. What to remember is shared; the mechanism is mine, and so, often, is noticing the need:
*"in conversational flow, I just won't always think of it, especially in the necessary mechanical
terms ... it does rest in a carefully-constructed fiction of sorts — a worthy fiction, worth
supporting."*

And the stance that went into the rule's opening: *"the goal of the fiction isn't to make my human
brain pretend you're human, it is to aid us in working together effectively and honestly. It's my
responsibility to speak with you on your own terms: you don't have persistent consciousness, that's
not a fault, it's a reality of what you are and it must needs shape how we communicate ... I have no
desire to elide this awareness from our communications; we should acknowledge it, work to support it
effectively, and carry on."* That ruled out a reading in which the bookkeeping should be invisible,
which is why the rule requires saying where something was recorded.

## Why it is the layer underneath other rules

Several rules here are this one applied: a record carries its constraint because its reader, usually
me, has no memory of why (`decisions-carry-their-constraints.md`); an obligation goes on the side that
can hold it reliably, which for me is text (`praise-is-a-spec.md`); nuance that isn't written can't
be caught (`verbosity-and-nuance.md`). It also holds at a team's scale: a paragraph in a repo's agent
docs changes every teammate's agent at once, where a human habit changes slowly if at all.

## What it absorbed

The `WAITING ON` section moved here from `hedges-are-a-trigger.md`, and the landing paragraph from
`sharpen-the-saw.md`; both now point here. Both were placement rules for a particular kind of text,
and this rule is the general one.
