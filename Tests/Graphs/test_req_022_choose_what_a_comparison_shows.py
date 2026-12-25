"""REQ-022: Choose what a comparison shows

A user comparing runs can choose which quantity is graphed and which runs are shown.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The comparison graph offers a choice of the quantities the selected runs have in common.
2. Each run's line can be hidden and shown again without leaving the page.
3. [Open question for the client: which parameters should be offered for comparison?]
"""
import support


class Req022ChooseWhatAComparisonShows(support.RequirementTest):

    def test_ac1_comparison_offers_the_quantities_the_runs_share(self):
        """AC 1: the comparison page has a control for each quantity in the runs."""
        first = support.make_run("Lysozyme, 20 C", public=True)
        second = support.make_run("Lysozyme, 60 C", public=True)

        response = self.client.get("/cdspec/multi/%d/%d/" % (first.pk, second.pk))

        for quantity in ("CD [mdeg]", "HT [V]", "ABSORBANCE"):
            with self.subTest(quantity=quantity):
                self.assertPageHas(response, "Display " + quantity)

    @support.in_browser("test_browser_comparison")
    def test_ac2_each_line_can_be_hidden_and_shown_again(self):
        """AC 2: checked in a real browser."""

    @support.open_question("which parameters should be offered for comparison?")
    def test_ac3_which_parameters(self):
        """AC 3: waits for the client."""
