"""REQ-005: Sign in with a College Google account

A user with a St. Mary's College Google account can sign in with it instead of a password.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The sign-in page offers a button to sign in with Google.
2. A first sign-in with Google makes a Public account for that address without asking for a
   password.
3. Cancelling at Google returns the visitor to the sign-in page, signed out.
4. [Open question for the client: should Google sign-in be limited to smcm.edu addresses?]
"""
from django.urls import reverse

import support


class Req005SignInWithGoogle(support.RequirementTest):

    def test_ac1_sign_in_page_offers_google(self):
        """AC 1: the sign-in page has a link that starts a Google sign-in."""
        response = self.client.get(reverse("account_login"))

        self.assertPageHas(response, "/accounts/google/login/")

    @support.manual("M-005-2")
    def test_ac2_first_google_sign_in_makes_a_public_account(self):
        """AC 2: a person signs in with a Google account the site has not seen."""

    @support.manual("M-005-3")
    def test_ac3_cancelling_at_google_returns_signed_out(self):
        """AC 3: a person cancels at Google's page."""

    @support.open_question("should Google sign-in be limited to smcm.edu addresses?")
    def test_ac4_which_google_accounts(self):
        """AC 4: waits for the client."""
