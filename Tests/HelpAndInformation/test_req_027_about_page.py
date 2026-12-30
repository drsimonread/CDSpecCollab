"""REQ-027: About page

A user can open an About page that says what the system is, whose it is and how its parts fit
together.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every page links to the About page.
2. It names the project and Dr. Sherrer, and gives a short tour of the index, the run page,
   graphs and uploading.
"""
from django.urls import reverse

import support


class Req027AboutPage(support.RequirementTest):

    def test_ac1_every_page_links_to_the_about_page(self):
        """AC 1: the home, index and sign-in pages each link to the About page."""
        about = reverse("about")

        for page in (reverse("home"), reverse("cdspec:index"), reverse("account_login")):
            with self.subTest(page=page):
                self.assertPageHas(self.client.get(page), 'href="%s"' % about)

    def test_ac2_names_the_project_and_dr_sherrer(self):
        """AC 2: the About page names the project and Dr. Sherrer."""
        response = self.client.get(reverse("about"))

        self.assertPageHas(response, "CD Spec")
        self.assertPageHas(response, "Dr. Sherrer")

    def test_ac2_gives_a_tour_of_the_site(self):
        """AC 2: the About page talks about the index, a run's page, graphs and uploading."""
        response = self.client.get(reverse("about"))

        for subject in (r"(?i)\bindex\b", r"(?i)detailed view", r"(?i)graph", r"(?i)upload"):
            with self.subTest(subject=subject):
                self.assertPageMatches(response, subject)
