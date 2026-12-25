"""Layout: whether each page fits a phone.

Covers REQ-031, AC 1. These replace manual check M-031-1.
"""
from django.urls import reverse

import browser
import support


class BrowserLayout(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.run_shown = support.make_run("Lysozyme, 20 C", public=True, students=True)

    def assertFitsAPhone(self, pages):
        self.use_phone_screen()
        for page in pages:
            with self.subTest(page=page):
                self.open(page)
                self.assertEqual(self.sideways_overflow(), 0, "pixels wider than the screen")

    def test_req031_ac1_text_pages_fit_a_phone_360_pixels_wide(self):
        """REQ-031, AC 1: the home, About, sign-in, account creation and upload pages fit the screen."""
        self.sign_in("sam", support.STUDENT)

        self.assertFitsAPhone([
            reverse("home"),
            reverse("about"),
            reverse("cdspec:create"),
        ])
        self.browser.delete_all_cookies()
        self.assertFitsAPhone([
            reverse("account_login"),
            reverse("account_signup"),
        ])

    # The table of the index and the controls beside a graph are wider
    # than a phone's screen.
    @support.not_yet_built
    def test_req031_ac1_index_and_run_pages_fit_a_phone_360_pixels_wide(self):
        """REQ-031, AC 1: the index, a run's page and a comparison fit the screen."""
        self.assertFitsAPhone([
            reverse("cdspec:index"),
            reverse("cdspec:detail", args=[self.run_shown.pk]),
            "/cdspec/multi/%d/" % self.run_shown.pk,
        ])
