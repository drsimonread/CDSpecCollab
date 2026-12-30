"""REQ-009: Choose who can see a run

The person uploading a run chooses whether it is visible to the public, to students only, or to
administrators only.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The upload form has a choice for "visible to students" and one for "visible to the public";
   both are off unless chosen.
2. A run visible to neither is listed, shown, graphed and downloaded only for administrators.
3. An administrator can change a run's visibility afterwards (REQ-014).
"""
import re

from django.urls import reverse

from cdspec.models import SpecRun

import support


class Req009ChooseWhoCanSeeARun(support.RequirementTest):

    def test_ac1_upload_form_has_both_choices_and_both_are_off(self):
        """AC 1: the form has the two visibility choices, neither ticked."""
        support.sign_in(self.client, "sam", support.STUDENT)

        page = support.page_text(self.client.get(reverse("cdspec:create")))

        for choice in ("visible_student", "visible_public"):
            with self.subTest(choice=choice):
                box = re.search(r'<input[^>]*name="%s"[^>]*>' % choice, page)
                self.assertIsNotNone(box, "the form has no %s choice" % choice)
                self.assertNotIn("checked", box.group(0))

    def test_ac1_run_uploaded_without_choosing_is_visible_to_neither(self):
        """AC 1: a run uploaded with neither box ticked is hidden from students and the public."""
        support.sign_in(self.client, "sam", support.STUDENT)

        self.client.post(reverse("cdspec:create"), support.upload_form())

        run = SpecRun.objects.get()
        self.assertFalse(run.visible_student)
        self.assertFalse(run.visible_public)

    def test_ac2_hidden_run_is_listed_and_shown_only_for_administrators(self):
        """AC 2: a run visible to neither is not listed or shown for a Student."""
        run = support.make_run("Private run")
        support.sign_in(self.client, "sam", support.STUDENT)

        listed = support.index_titles(self.client)
        shown = self.client.get(reverse("cdspec:detail", args=[run.pk]))

        self.assertEqual(listed, [])
        self.assertEqual(shown.status_code, 302)

    # Asking for a comparison of one hidden run makes the site crash for a
    # Student (it has no runs left to draw and does not check).
    @support.not_yet_built
    def test_ac2_hidden_run_is_not_graphed_for_a_student(self):
        """AC 2: a Student who asks for a graph of a hidden run is sent away, with no error."""
        run = support.make_run("Private run")
        support.sign_in(self.client, "sam", support.STUDENT)

        response = self.client.get("/cdspec/multi/%d/" % run.pk)

        self.assertEqual(response.status_code, 302)

    @support.manual("M-009-2")
    def test_ac2_hidden_runs_file_is_downloaded_only_by_administrators(self):
        """AC 2: a person tries the file's address behind a real web server while signed out."""

    def test_ac3_administrator_can_change_visibility_afterwards(self):
        """AC 3: editing a run can make it visible to the public."""
        run = support.make_run("Private run")
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.client.post(reverse("cdspec:edit", args=[run.pk]), {
            "run_title": run.run_title, "run_description": run.run_description, "visible_public": "on",
        })

        run.refresh_from_db()
        self.assertTrue(run.visible_public)
        self.assertFalse(run.visible_student)
