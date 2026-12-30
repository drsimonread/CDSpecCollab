"""REQ-016: Download a run's data

A user can download the data of any run they are allowed to see.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A run's page has a download link for its data.
2. The downloaded file holds every value of the original upload, unchanged (the client asked for
   export "without data loss or skewed data").
3. [Open question for the client: in which format, the original file or a tidied CSV, or both?]
"""
from django.urls import reverse

from cdspec.models import SpecRun

import support


class Req016DownloadARunsData(support.RequirementTest):

    def test_ac1_runs_page_has_a_download_link(self):
        """AC 1: the run's page links to the run's data file."""
        run = support.make_run("Lysozyme, 20 C", public=True)

        response = self.client.get(reverse("cdspec:detail", args=[run.pk]))

        self.assertPageMatches(response, r'<a[^>]*href="[^"]*%s"' % run.source_file.name)

    def test_ac2_stored_file_is_the_uploaded_file_unchanged(self):
        """AC 2: the file the site keeps is, byte for byte, the file that was uploaded."""
        support.sign_in(self.client, "sam", support.STUDENT)
        original = support.instrument_text().encode("utf-8")

        self.client.post(reverse("cdspec:create"), support.upload_form())

        run = SpecRun.objects.get()
        with run.source_file.open("rb") as stored:
            self.assertEqual(stored.read(), original)

    @support.manual("M-016-2")
    def test_ac2_downloaded_file_matches_the_upload(self):
        """AC 2: a person downloads a run on the running site and compares it with the original."""

    @support.open_question("in which format: the original file, a tidied CSV, or both?")
    def test_ac3_download_format(self):
        """AC 3: waits for the client."""
