"""Faults in the pages' own scripts.

Covers REQ-028, AC 1 (every page works in current browsers) as far as a
program can: a script that stops with an error is a page that does not
work. A person still does manual check M-028-1 for what only eyes can see.
To run these tests in another browser, see Tests/readme.md.
"""
from django.urls import reverse

import browser
import support


class BrowserScriptErrors(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.first = support.make_run("Lysozyme, 20 C", public=True, students=True)
        self.second = support.make_run("Lysozyme, 60 C", public=True, students=True)

    def assertNoScriptErrors(self, pages):
        for page in pages:
            with self.subTest(page=page):
                self.open(page)
                # Give the page's scripts a moment to fetch and draw.
                self.wait_until(
                    lambda: self.script("return document.readyState;") == "complete", "the page to finish loading"
                )
                self.assertEqual(self.script_errors(), [])

    def test_req028_ac1_public_pages_have_no_script_errors(self):
        """REQ-028, AC 1: no page a visitor can open writes a script error to the browser's console."""
        self.assertNoScriptErrors([
            reverse("home"),
            reverse("about"),
            reverse("cdspec:index"),
            reverse("cdspec:detail", args=[self.first.pk]),
            "/cdspec/multi/%d/%d/" % (self.first.pk, self.second.pk),
            reverse("account_login"),
            reverse("account_signup"),
            reverse("account_reset_password"),
        ])

    def test_req028_ac1_administrators_pages_have_no_script_errors(self):
        """REQ-028, AC 1: nor do the pages an Administrator uses."""
        self.sign_in("ann", support.ADMINISTRATOR)

        self.assertNoScriptErrors([
            reverse("cdspec:index"),
            reverse("cdspec:create"),
            reverse("cdspec:detail", args=[self.first.pk]),
            reverse("users:detail", args=["ann"]),
        ])
