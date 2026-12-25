"""REQ-004: Give an account the Student or Administrator type

An administrator can give an account the Student or Administrator type.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. An administrator can change the account type of any account, and the change takes effect at
   that user's next page.
2. A user cannot change their own account type.
3. [Open question for the client: every SRS says the application "shall give a user a key for
   student or admin creation", while the 2021 FAQ says an administrator grants the Student type
   on request. Is a key (a code entered at sign-up) still wanted, or is granting by an
   administrator enough?]
"""
from django.urls import reverse

import support


class Req004GiveAnAccountAType(support.RequirementTest):

    def test_ac1_administrator_can_choose_an_accounts_type(self):
        """AC 1: the administration site lets an administrator choose a user's group."""
        user = support.make_user("grace")
        support.sign_in(self.client, "ann", support.ADMINISTRATOR)

        response = self.client.get(reverse("admin:users_user_change", args=[user.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertPageHas(response, 'name="groups"')

    def test_ac1_change_takes_effect_at_the_users_next_page(self):
        """AC 1: a signed-in user who is made a Student can upload at once, without signing in again."""
        user = support.sign_in(self.client, "grace")
        before = self.client.get(reverse("cdspec:create"))

        support.set_account_type(user, support.STUDENT)
        after = self.client.get(reverse("cdspec:create"))

        self.assertEqual(before.status_code, 302)
        self.assertEqual(after.status_code, 200)

    def test_ac2_user_cannot_open_the_administration_site(self):
        """AC 2: a Student is turned away from the page where account types are changed."""
        user = support.sign_in(self.client, "grace", support.STUDENT)

        response = self.client.get(reverse("admin:users_user_change", args=[user.pk]))

        self.assertEqual(response.status_code, 302)

    def test_ac2_users_own_profile_form_cannot_change_the_type(self):
        """AC 2: sending a group with the user's own profile form changes nothing."""
        user = support.sign_in(self.client, "grace")
        administrators = user.groups.model.objects.get(name=support.ADMINISTRATOR)

        self.client.post(reverse("users:update"), {
            "name": "Grace", "groups": [administrators.pk], "is_staff": "on", "is_superuser": "on",
        })

        user.refresh_from_db()
        self.assertEqual(user.groups.count(), 0)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    @support.open_question("is a key entered at sign-up still wanted, or is granting by an administrator enough?")
    def test_ac3_key_for_student_or_administrator_accounts(self):
        """AC 3: waits for the client."""
