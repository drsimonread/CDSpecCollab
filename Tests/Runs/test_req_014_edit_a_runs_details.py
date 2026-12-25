"""REQ-014: Edit a run's details

An administrator can correct a run's title, description and visibility after it has been
uploaded.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The run's page offers "Edit" only to account types allowed to edit (REQ-008).
2. The title, description and visibility can be changed; the measured data cannot.
3. The change is shown on the run's page and in the index straight away.
"""
from django.urls import reverse

import support


class Req014EditARunsDetails(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.run = support.make_run("Lysozyme, 20 C", students=True, public=True)
        self.page = reverse("cdspec:detail", args=[self.run.pk])
        self.url = reverse("cdspec:edit", args=[self.run.pk])

    def test_ac1_runs_page_offers_edit_to_an_administrator(self):
        """AC 1: an Administrator's view of the run has the Edit control."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.assertPageHas(self.client.get(self.page), self.url)

    def test_ac1_runs_page_does_not_offer_edit_to_a_public_account(self):
        """AC 1: a Public account's view of the run has no Edit control."""
        support.sign_in(self.client, "pat", support.PUBLIC)

        self.assertPageLacks(self.client.get(self.page), self.url)

    def test_ac2_title_description_and_visibility_can_be_changed(self):
        """AC 2: an edit changes the title, the description and both visibility choices."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.client.post(self.url, {"run_title": "Lysozyme, 25 C", "run_description": "Corrected temperature."})

        self.run.refresh_from_db()
        self.assertEqual(self.run.run_title, "Lysozyme, 25 C")
        self.assertEqual(self.run.run_description, "Corrected temperature.")
        self.assertFalse(self.run.visible_student)
        self.assertFalse(self.run.visible_public)

    def test_ac2_measured_data_cannot_be_changed(self):
        """AC 2: data sent with an edit is ignored."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.client.post(self.url, {
            "run_title": self.run.run_title, "run_description": self.run.run_description,
            "data": "[[1, 2, 3, 4]]", "data_points": "1", "y_units": "INVENTED",
        })

        self.run.refresh_from_db()
        self.assertEqual(self.run.data, [list(point) for point in support.SAMPLE_POINTS])
        self.assertEqual(self.run.data_points, 5)
        self.assertEqual(self.run.y_units, "CD [mdeg]")

    def test_ac3_change_is_shown_on_the_runs_page_and_in_the_index(self):
        """AC 3: straight after an edit, the run's page and the index show the new title."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.client.post(self.url, {
            "run_title": "Lysozyme, 25 C", "run_description": "Corrected.", "visible_public": "on",
        })

        self.assertPageHas(self.client.get(self.page), "Lysozyme, 25 C")
        self.assertEqual(support.index_titles(self.client), ["Lysozyme, 25 C"])
