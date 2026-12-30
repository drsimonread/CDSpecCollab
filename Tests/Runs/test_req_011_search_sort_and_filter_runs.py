"""REQ-011: Search, sort and filter runs

A user can search the index, and sort and filter it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A search box narrows the index to runs whose title, description or "run by" name contains the
   text typed.
2. The index can be sorted by run date and by title.
3. [Open question for the client: how should runs be filtered by enzyme? Runs have no enzyme
   field at present.]
"""
from django.urls import reverse

import support


class Req011SearchSortAndFilterRuns(support.RequirementTest):

    def setUp(self):
        super().setUp()
        support.make_run("Lysozyme, 20 C", public=True, run_user="Ada Lovelace", run_description="Stock sample.")
        support.make_run("Buffer only", public=True, run_user="Grace Hopper", run_description="Baseline for lysozyme.")
        support.make_run("Taq polymerase", public=True, run_user="Ada Lovelace", run_description="Stock sample.")

    def test_ac1_search_finds_a_run_by_the_start_of_its_title(self):
        """AC 1: searching finds a run by how its title begins, whatever its capitals."""
        self.assertEqual(support.index_titles(self.client, search="TAQ"), ["Taq polymerase"])

    def test_ac1_search_finds_runs_by_the_start_of_the_run_by_name(self):
        """AC 1: searching finds runs by how the name of the person who ran them begins."""
        self.assertEqual(support.index_titles(self.client, search="grace"), ["Buffer only"])

    # The search matches only the beginning of a title or a name; the
    # requirement asks for text anywhere in it.
    @support.not_yet_built
    def test_ac1_search_finds_text_in_the_middle_of_a_title(self):
        """AC 1: searching finds a run by a word from the middle of its title."""
        self.assertEqual(support.index_titles(self.client, search="polymerase"), ["Taq polymerase"])

    @support.not_yet_built
    def test_ac1_search_finds_text_in_the_middle_of_the_run_by_name(self):
        """AC 1: searching finds runs by the surname of the person who ran them."""
        self.assertEqual(support.index_titles(self.client, search="hopper"), ["Buffer only"])

    # The search looks at the columns of the index, and the description is
    # not one of them.
    @support.not_yet_built
    def test_ac1_search_finds_text_in_the_description(self):
        """AC 1: searching finds a run by a word that is only in its description."""
        found = support.index_titles(self.client, search="baseline")

        self.assertEqual(found, ["Buffer only"])

    def test_ac2_index_can_be_sorted_by_title(self):
        """AC 2: sorting by title puts the runs in alphabetical order, and the reverse."""
        forwards = support.index_titles(self.client, order_by="run_title", descending=False)
        backwards = support.index_titles(self.client, order_by="run_title", descending=True)

        self.assertEqual(forwards, ["Buffer only", "Lysozyme, 20 C", "Taq polymerase"])
        self.assertEqual(backwards, ["Taq polymerase", "Lysozyme, 20 C", "Buffer only"])

    @support.not_yet_built
    def test_ac2_index_can_be_sorted_by_run_date(self):
        """AC 2: the index has a run date column to sort by (see REQ-010)."""
        response = self.client.get(reverse("cdspec:index"))

        self.assertPageMatches(response, r"(?i)run date|run_date")

    @support.open_question("how should runs be filtered by enzyme? Runs have no enzyme field")
    def test_ac3_filter_by_enzyme(self):
        """AC 3: waits for the client."""
