"""REQ-003: Create an account

A visitor can create an account from an account creation page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The account creation page is reachable from the sign-in page.
2. It asks for an email address and a password, and asks for the password twice.
3. If the two passwords differ, no account is made and a message says so.
4. The new account must confirm its email address through a link sent to that address before it
   can sign in.
5. A new account has the Public account type (REQ-008).
"""
import re

from django.contrib.auth import get_user_model
from django.core import mail
from django.urls import reverse

import support


def sign_up_form(**changes):
    """The account creation form, filled in. Pass a field by name to change it."""
    data = {
        "email": "grace@example.com",
        "username": "grace",
        "password1": "correct horse battery",
        "password2": "correct horse battery",
    }
    data.update(changes)
    return data


def link_in(email):
    """The first web address in an email, as a path the test client can open."""
    address = re.search(r"https?://[^/\s]+(/\S+)", email.body)
    return address.group(1)


class Req003CreateAnAccount(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.url = reverse("account_signup")

    def try_to_sign_in(self):
        self.client.post(
            reverse("account_login"), {"login": "grace@example.com", "password": "correct horse battery"}
        )
        return "_auth_user_id" in self.client.session

    def test_ac1_creation_page_is_reachable_from_the_sign_in_page(self):
        """AC 1: the sign-in page links to the account creation page."""
        response = self.client.get(reverse("account_login"))

        self.assertPageHas(response, 'href="%s"' % self.url)

    def test_ac2_asks_for_an_email_address_and_the_password_twice(self):
        """AC 2: the form has an email field and two password fields."""
        response = self.client.get(self.url)

        for field in ("email", "password1", "password2"):
            with self.subTest(field=field):
                self.assertPageHas(response, 'name="%s"' % field)

    def test_ac3_passwords_that_differ_make_no_account(self):
        """AC 3: with two different passwords, no account is made and a message says so."""
        response = self.client.post(self.url, sign_up_form(password2="something else entirely"))

        self.assertFalse(get_user_model().objects.filter(username="grace").exists())
        self.assertIn("password2", response.context["form"].errors)

    def test_ac4_a_link_is_sent_to_the_email_address(self):
        """AC 4: creating an account sends one email, to the address given."""
        self.client.post(self.url, sign_up_form())

        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["grace@example.com"])

    def test_ac4_account_cannot_sign_in_before_the_link_is_used(self):
        """AC 4: before the address is confirmed, signing in does not work."""
        self.client.post(self.url, sign_up_form())

        self.assertFalse(self.try_to_sign_in())

    def test_ac4_account_can_sign_in_after_the_link_is_used(self):
        """AC 4: after the link in the email is used, signing in works."""
        self.client.post(self.url, sign_up_form())
        link = link_in(mail.outbox[0])

        # Opening the link shows a "Confirm" button; pressing it sends the form.
        self.client.get(link)
        self.client.post(link)

        self.assertTrue(self.try_to_sign_in())

    def test_ac5_new_account_has_the_public_type(self):
        """AC 5: a new account belongs to no group, and may not upload, edit or delete."""
        self.client.post(self.url, sign_up_form())
        user = get_user_model().objects.get(username="grace")

        self.assertEqual(user.groups.count(), 0)
        self.assertFalse(user.is_staff)
        for permission in support.ADMINISTRATOR_PERMISSIONS:
            with self.subTest(permission=permission):
                self.assertFalse(user.has_perm("cdspec." + permission))
