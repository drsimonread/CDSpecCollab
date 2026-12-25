"""The index of runs, as the browser draws it.

The index page arrives as an empty table, and a script fills it in. The
tests in Tests/Runs ask the site the question that script asks; these read
the table the script actually draws, and press its buttons.

Covers REQ-010 (the index), REQ-011 (searching and sorting), REQ-012, AC 1
(the Upload button) and REQ-021, AC 1 (choosing runs to compare), with
REQ-031, AC 2 (the keyboard). These replace manual check M-010-4.
"""
from django.urls import reverse
from selenium.webdriver.common.keys import Keys

import browser
import support


class BrowserIndex(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.lysozyme = support.make_run("Lysozyme, 20 C", public=True, run_user="Ada Lovelace")
        self.taq = support.make_run("Taq polymerase", public=True, run_user="Grace Hopper")
        support.make_run("Private run")

    def open_index(self):
        self.open(reverse("cdspec:index"))
        self.wait_until(lambda: len(self.titles()) > 0, "the table to be filled in")

    def titles(self):
        """The titles in the table, top to bottom."""
        return [link.text for link in self.find_all("#table-view tbody td a[href^='/cdspec/']:not([href*='uploadedby'])")]

    def tick(self, run):
        self.find('input.multigraph-select[value="%d"]' % run.pk).click()

    def ticked(self):
        """The numbers of the runs whose boxes are ticked."""
        return sorted(int(box.get_attribute("value")) for box in self.find_all("input.multigraph-select:checked"))

    def button(self, label):
        """The button above the table with this label, or None."""
        for candidate in self.find_all(".dt-buttons button, .dt-buttons a"):
            if candidate.text.strip() == label:
                return candidate
        return None

    def test_req010_ac1_and_ac2_table_has_a_row_for_each_run_the_visitor_may_see(self):
        """REQ-010, AC 1 and 2: the drawn table lists the public runs, with who ran each, and not the private one."""
        self.open_index()

        self.assertEqual(sorted(self.titles()), ["Lysozyme, 20 C", "Taq polymerase"])
        table = self.find("#table-view").text
        self.assertIn("Ada Lovelace", table)
        self.assertNotIn("Private run", table)

    def test_req010_ac3_choosing_a_title_opens_the_runs_page(self):
        """REQ-010, AC 3: clicking a title in the table opens that run's page."""
        self.open_index()

        self.find("#table-view tbody a[href='/cdspec/%d']" % self.taq.pk).click()

        self.wait_until(lambda: self.find_all("#graph"), "the run's page")
        self.assertEqual(self.page_address(), reverse("cdspec:detail", args=[self.taq.pk]))
        self.assertIn("Taq polymerase", self.find("body").text)

    def test_req011_ac1_typing_in_the_search_box_narrows_the_table(self):
        """REQ-011, AC 1: typing in the search box leaves only the matching run."""
        self.open_index()

        self.find("#table-view_filter input").send_keys("taq")

        self.wait_until(lambda: self.titles() == ["Taq polymerase"], "the table to show only the match")

    def test_req011_ac2_choosing_the_title_heading_sorts_by_title(self):
        """REQ-011, AC 2: clicking the title column's heading puts the runs in alphabetical order."""
        self.open_index()
        title_heading = "#table-view thead th:nth-child(2)"

        # One click sorts one way and the next click the other, so we click
        # until the heading says the order is ascending.
        def sorted_ascending():
            if self.find(title_heading).get_attribute("aria-sort") == "ascending":
                return True
            self.find(title_heading).click()
            return False

        self.wait_until(sorted_ascending, "the title column to be sorted upwards")

        self.wait_until(
            lambda: self.titles() == ["Lysozyme, 20 C", "Taq polymerase"], "the runs in alphabetical order"
        )

    def test_req012_ac1_upload_button_is_drawn_only_for_those_who_may_upload(self):
        """REQ-012, AC 1: a Student has an Upload button, and it opens the upload page; a Public account has none."""
        self.sign_in("pat", support.PUBLIC)
        self.open_index()
        self.assertIsNone(self.button("Upload"))

        self.browser.delete_all_cookies()
        self.sign_in("sam", support.STUDENT)
        self.open_index()
        self.button("Upload").click()

        self.wait_until(lambda: self.find_all("[name=source_file]"), "the upload page")

    def test_req021_ac1_ticking_two_runs_and_multi_graph_opens_one_graph(self):
        """REQ-010, AC 4, and REQ-021, AC 1: tick two rows, press Multi-Graph, and one graph has a line for each."""
        self.open_index()

        self.tick(self.lysozyme)
        self.tick(self.taq)
        self.button("Multi-Graph").click()

        self.wait_until(
            lambda: self.script("var graph = document.getElementById('graph'); return graph && graph.data && graph.data.length;") == 2,
            "a graph with two lines",
        )
        names = self.script("return document.getElementById('graph').data.map(function (line) { return line.name; });")
        self.assertEqual(sorted(names), ["Lysozyme, 20 C", "Taq polymerase"])

    def test_req010_ac4_ticked_rows_stay_ticked_through_a_search(self):
        """REQ-010, AC 4: rows ticked before a search are still ticked when the search is cleared."""
        self.open_index()
        self.tick(self.lysozyme)
        self.tick(self.taq)
        search = self.find("#table-view_filter input")

        search.send_keys("taq")
        self.wait_until(lambda: self.titles() == ["Taq polymerase"], "the search to take effect")
        search.clear()
        search.send_keys(" ", Keys.BACK_SPACE)
        self.wait_until(lambda: len(self.titles()) == 2, "the whole table to come back")

        self.assertEqual(self.ticked(), sorted([self.lysozyme.pk, self.taq.pk]))

    def test_req031_ac2_a_row_can_be_ticked_with_the_keyboard(self):
        """REQ-031, AC 2: the Space key ticks the box that has the focus."""
        self.open_index()
        box = self.find('input.multigraph-select[value="%d"]' % self.taq.pk)

        box.send_keys(Keys.SPACE)

        self.assertEqual(self.ticked(), [self.taq.pk])
