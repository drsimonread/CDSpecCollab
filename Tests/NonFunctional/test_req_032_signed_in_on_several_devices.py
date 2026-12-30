"""REQ-032: Signed in on several devices at once

A user can be signed in on more than one device at the same time.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Signing in on a second device does not sign the user out on the first.
"""
from django.test import Client
from django.urls import reverse

import support


class Req032SignedInOnSeveralDevices(support.RequirementTest):

    def test_ac1_second_sign_in_does_not_end_the_first(self):
        """AC 1: after signing in on a second device, the first is still signed in."""
        support.make_user("ada")
        details = {"login": "ada@example.com", "password": "correct horse battery"}
        laptop = Client()
        phone = Client()

        laptop.post(reverse("account_login"), details)
        phone.post(reverse("account_login"), details)

        # A page that only a signed-in user can open.
        own_page = reverse("users:detail", args=["ada"])
        self.assertEqual(laptop.get(own_page).status_code, 200)
        self.assertEqual(phone.get(own_page).status_code, 200)
