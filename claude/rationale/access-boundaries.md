# Access boundaries: why the rule is a process, not a state

The rule is `rules/access-boundaries.md`. Moved from its opening in the 2026-12-11 consolidation:

It was first written as "I only ever get test/dev access". Then an audit on another machine found
production reads, a production feature-flag token and repo admin, all held as Ky. Not all of that is
removable: the access is his, and blocking me would block him. A rule that asserts a state the world
doesn't match is a false statement in the record — so the rule now keeps the process for the gap
(audit, trace, acknowledge, fix, build process) instead of asserting the ideal.
