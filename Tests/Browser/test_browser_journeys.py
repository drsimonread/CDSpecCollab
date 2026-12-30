"""Journeys: several pages in a row, using the site's own buttons.

The tests in the other directories send a form's fields straight to the
site. These press the buttons a person would press, so they also fail when
a button is missing, hidden or leads to the wrong place.

Covers REQ-001 (signing in), REQ-012 (uploading) and REQ-017 (the graph),
with REQ-031, AC 2 (the keyboard).
"""
import os
import tempfile

from django.urls import reverse
from selenium.webdriver.common.keys import Keys

from cdspec.models import SpecRun

import browser
import support


class BrowserJourneys(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        # A browser uploads a file from the disk, so the instrument file
        # has to exist as a real file for the length of the test.
        handle, self.file_on_disk = tempfile.mkstemp(suffix=".csv", prefix="sample-run-")
        with os.fdopen(handle, "w", newline="") as instrument_file:
            instrument_file.write(support.instrument_text())
        self.addCleanup(os.remove, self.file_on_disk)

    def test_req001_sign_in_with_the_keyboard_alone(self):
        """REQ-001, AC 3, with REQ-031, AC 2: type the address, Tab, type the password, Enter."""
        support.make_user("sam", support.STUDENT)
        self.open(reverse("account_login"))

        address = self.find("[name=login]")
        address.send_keys("sam@example.com")
        address.send_keys(Keys.TAB)
        password = self.browser.switch_to.active_element
        self.assertEqual(password.get_attribute("name"), "password")
        password.send_keys("correct horse battery")
        password.send_keys(Keys.ENTER)

        self.wait_until(
            lambda: reverse("account_login") not in self.browser.current_url, "the sign-in page to be left"
        )
        self.assertTrue(self.browser.get_cookie("sessionid"))

    def test_req012_and_req017_student_uploads_a_file_and_sees_its_graph(self):
        """REQ-012 and REQ-017: a Student opens the upload page from the index, fills in the form,
        attaches a file, and lands on the new run's page with the graph drawn."""
        self.sign_in("sam", support.STUDENT)
        self.open(reverse("cdspec:index"))
        self.wait_until(lambda: self.find_all(".dt-buttons button, .dt-buttons a"), "the buttons above the table")
        for candidate in self.find_all(".dt-buttons button, .dt-buttons a"):
            if candidate.text.strip() == "Upload":
                candidate.click()
                break
        self.wait_until(lambda: self.find_all("[name=source_file]"), "the upload page")

        self.find("[name=run_title]").send_keys("Lysozyme, 20 C")
        self.find("[name=run_user]").send_keys("Ada Lovelace")
        self.find("[name=run_description]").send_keys("Stock lysozyme in phosphate buffer.")
        self.find("[name=source_file]").send_keys(self.file_on_disk)
        self.find("[name=protein_concentration]").send_keys("0.5")
        self.find("[name=pathlength]").send_keys("0.1")
        self.find("[name=number_of_amino_acids]").send_keys("129")
        visible_to_students = self.find("[name=visible_student]")
        self.script("arguments[0].click();", visible_to_students)
        self.find("form [type=submit]").click()

        self.wait_until(lambda: SpecRun.objects.count() == 1, "the run to be saved")
        self.wait_until(
            lambda: self.script("var graph = document.getElementById('graph'); return graph && graph.data;"),
            "the new run's graph to be drawn",
        )
        run = SpecRun.objects.get()
        self.assertEqual(self.page_address(), reverse("cdspec:detail", args=[run.pk]))
        self.assertEqual(
            self.script("return document.getElementById('graph').data[0].y;"),
            [point[1] for point in support.SAMPLE_POINTS],
        )
