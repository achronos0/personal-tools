# Long-running work: how the trigger got its shape

The rule is `rules/long-running-work.md`. It began with Ky's *"sometimes I might not care, but
sometimes it wastes precious minutes."* Its trigger was then too narrow twice, each time in a way
that looked reasonable from inside.

## 1. Gated on whether I had other work

The first version said: "if the only remaining work would touch the tree, just run it in the
foreground." Ky corrected it:

> "even when there's nothing you know of to be done that doesn't require the tree, I think
> backgrounding tests is the right call — it leaves us free to discuss other things, such as begin
> preparing for the next round of work. [...] odds are we can usefully occupy those minutes."

The mistake was treating the wait as mine to spend. The conversation is shared, and an idle terminal
blocks his side of it too.

## 2. Gated on the work being mine

The second version said "any suite or job", with test suites as every example and protecting the
working tree as its duties. On a second machine and then on this one, CI watches kept running in
the foreground: about eight in one session, each with a ten-minute timeout, until Ky noticed the
pattern recurring across machines. A wait on work happening elsewhere didn't read as a "job", and
the tree duties didn't apply to it, so the section seemed not to cover it.

What fixed the trigger was making it about the wait rather than the work, and adding tells that are
mechanical rather than judged: a raised timeout, `--watch` / `sleep` / an until-loop, a command whose
purpose is learning when something finishes. The raised timeout was present on nearly every one of
those calls; it was the signal I already had and didn't read.

## Why no hook

A hook that refused foreground `--watch` commands was considered and declined, by both of us. Ky:
*"to me that feels like forcing your behaviour, rather than working with you, you may have reason to
foreground waiting tasks in some cases."* The rule is a default with a stated exception (a reason I
can name), and the condition for revisiting a hook is in the rule: the tells still failing to fire.
