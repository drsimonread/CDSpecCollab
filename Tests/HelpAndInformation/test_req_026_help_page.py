"""REQ-026: Help page

A user can open a help page that explains how to use the database.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every page links to the help page.
2. It explains, in steps, how to find a run, upload a run, graph runs and manage an account.
"""
import re

from django.urls import reverse

import support


def help_link_on(response):
    """The address of the link called "Help" on a page, or None."""
    link = re.search(r'(?is)<a[^>]*href="([^"]+)"[^>]*>\s*Help\b', support.page_text(response))
    return link.group(1) if link else None


class Req026HelpPage(support.RequirementTest):
    """The site has an About page that explains some of this, and no page or
    link called Help."""

    @support.not_yet_built
    def test_ac1_every_page_links_to_the_help_page(self):
        """AC 1: the home, About, index and sign-in pages each have a "Help" link."""
        for page in (reverse("home"), reverse("about"), reverse("cdspec:index"), reverse("account_login")):
            with self.subTest(page=page):
                self.assertIsNotNone(help_link_on(self.client.get(page)), 'no link called "Help"')

    @support.not_yet_built
    def test_ac2_help_explains_the_four_tasks_in_steps(self):
        """AC 2: the help page explains finding, uploading, graphing and accounts, in numbered steps."""
        link = help_link_on(self.client.get(reverse("home")))
        self.assertIsNotNone(link, 'the home page has no link called "Help"')

        help_page = self.client.get(link)

        self.assertPageMatches(help_page, r"<ol")
        for task in (r"(?i)upload", r"(?i)graph", r"(?i)account", r"(?i)search|find"):
            with self.subTest(task=task):
                self.assertPageMatches(help_page, task)
