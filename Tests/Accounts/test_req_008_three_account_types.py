"""REQ-008: Three account types with different permissions

The system gives each account one of three types (Public, Student or Administrator), and the
type decides what its user may do.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A Public account can search, view, graph and download runs that are visible to the public,
   and nothing else.
2. A Student account can do the same for runs visible to students, and can upload runs.
3. An Administrator account can view, upload, edit, delete and download every run, and manage
   accounts.
4. A page or action the user's type does not allow is refused with a message, including when its
   address is typed in directly.
5. [Open question for the client: may a Student edit runs? The account-type requirements
   (2.8.1.2) say Students can edit; the upload requirements (2.6.1, 2.6.2) say upload and edit
   are "admin only"; the 2021 FAQ says only an administrator can edit, even the uploader's own
   run.]
6. [Open question for the client: can a visitor who is not signed in see public runs, or is a
   Public account needed?]
7. A newly installed copy of the site has the Student and Administrator account types, without
   anybody making them by hand.
"""
from django.urls import reverse

from cdspec.models import SpecRun

import support


class Req008ThreeAccountTypes(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.for_everyone = support.make_run("Public run", public=True)
        self.for_students = support.make_run("Student run", students=True)
        self.for_administrators = support.make_run("Private run")

    def can_open(self, run):
        """True when the signed-in user is shown this run's page."""
        return self.client.get(reverse("cdspec:detail", args=[run.pk])).status_code == 200

    def edit(self, run, title):
        """Try to change a run's title."""
        return self.client.post(reverse("cdspec:edit", args=[run.pk]), {
            "run_title": title, "run_description": run.run_description,
        })

    # -- AC 1: Public --

    def test_ac1_public_account_sees_only_public_runs(self):
        """AC 1: a Public account finds and opens public runs, and no others."""
        support.sign_in(self.client, "pat", support.PUBLIC)

        self.assertEqual(support.index_titles(self.client), ["Public run"])
        self.assertTrue(self.can_open(self.for_everyone))
        self.assertFalse(self.can_open(self.for_students))
        self.assertFalse(self.can_open(self.for_administrators))

    def test_ac1_public_account_cannot_upload_edit_or_delete(self):
        """AC 1: a Public account's attempts to upload, edit and delete change nothing."""
        support.sign_in(self.client, "pat", support.PUBLIC)

        self.client.post(reverse("cdspec:create"), support.upload_form())
        self.edit(self.for_everyone, "Changed by Pat")
        self.client.post(reverse("cdspec:delete", args=[self.for_everyone.pk]))

        self.assertEqual(SpecRun.objects.count(), 3)
        self.assertFalse(SpecRun.objects.filter(run_title="Changed by Pat").exists())

    # -- AC 2: Student --

    def test_ac2_student_sees_public_and_student_runs(self):
        """AC 2: a Student finds and opens public and student runs, and no others."""
        support.sign_in(self.client, "sam", support.STUDENT)

        self.assertEqual(sorted(support.index_titles(self.client)), ["Public run", "Student run"])
        self.assertTrue(self.can_open(self.for_everyone))
        self.assertTrue(self.can_open(self.for_students))
        self.assertFalse(self.can_open(self.for_administrators))

    def test_ac2_student_can_upload(self):
        """AC 2: a Student's upload makes a run."""
        support.sign_in(self.client, "sam", support.STUDENT)

        self.client.post(reverse("cdspec:create"), support.upload_form())

        self.assertEqual(SpecRun.objects.count(), 4)

    def test_ac2_student_cannot_delete(self):
        """AC 2 and 3: deleting is for Administrators only."""
        support.sign_in(self.client, "sam", support.STUDENT)

        self.client.post(reverse("cdspec:delete", args=[self.for_students.pk]))

        self.assertEqual(SpecRun.objects.count(), 3)

    # -- AC 3: Administrator --

    def test_ac3_administrator_sees_every_run(self):
        """AC 3: an Administrator finds and opens every run."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.assertEqual(
            sorted(support.index_titles(self.client)), ["Private run", "Public run", "Student run"]
        )
        self.assertTrue(self.can_open(self.for_administrators))

    def test_ac3_administrator_can_upload_edit_and_delete(self):
        """AC 3: an Administrator's upload, edit and delete all take effect."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        self.client.post(reverse("cdspec:create"), support.upload_form(run_title="Uploaded by Ann"))
        self.edit(self.for_everyone, "Changed by Ann")
        self.client.post(reverse("cdspec:delete", args=[self.for_students.pk]))

        titles = sorted(run.run_title for run in SpecRun.objects.all())
        self.assertEqual(titles, ["Changed by Ann", "Private run", "Uploaded by Ann"])

    def test_ac3_administrator_can_manage_accounts(self):
        """AC 3: an Administrator can open the list of users in the administration site."""
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        response = self.client.get(reverse("admin:users_user_changelist"))

        self.assertEqual(response.status_code, 200)

    # -- AC 4: refusals --

    def test_ac4_typing_a_hidden_runs_address_is_refused_with_a_message(self):
        """AC 4: a Public account that types a private run's address is sent away with a message."""
        support.sign_in(self.client, "pat", support.PUBLIC)

        response = self.client.get(reverse("cdspec:detail", args=[self.for_administrators.pk]), follow=True)

        self.assertPageLacks(response, "Private run")
        self.assertPageMatches(response, r"(?i)do not have permission")

    def test_ac4_typing_the_upload_address_is_refused_with_a_message(self):
        """AC 4: a Public account that types the upload page's address is sent away with a message."""
        support.sign_in(self.client, "pat", support.PUBLIC)

        response = self.client.get(reverse("cdspec:create"), follow=True)

        self.assertPageMatches(response, r"(?i)do not have permission")

    @support.open_question("may a Student edit runs? The sources disagree")
    def test_ac5_whether_a_student_may_edit(self):
        """AC 5: waits for the client."""

    @support.open_question("can a visitor who is not signed in see public runs?")
    def test_ac6_whether_a_visitor_sees_public_runs(self):
        """AC 6: waits for the client."""
