"""Tests for jira_markdown_guard.py. Run: python3 -I -B -m unittest discover -s claude/hooks"""

import json
import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jira_markdown_guard as guard  # noqa: E402

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jira_markdown_guard.py")
COMMENT = "mcp__claude_ai_Atlassian_MCP__addOrEditJiraIssueComment"


def comment(body, **extra):
    return {"tool_name": COMMENT, "tool_input": {"issueIdOrKey": "X-1", "commentBody": body, **extra}}


class Refused(unittest.TestCase):
    """Each check refuses its shape. Disabling a check must fail its test here."""

    def test_code_inside_bold_run_in_heading(self):
        # The two recorded incidents' shapes.
        self.assertIn("inside bold", guard.review(comment("**The `<meta>` tags move.** Then more.")))
        self.assertIn("inside bold", guard.review(comment("**Why (the reasoning `x.md` lacks)**\n\nBody.")))

    def test_code_inside_bold_mid_sentence(self):
        self.assertIsNotNone(guard.review(comment("Plain text, then **bold with `code` in it** here.")))

    def test_double_backtick_code_inside_bold(self):
        self.assertIsNotNone(guard.review(comment("**a ``x`y`` b**")))

    def test_wiki_heading(self):
        self.assertIn("wiki-markup heading", guard.review(comment("Intro\nh4. Findings\nBody")))

    def test_select_from(self):
        self.assertIn("SELECT", guard.review(comment("We ran SELECT count(*) FROM orders to check.")))

    def test_select_from_case_insensitive_and_inside_a_fence(self):
        self.assertIsNotNone(guard.review(comment("```\nselect a from b\n```")))

    def test_select_from_checked_in_html_bodies_too(self):
        self.assertIsNotNone(guard.review(comment("<p>SELECT x FROM y</p>", contentFormat="html")))

    def test_renamed_or_nested_body_field_is_still_checked(self):
        payload = {
            "tool_name": "mcp__claude_ai_Atlassian_MCP__executeWrite",
            "tool_input": {"name": "someOp", "inputs": {"fields": {"descriptionText": "**a `b` c**"}}},
        }
        self.assertIn("tool_input.inputs.fields.descriptionText", guard.review(payload))

    def test_every_problem_is_listed(self):
        reason = guard.review(comment("**a `b`**\nh2. X\nSELECT 1 FROM t"))
        self.assertEqual(reason.count("\n- "), 3)


class Allowed(unittest.TestCase):
    """The near misses pass, so the guard doesn't train anyone to ignore it."""

    def assertAllowed(self, body, **extra):
        self.assertIsNone(guard.review(comment(body, **extra)))

    def test_bold_and_code_side_by_side(self):
        self.assertAllowed("**Bold heading:** then `code` after, and **more bold** later.")

    def test_bold_pairs_with_code_between_them(self):
        self.assertAllowed("**one** `x` **two**")

    def test_asterisks_inside_code(self):
        self.assertAllowed("Use `**bold**` syntax, and `a ** b` for powers.")

    def test_unpaired_asterisks_inside_code_open_no_bold(self):
        # If `**` inside a code span toggled bold, `y` would read as code inside bold.
        self.assertAllowed("`x **` then `y` then `** z`")

    def test_code_inside_bold_within_a_fence_is_not_markdown(self):
        self.assertAllowed("```\n**a `b` c**\nh4. not a heading here\n```")

    def test_markdown_headings_and_plain_h_words(self):
        self.assertAllowed("## Findings\n### Detail\nhe said h4.x is a version")

    def test_select_and_from_on_different_lines(self):
        self.assertAllowed("Pick a value to select\nfrom the list below.")

    def test_selected_from_is_not_select(self):
        self.assertAllowed("Rows selected from the pack.")

    def test_html_bodies_skip_markdown_checks(self):
        self.assertAllowed("<p><strong>a <code>b</code></strong></p>\nh4. kept", contentFormat="html")

    def test_no_text_at_all(self):
        self.assertIsNone(guard.review({"tool_name": "x", "tool_input": {"issueIdOrKey": "X-1"}}))


class Script(unittest.TestCase):
    """End to end through stdin and stdout, as Claude Code runs it."""

    def run_script(self, payload):
        return subprocess.run(
            [sys.executable, "-I", "-B", SCRIPT], input=json.dumps(payload), capture_output=True, text=True
        )

    def test_denies_with_a_pretooluse_decision(self):
        result = self.run_script(comment("**a `b` c**"))
        self.assertEqual(result.returncode, 0, result.stderr)
        decision = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(decision["hookEventName"], "PreToolUse")
        self.assertEqual(decision["permissionDecision"], "deny")
        self.assertIn("nothing was sent", decision["permissionDecisionReason"])

    def test_allows_silently(self):
        result = self.run_script(comment("**fine** and `fine`"))
        self.assertEqual((result.returncode, result.stdout), (0, ""), result.stderr)

    def test_a_payload_it_cannot_read_fails_loudly(self):
        # With "onFailure": "block" a non-zero exit refuses the call.
        for bad in ("not json", json.dumps({"tool_name": "x"})):
            result = subprocess.run([sys.executable, "-I", "-B", SCRIPT], input=bad, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
