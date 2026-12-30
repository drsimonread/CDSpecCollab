"""REQ-012: Upload a run

A Student or Administrator can upload a data file from the spectrometer as a new run.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The upload page is offered only to account types allowed to upload (REQ-008).
2. The form asks for a title, who ran it, a description, the visibility (REQ-009), the data
   file, and the protein concentration, pathlength and number of amino acids.
3. A file in the instrument's export format is read completely: its header values, every data
   point and any extended data.
4. A file that is not in that format is refused with a message saying what is wrong, and no run
   is made.
5. After a successful upload the user sees the new run's page.
6. [Open question for the client: which file types? The SRS says "CSV or Text File" and "2
   document types"; the 2021 FAQ and the site accept only .csv.]
7. The protein concentration, the path length and the number of amino acids must each be greater
   than zero.
8. The run's page shows the file's extended data.
"""
import json

from django.core.files.uploadedfile import SimpleUploadedFile
from django.forms.models import model_to_dict
from django.urls import reverse
from django.utils import timezone

from cdspec.models import SpecRun

import support


class Req012UploadARun(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.url = reverse("cdspec:create")
        self.student = support.sign_in(self.client, "sam", support.STUDENT)

    def test_ac1_upload_page_opens_for_a_student(self):
        """AC 1: a Student gets the upload page."""
        self.assertEqual(self.client.get(self.url).status_code, 200)

    def test_ac1_upload_page_is_refused_to_a_public_account(self):
        """AC 1: a Public account is sent away from the upload page."""
        support.sign_in(self.client, "pat", support.PUBLIC)

        self.assertEqual(self.client.get(self.url).status_code, 302)

    def test_ac1_index_offers_upload_only_to_those_who_may(self):
        """AC 1: the index shows its Upload button to a Student, and not to a Public account."""
        as_student = self.client.get(reverse("cdspec:index"))
        support.sign_in(self.client, "pat", support.PUBLIC)
        as_public = self.client.get(reverse("cdspec:index"))

        self.assertPageHas(as_student, '"Upload"')
        self.assertPageLacks(as_public, '"Upload"')

    def test_ac2_form_asks_for_everything_the_requirement_lists(self):
        """AC 2: the form has a field for each item the requirement lists."""
        response = self.client.get(self.url)

        fields = (
            "run_title", "run_user", "run_description", "visible_student", "visible_public",
            "source_file", "protein_concentration", "pathlength", "number_of_amino_acids",
        )
        for field in fields:
            with self.subTest(field=field):
                self.assertPageHas(response, 'name="%s"' % field)

    def test_ac3_header_values_are_read(self):
        """AC 3: the run takes its date, units and number of points from the file's header."""
        self.client.post(self.url, support.upload_form())

        run = SpecRun.objects.get()
        # The site keeps times in UTC; localtime turns it back into the site's own time zone.
        self.assertEqual(timezone.localtime(run.run_date).strftime("%Y-%m-%d %H:%M:%S"), "2020-03-09 15:46:37")
        self.assertEqual(run.x_units, "NANOMETERS")
        self.assertEqual(run.y_units, "CD [mdeg]")
        self.assertEqual(run.y2_units, "HT [V]")
        self.assertEqual(run.y3_units, "ABSORBANCE")
        self.assertEqual(run.data_points, 5)

    def test_ac3_every_data_point_is_read(self):
        """AC 3: the run holds every point of the file, in order, with nothing changed."""
        self.client.post(self.url, support.upload_form())

        run = SpecRun.objects.get()
        self.assertEqual(run.data, [list(point) for point in support.SAMPLE_POINTS])

    # The site reads the lines after the data points and then throws them away.
    @support.not_yet_built
    def test_ac3_extended_data_is_kept(self):
        """AC 3: the lines after the data points (the extended data) are kept with the run."""
        self.client.post(self.url, support.upload_form())

        run = SpecRun.objects.get()
        everything_saved = json.dumps(model_to_dict(run, exclude=["source_file"]), default=str)
        self.assertIn("Accumulations", everything_saved)

    def test_ac3_upload_records_who_uploaded(self):
        """AC 3, with REQ-010: the run records the user who uploaded it."""
        self.client.post(self.url, support.upload_form())

        run = SpecRun.objects.get()
        self.assertEqual(run.upload_user, self.student)

    def test_ac4_file_in_another_format_is_refused_with_a_message(self):
        """AC 4: a .csv file that is not an instrument export makes no run, and a message says why."""
        shopping = SimpleUploadedFile("shopping.csv", b"item,price\r\neggs,3\r\nmilk,2\r\n", content_type="text/csv")

        response = self.client.post(self.url, support.upload_form(source_file=shopping), follow=True)

        self.assertEqual(SpecRun.objects.count(), 0)
        self.assertPageMatches(response, r"(?i)unable to parse file|format")

    def test_ac4_file_cut_short_is_refused(self):
        """AC 4: a file whose header promises more points than it holds makes no run."""
        short = support.instrument_text().replace("NPOINTS,5", "NPOINTS,50")
        cut_short = SimpleUploadedFile("cut-short.csv", short.encode("utf-8"), content_type="text/csv")

        self.client.post(self.url, support.upload_form(source_file=cut_short))

        self.assertEqual(SpecRun.objects.count(), 0)

    def test_ac4_file_that_is_not_csv_is_refused(self):
        """AC 4: a file with another extension makes no run."""
        picture = SimpleUploadedFile("spectrum.png", b"\x89PNG not a run", content_type="image/png")

        response = self.client.post(self.url, support.upload_form(source_file=picture))

        self.assertEqual(SpecRun.objects.count(), 0)
        self.assertIn("source_file", response.context["form"].errors)

    def test_ac5_user_is_sent_to_the_new_runs_page(self):
        """AC 5: after a successful upload the user is sent to the new run's page."""
        response = self.client.post(self.url, support.upload_form())

        run = SpecRun.objects.get()
        self.assertRedirects(response, reverse("cdspec:detail", args=[run.pk]), fetch_redirect_response=False)

    def test_ac5_user_sees_the_new_runs_page_when_students_may_see_it(self):
        """AC 5: a Student who ticks "visible to students" sees the page of the run just uploaded."""
        response = self.client.post(self.url, support.upload_form(visible_student="on"), follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertPageHas(response, "Lysozyme, 20 C")

    # A run uploaded with neither box ticked is visible only to
    # Administrators, so the Student who uploaded it is turned away from it.
    @support.not_yet_built
    def test_ac5_student_sees_the_page_of_their_own_hidden_run(self):
        """AC 5: a Student who ticks neither box still sees the page of the run just uploaded."""
        response = self.client.post(self.url, support.upload_form(), follow=True)

        self.assertPageHas(response, "Lysozyme, 20 C")
        self.assertPageLacks(response, "You do not have permission")

    @support.open_question("which file types: CSV only, or text files too?")
    def test_ac6_which_file_types(self):
        """AC 6: waits for the client."""
