"""REQ-002: Try again after a failed sign-in

A visitor whose sign-in fails can try again, up to a limit.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. After a failed attempt the sign-in form is shown again, ready for another try.
2. [Open question for the client: is there a limit on attempts, and what happens when it is
   reached? The Fall 2020 SRS suggested "possible 3 retry limit"; later versions say only that
   the user can try again; the site at present limits only the administration page (5 failures,
   then 30 minutes).]
"""
from django.urls import reverse

import support


class Req002TryAgainAfterAFailedSignIn(support.RequirementTest):

    def test_ac1_form_is_ready_for_another_try(self):
        """AC 1: after a wrong password, a second attempt with the right one signs in."""
        support.make_user("ada")
        url = reverse("account_login")

        first = self.client.post(url, {"login": "ada@example.com", "password": "a wrong password"})
        self.client.post(url, {"login": "ada@example.com", "password": "correct horse battery"})

        self.assertPageMatches(first, r'<input[^>]*type="password"')
        self.assertIn("_auth_user_id", self.client.session)

    @support.open_question("is there a limit on attempts, and what happens when it is reached?")
    def test_ac2_limit_on_attempts(self):
        """AC 2: waits for the client."""
