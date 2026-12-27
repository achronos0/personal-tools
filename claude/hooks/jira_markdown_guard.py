#!/usr/bin/env python3
"""PreToolUse hook: refuse Jira writes whose markdown Jira will mangle or refuse.

Claude writes Jira text through the Atlassian MCP with `contentFormat: "markdown"`,
which the server converts to Jira's document format. Some shapes don't survive that,
and a note in memory telling Claude to avoid them failed more than once: the note
wasn't in view at the moment of writing. A check at the tool call doesn't depend on
attention. See README.md, "Hooks".

Checks, each a shape with no legitimate use in a Jira body:

1. A code span inside bold (`**The `x` moves.**`). The converter closes the bold
   before the code span, so the rest of the phrase renders plain.
2. A wiki-markup heading (`h4. Title`). In markdown mode it renders as literal text.
3. SELECT ... FROM on one line. A web application firewall in front of the API
   refuses the request with a bare 403. The rule's exact pattern is unknown, so this
   check is case-insensitive and may refuse plain English ("select an item from the
   list"); rephrasing costs less than diagnosing a 403.

Checks 1 and 2 apply to markdown bodies only; check 3 applies to every string.

Not checked: fenced code blocks, reported to mangle on an earlier connector
version and never re-tested. Add a check once someone sees it happen again.

Input: the hook's JSON on stdin. Every string anywhere in `tool_input` is checked,
so a renamed body field can't slip past. Output: a PreToolUse deny decision naming
each problem, or nothing (allow). A crash exits non-zero; configure the hook with
`"onFailure": "block"` so a broken check refuses rather than waves calls through.
"""

import json
import re
import sys

WIKI_HEADING = re.compile(r"^\s{0,3}h[1-6]\.\s")
SQL_SHAPE = re.compile(r"\bselect\b[^\n]{0,200}?\bfrom\b", re.IGNORECASE)
FENCE = re.compile(r"^\s{0,3}(```|~~~)")
SNIPPET = 80


def code_inside_bold(line):
    """True if a `**bold**` span on this line contains a code span."""
    in_code = 0  # length of the backtick run that opened the current code span
    in_bold = False
    code_seen_in_bold = False
    i = 0
    while i < len(line):
        if line[i] == "`":
            run = len(line[i:]) - len(line[i:].lstrip("`"))
            if not in_code:
                in_code = run
                if in_bold:
                    code_seen_in_bold = True
            elif run == in_code:
                in_code = 0
            i += run
            continue
        if not in_code and line.startswith("**", i):
            if in_bold and code_seen_in_bold:
                return True
            in_bold = not in_bold
            code_seen_in_bold = False
            i += 2
            continue
        i += 1
    return False


def problems_in(text, markdown):
    """Yield (line number, kind, the offending line) for each problem in text."""
    for match in SQL_SHAPE.finditer(text):
        line_no = text.count("\n", 0, match.start()) + 1
        yield line_no, "sql", match.group(0)
    if not markdown:
        return
    in_fence = False
    for line_no, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if code_inside_bold(line):
            yield line_no, "bold", line
        if WIKI_HEADING.match(line):
            yield line_no, "heading", line


def strings_in(value, path="tool_input"):
    """Yield (path, string) for every string anywhere in a JSON value."""
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from strings_in(item, f"{path}.{key}")
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from strings_in(item, f"{path}[{index}]")


def is_markdown(tool_input):
    """Markdown unless some contentFormat in the input says otherwise."""
    formats = [s for p, s in strings_in(tool_input) if p.endswith(".contentFormat")]
    return all(f == "markdown" for f in formats)


FIXES = {
    "bold": "a code span inside bold: Jira closes the bold before the code span. "
    "Move the code out of the bold phrase, or don't bold it.",
    "heading": "a wiki-markup heading: in markdown mode it renders as literal text. "
    "Use ## / ### / ####.",
    "sql": "SELECT ... FROM on one line: the firewall in front of the API answers "
    "with a 403. Describe the query, or split the keywords across lines.",
}


def review(payload):
    """Return the deny reason for a hook payload, or None to allow."""
    tool_input = payload.get("tool_input")
    if not isinstance(tool_input, dict):
        raise ValueError("hook payload has no tool_input object")
    markdown = is_markdown(tool_input)
    found = []
    for path, text in strings_in(tool_input):
        if path.endswith(".contentFormat"):
            continue
        for line_no, kind, excerpt in problems_in(text, markdown):
            excerpt = excerpt.strip()
            if len(excerpt) > SNIPPET:
                excerpt = excerpt[:SNIPPET] + "…"
            found.append(f"- {path}, line {line_no}: {FIXES[kind]}\n  {excerpt}")
    if not found:
        return None
    return (
        "Jira markdown guard (personal-tools/claude/hooks) refused this call; "
        "nothing was sent. Fix and retry:\n" + "\n".join(found)
    )


def main():
    payload = json.load(sys.stdin)
    reason = review(payload)
    if reason is None:
        return
    json.dump(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        },
        sys.stdout,
    )


if __name__ == "__main__":
    main()
