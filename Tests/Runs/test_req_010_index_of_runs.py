"""REQ-010: Index of runs

A user can see a table of the runs they are allowed to see, and open or select runs from it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The index lists one run per row, with at least its title, who ran it, the run date and the
   upload date.
2. It lists only runs the user's account type may see (REQ-008, REQ-009).
3. Choosing a run's title opens that run's page (REQ-017).
4. Several rows can be selected at once, to compare them (REQ-021).
5. A user's index also lists the runs that user uploaded, whoever else may see them. (Assumed
   from the site as built; to be confirmed with the client.)
"""
from django.urls import reverse

import support


class Req010IndexOfRuns(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.uploader = support.make_user("grace", support.STUDENT)
        self.run = support.make_run("Lysozyme, 20 C", uploaded_by=self.uploader, public=True, run_user="Ada Lovelace")
        support.make_run("Private run")

    def test_ac1_one_row_for_each_run_with_title_who_ran_it_and_upload_date(self):
        """AC 1: a run's row has its title, who ran it and the upload date."""
        rows = support.index_rows(self.client)

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["run_title"], "Lysozyme, 20 C")
        self.assertEqual(rows[0]["run_user"], "Ada Lovelace")
        self.assertTrue(rows[0]["upload_date"])

    # The index's columns are the title, "Run by", "Uploaded By", the upload
    # date and the number of data points: the date of the run is not there.
    @support.not_yet_built
    def test_ac1_index_has_a_column_for_the_run_date(self):
        """AC 1: the index has a column for the date of the run."""
        response = self.client.get(reverse("cdspec:index"))

        self.assertPageMatches(response, r"(?i)run date|run_date")

    def test_ac2_lists_only_runs_the_user_may_see(self):
        """AC 2: a Student's index has public and student runs, and not the private one."""
        support.make_run("Student run", students=True)
        support.sign_in(self.client, "sam", support.STUDENT)

        self.assertEqual(sorted(support.index_titles(self.client)), ["Lysozyme, 20 C", "Student run"])

    def test_ac3_a_runs_title_leads_to_its_page(self):
        """AC 3: the address the index builds for a title opens that run's page."""
        # The index's script builds the link as /cdspec/ followed by the run's number.
        response = self.client.get("/cdspec/%d" % self.run.pk, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertPageHas(response, "Lysozyme, 20 C")

    def test_ac4_index_has_the_multi_graph_button(self):
        """AC 4: the index offers the multi-graph button."""
        response = self.client.get(reverse("cdspec:index"))

        self.assertPageHas(response, "Multi-Graph")

    @support.in_browser("test_browser_index")
    def test_ac4_several_rows_can_be_selected(self):
        """AC 4: checked in a real browser."""
