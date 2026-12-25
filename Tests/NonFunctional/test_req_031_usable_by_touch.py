"""REQ-031: Usable by touch as well as mouse and keyboard

Every function can be used with a touchscreen, and with a keyboard and pointing device.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every page can be used at a width of 360 pixels without scrolling sideways.
2. Every control can be reached and operated by touch and by keyboard alone.
"""
from django.urls import reverse

import support


class Req031UsableByTouch(support.RequirementTest):

    # Without this line in a page's head, a phone draws the page as if it
    # were a wide screen and shrinks it, so it cannot fit 360 pixels.
    def test_ac1_every_page_tells_phones_to_use_their_own_width(self):
        """AC 1: every page has a "viewport" line, which a narrow layout needs."""
        run = support.make_run("Lysozyme, 20 C", public=True)
        pages = [
            reverse("home"),
            reverse("about"),
            reverse("cdspec:index"),
            reverse("cdspec:detail", args=[run.pk]),
            reverse("account_login"),
            reverse("account_signup"),
        ]

        for page in pages:
            with self.subTest(page=page):
                self.assertPageMatches(self.client.get(page), r'(?i)<meta[^>]*name="viewport"')

    @support.manual("M-031-1")
    def test_ac1_every_page_fits_a_width_of_360_pixels(self):
        """AC 1: a person checks each page at 360 pixels wide."""

    @support.manual("M-031-2")
    def test_ac2_every_control_works_by_touch_and_by_keyboard(self):
        """AC 2: a person uses the site by touch, and with the keyboard alone."""
