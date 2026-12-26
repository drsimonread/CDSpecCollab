"""REQ-015: Delete a run

An administrator can delete a run.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The run's page offers "Delete" only to administrators.
2. Deleting asks for confirmation first.
3. A deleted run no longer appears in the index, in graphs or at its old address.
4. A user who may not delete a run is returned to the run's page, with a message.
"""
from django.urls import reverse

from cdspec.models import SpecRun

import support


class Req015DeleteARun(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.run = support.make_run("Lysozyme, 20 C", students=True, public=True)
        self.page = reverse("cdspec:detail", args=[self.run.pk])
        self.url = reverse("cdspec:delete", args=[self.run.pk])

    def test_ac1_runs_page_offers_delete_to_an_administrator(self):
        """AC 1: an Administrator's view of the run has the Delete control."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.assertPageHas(self.client.get(self.page), self.url)

    def test_ac1_runs_page_does_not_offer_delete_to_a_student(self):
        """AC 1: a Student's view of the run has no Delete control."""
        support.sign_in(self.client, "sam", support.STUDENT)

        self.assertPageLacks(self.client.get(self.page), self.url)

    def test_ac1_students_attempt_to_delete_changes_nothing(self):
        """AC 1: a Student who sends the delete request anyway deletes nothing."""
        support.sign_in(self.client, "sam", support.STUDENT)

        self.client.post(self.url)

        self.assertTrue(SpecRun.objects.filter(pk=self.run.pk).exists())

    def test_ac2_delete_control_asks_for_confirmation(self):
        """AC 2: the Delete control asks "are you sure?" before sending."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.assertPageMatches(self.client.get(self.page), r"confirm\(")

    @support.in_browser("test_browser_run_page")
    def test_ac2_cancelling_the_confirmation_deletes_nothing(self):
        """AC 2: checked in a real browser."""

    def test_ac3_deleted_run_is_gone_from_the_index_and_its_address(self):
        """AC 3: after deletion the run is not in the index, and its address is not found."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.client.post(self.url)

        self.assertEqual(support.index_titles(self.client), [])
        self.assertEqual(self.client.get(self.page).status_code, 404)

    def test_ac3_deleted_run_is_gone_from_graphs(self):
        """AC 3: after deletion a comparison that names the run is not found."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)
        number = self.run.pk

        self.client.post(self.url)

        self.assertEqual(self.client.get("/cdspec/multi/%d/" % number).status_code, 404)
