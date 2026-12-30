"""REQ-023: Choose line colours

A user comparing runs can choose the colour of each run's line.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Each run on a comparison graph starts with a different colour.
2. The user can change any line's colour.
3. Lines are also told apart by something other than colour (a label or line style), for users
   who cannot distinguish the colours.
"""
import support


class Req023ChooseLineColours(support.RequirementTest):

    def setUp(self):
        super().setUp()
        first = support.make_run("Lysozyme, 20 C", public=True)
        second = support.make_run("Lysozyme, 60 C", public=True)
        self.response = self.client.get("/cdspec/multi/%d/%d/" % (first.pk, second.pk))

    @support.in_browser("test_browser_comparison")
    def test_ac1_each_run_starts_with_a_different_colour(self):
        """AC 1: checked in a real browser."""

    def test_ac2_page_has_a_control_for_changing_a_lines_colour(self):
        """AC 2: the comparison page has a colour chooser."""
        self.assertPageMatches(self.response, r"(?i)choose the run to recolou?r")

    @support.manual("M-023-2")
    def test_ac2_changing_a_colour_changes_the_line(self):
        """AC 2: a person changes a line's colour in the browser."""

    def test_ac3_lines_can_be_told_apart_without_colour(self):
        """AC 3: the comparison page offers marker shapes and line styles as well as colours."""
        self.assertPageMatches(self.response, r"(?i)marker shapes")
        self.assertPageMatches(self.response, r"(?i)line styles")

    @support.in_browser("test_browser_comparison")
    def test_ac3_lines_differ_by_more_than_colour_when_first_drawn(self):
        """AC 3: checked in a real browser."""
