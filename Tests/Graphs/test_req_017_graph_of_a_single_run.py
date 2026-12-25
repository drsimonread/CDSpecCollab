"""REQ-017: Graph of a single run

A user can see a run's data as a graph on the run's page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The graph plots wavelength on the horizontal axis and the signal on the vertical axis.
2. Both axes are labelled with their quantity and units, taken from the file.
3. The axis ranges are chosen from the data, with round numbers at the tick marks.
4. Each data file is one run and one line on the graph.
"""
from django.urls import reverse

from cdspec.models import SpecRun

import support


class Req017GraphOfASingleRun(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.run = support.make_run("Lysozyme, 20 C", public=True)
        self.response = self.client.get(reverse("cdspec:detail", args=[self.run.pk]))

    def test_ac1_wavelength_goes_to_the_horizontal_axis_and_signal_to_the_vertical(self):
        """AC 1: the page gives the graph the wavelengths as x and the signal as y."""
        wavelengths = [point[0] for point in support.SAMPLE_POINTS]
        signal = [point[1] for point in support.SAMPLE_POINTS]

        self.assertEqual(self.response.context["x"], wavelengths)
        self.assertEqual(self.response.context["y"], signal)

    def test_ac2_units_come_from_the_file(self):
        """AC 2: the page carries the units the file gave for each axis."""
        self.assertPageHas(self.response, "NANOMETERS")
        self.assertPageHas(self.response, "CD [mdeg]")

    @support.manual("M-017-2")
    def test_ac2_both_axes_are_labelled_on_the_graph(self):
        """AC 2: a person reads the labels on the drawn graph."""

    @support.manual("M-017-3")
    def test_ac3_axis_ranges_have_round_numbers(self):
        """AC 3: a person reads the tick marks on the drawn graph."""

    def test_ac4_each_data_file_is_one_run(self):
        """AC 4: uploading two files makes two runs, each with its own points."""
        support.sign_in(self.client, "sam", support.STUDENT)
        other_points = ((300.0, 0.5, 250.0, 0.4), (299.0, 0.25, 251.0, 0.5))

        self.client.post(reverse("cdspec:create"), support.upload_form(run_title="First file"))
        self.client.post(reverse("cdspec:create"), support.upload_form(
            run_title="Second file", source_file=support.instrument_file(points=other_points),
        ))

        self.assertEqual(SpecRun.objects.get(run_title="First file").data_points, 5)
        self.assertEqual(SpecRun.objects.get(run_title="Second file").data_points, 2)

    @support.manual("M-017-4")
    def test_ac4_each_run_is_one_line(self):
        """AC 4: a person counts the lines on the drawn graph."""
