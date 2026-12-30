"""REQ-006: Reset a forgotten password

A user who has forgotten their password can set a new one through a link sent to their email
address.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The sign-in page has a "Forgot password" link to a page with one field, for an email address.
2. After the form is submitted, the page says that an email has been sent, below the field,
   whether or not the address belongs to an account.
3. The email contains a link that lets the user choose a new password, once.
4. [Open question: how long the link stays valid.]
"""
import re

from django.core import mail
from django.urls import reverse

import support


def link_in(email):
    """The first web address in an email, as a path the test client can open."""
    address = re.search(r"https?://[^/\s]+(/\S+)", email.body)
    return address.group(1)


class Req006ResetAForgottenPassword(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.user = support.make_user("ada")
        self.url = reverse("account_reset_password")

    def test_ac1_sign_in_page_links_to_the_reset_page(self):
        """AC 1: the sign-in page has a "Forgot password" link."""
        response = self.client.get(reverse("account_login"))

        self.assertPageMatches(response, r'(?is)href="%s"[^>]*>\s*Forgot' % self.url)

    def test_ac1_reset_page_has_one_field_for_an_email_address(self):
        """AC 1: the reset form asks for an email address and nothing else."""
        page = support.page_text(self.client.get(self.url))
        form = re.search(r'<form[^>]*password_reset.*?</form>', page, re.S).group(0)
        fields = re.findall(r'<input[^>]*type="(?!hidden|submit)[^"]*"[^>]*name="([^"]+)"', form)

        self.assertEqual(fields, ["email"])

    def test_ac2_same_answer_whether_or_not_the_address_has_an_account(self):
        """AC 2: the page says an email was sent, for a known address and for an unknown one."""
        known = self.client.post(self.url, {"email": "ada@example.com"}, follow=True)
        unknown = self.client.post(self.url, {"email": "nobody@example.com"}, follow=True)

        self.assertPageMatches(known, r"(?i)sent")
        self.assertEqual(known.redirect_chain, unknown.redirect_chain)
        self.assertEqual(known.templates[0].name, unknown.templates[0].name)

    @support.manual("M-006-2")
    def test_ac2_message_appears_below_the_field(self):
        """AC 2: a person checks where the message appears."""

    def test_ac3_link_in_the_email_lets_the_user_choose_a_new_password(self):
        """AC 3: the emailed link leads to a form that changes the password."""
        self.client.post(self.url, {"email": "ada@example.com"})
        self.assertEqual(mail.outbox[0].to, ["ada@example.com"])

        form_page = self.client.get(link_in(mail.outbox[0]), follow=True)
        self.client.post(
            form_page.request["PATH_INFO"],
            {"password1": "a brand new password", "password2": "a brand new password"},
        )

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("a brand new password"))

    def test_ac3_link_works_only_once(self):
        """AC 3: after the password is changed, the same link no longer offers the form."""
        self.client.post(self.url, {"email": "ada@example.com"})
        link = link_in(mail.outbox[0])
        form_page = self.client.get(link, follow=True)
        self.client.post(
            form_page.request["PATH_INFO"],
            {"password1": "a brand new password", "password2": "a brand new password"},
        )

        second_visit = self.client.get(link, follow=True)

        self.assertTrue(second_visit.context["token_fail"])

    @support.open_question("how long does the link stay valid?")
    def test_ac4_how_long_the_link_lasts(self):
        """AC 4: waits for an answer."""
