"""REQ-028: Works in current browsers with nothing to install

The system works in the current versions of Chrome, Firefox and Edge, with nothing for the user
to install.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every page works in the current versions of Google Chrome, Mozilla Firefox and Microsoft
   Edge.
2. No plug-in, driver or other installation is asked of the user.
3. [Open question for the client: Safari is named in the system requirements (3.2) but not in
   the delivery list (6).]
4. Every page works when the browser can reach the site and nothing else: the site serves its
   own script libraries. (Assumed from the site as built; to be confirmed with the client.)
"""
import support


class Req028WorksInCurrentBrowsers(support.RequirementTest):

    @support.manual("M-028-1")
    def test_ac1_every_page_works_in_chrome_firefox_and_edge(self):
        """AC 1: a person tries every page in each browser."""

    @support.manual("M-028-2")
    def test_ac2_nothing_has_to_be_installed(self):
        """AC 2: a person uses the site in a browser with no add-ons."""

    @support.open_question("Safari is named in the system requirements but not in the delivery list")
    def test_ac3_safari(self):
        """AC 3: waits for the client."""
