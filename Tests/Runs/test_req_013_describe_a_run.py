"""REQ-013: Describe a run in up to 2,000 characters

The person uploading a run can describe it in a text box that holds up to 2,000 characters.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The description box accepts 2,000 characters and no more, and says so.
2. The description is shown on the run's page.
"""
from django.urls import reverse

from cdspec.models import SpecRun

import support


class Req013DescribeARun(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.url = reverse("cdspec:create")
        support.sign_in(self.client, "sam", support.STUDENT)

    def test_ac1_description_of_2000_characters_is_accepted(self):
        """AC 1: a description of exactly 2,000 characters is accepted."""
        self.client.post(self.url, support.upload_form(run_description="d" * 2000))

        self.assertEqual(len(SpecRun.objects.get().run_description), 2000)

    def test_ac1_description_of_2001_characters_is_refused(self):
        """AC 1: one character more is refused, and no run is made."""
        response = self.client.post(self.url, support.upload_form(run_description="d" * 2001))

        self.assertEqual(SpecRun.objects.count(), 0)
        self.assertIn("run_description", response.context["form"].errors)

    def test_ac1_form_says_what_the_limit_is(self):
        """AC 1: the form tells the user the limit."""
        response = self.client.get(self.url)

        self.assertPageMatches(response, r"2,?000")

    def test_ac2_description_is_shown_on_the_runs_page(self):
        """AC 2: the run's page shows the description."""
        run = support.make_run("Lysozyme, 20 C", public=True, run_description="Stock lysozyme in phosphate buffer.")

        response = self.client.get(reverse("cdspec:detail", args=[run.pk]))

        self.assertPageHas(response, "Stock lysozyme in phosphate buffer.")
