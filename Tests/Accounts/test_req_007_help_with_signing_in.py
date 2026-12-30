"""REQ-007: Help with signing in

A visitor can open help about signing in from the sign-in page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The sign-in page has a "Help" link that works while signed out.
2. The help it opens covers creating an account, signing in with Google and resetting a
   password.
"""
import re

from django.urls import reverse

import support


def help_link_on(response):
    """The address of the link called "Help" on a page, or None."""
    link = re.search(r'(?is)<a[^>]*href="([^"]+)"[^>]*>\s*Help\b', support.page_text(response))
    return link.group(1) if link else None


class Req007HelpWithSigningIn(support.RequirementTest):

    @support.not_yet_built
    def test_ac1_sign_in_page_has_a_help_link_that_works_signed_out(self):
        """AC 1: the sign-in page has a "Help" link, and it opens without signing in."""
        link = help_link_on(self.client.get(reverse("account_login")))

        self.assertIsNotNone(link, 'the sign-in page has no link called "Help"')
        self.assertEqual(self.client.get(link).status_code, 200)

    @support.not_yet_built
    def test_ac2_help_covers_accounts_google_and_passwords(self):
        """AC 2: the help covers creating an account, Google sign-in and resetting a password."""
        link = help_link_on(self.client.get(reverse("account_login")))
        self.assertIsNotNone(link, 'the sign-in page has no link called "Help"')

        help_page = self.client.get(link)

        self.assertPageMatches(help_page, r"(?i)creat\w+ an account")
        self.assertPageMatches(help_page, r"(?i)google")
        self.assertPageMatches(help_page, r"(?i)(reset|forg[eo]t)\w* (your |a |the )?password")
