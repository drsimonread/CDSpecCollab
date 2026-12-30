"""REQ-001: Sign in with a username and password

A visitor with an account can sign in from a sign-in page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The sign-in page is reachable from every page while the visitor is signed out.
2. It has a field for the account name (or email address) and a field for the password.
3. Correct details sign the user in and show the index of runs.
4. Wrong details leave the visitor on the sign-in page with a message that does not say which of
   the two was wrong.
"""
from django.urls import reverse

import support


class Req001SignIn(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.user = support.make_user("ada")
        self.url = reverse("account_login")

    def details(self, **changes):
        """The sign-in form, filled in correctly. Pass a field by name to change it."""
        data = {"login": "ada@example.com", "password": "correct horse battery"}
        data.update(changes)
        return data

    def signed_in(self):
        """True when the test client has a signed-in session."""
        return "_auth_user_id" in self.client.session

    def test_ac1_sign_in_page_is_reachable_from_every_page(self):
        """AC 1: while signed out, the home, About and index pages link to the sign-in page."""
        for page in (reverse("home"), reverse("about"), reverse("cdspec:index")):
            with self.subTest(page=page):
                self.assertPageHas(self.client.get(page), 'href="%s"' % self.url)

    def test_ac2_form_has_an_account_field_and_a_password_field(self):
        """AC 2: the page has a field for the email address and one for the password."""
        response = self.client.get(self.url)

        self.assertPageHas(response, 'name="login"')
        self.assertPageMatches(response, r'<input[^>]*type="password"[^>]*name="password"')

    def test_ac3_correct_details_sign_the_user_in(self):
        """AC 3: the right email address and password start a session."""
        self.client.post(self.url, self.details())

        self.assertTrue(self.signed_in())

    # After signing in, the site shows the home page, not the index of runs.
    @support.not_yet_built
    def test_ac3_user_then_sees_the_index_of_runs(self):
        """AC 3: after signing in, the user is taken to the index of runs."""
        response = self.client.post(self.url, self.details())

        self.assertRedirects(response, reverse("cdspec:index"), fetch_redirect_response=False)

    def test_ac4_wrong_details_leave_the_visitor_on_the_sign_in_page(self):
        """AC 4: a wrong password signs nobody in and shows the form again."""
        response = self.client.post(self.url, self.details(password="a wrong password"))

        self.assertFalse(self.signed_in())
        self.assertEqual(response.status_code, 200)
        self.assertPageHas(response, 'name="login"')

    def test_ac4_message_does_not_say_which_detail_was_wrong(self):
        """AC 4: a wrong password and an unknown email address get the same message."""
        wrong_password = self.client.post(self.url, self.details(password="a wrong password"))
        unknown_address = self.client.post(self.url, self.details(login="nobody@example.com"))

        self.assertTrue(wrong_password.context["form"].non_field_errors())
        self.assertEqual(
            wrong_password.context["form"].non_field_errors(),
            unknown_address.context["form"].non_field_errors(),
        )
