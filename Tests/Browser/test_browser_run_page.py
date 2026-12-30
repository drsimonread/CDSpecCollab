"""A run's page: the graph the browser draws, and the Delete control.

The graph is drawn by a script (the "Plotly" library) from numbers the
page carries. The tests in Tests/Graphs check the numbers; these check the
drawing, by asking the graph what it is showing.

Covers REQ-015, AC 2 (confirmation before deleting), REQ-017 (the graph),
REQ-018, AC 1 (voltage) and REQ-024, AC 1 and 2 (values under the pointer,
and zooming). These replace manual checks M-015-2, M-017-2, M-017-3,
M-017-4, M-024-1 and M-024-2.
"""
from django.urls import reverse
from selenium.webdriver.common.action_chains import ActionChains

from cdspec.models import SpecRun

import browser
import support

WAVELENGTHS = [point[0] for point in support.SAMPLE_POINTS]
SIGNAL = [point[1] for point in support.SAMPLE_POINTS]
VOLTAGE = [point[2] for point in support.SAMPLE_POINTS]

# JavaScript that answers a question about the graph on the page.
LINES = "return document.getElementById('graph').data.length;"
Y_VALUES = "return document.getElementById('graph').data[0].y;"
X_VALUES = "return document.getElementById('graph').data[0].x;"
AXIS_TITLES = (
    "var layout = document.getElementById('graph').layout;"
    "return [layout.xaxis.title.text, layout.yaxis.title.text];"
)
X_RANGE = "return document.getElementById('graph')._fullLayout.xaxis.range.slice();"
TICK_STEPS = (
    "var layout = document.getElementById('graph')._fullLayout;"
    "return [layout.xaxis.dtick, layout.yaxis.dtick];"
)
# Where a data point is on the screen, measured from the middle of the
# area the graph is drawn in (which is how the pointer is moved).
POINT_FROM_MIDDLE = (
    "var graph = document.getElementById('graph');"
    "var layout = graph._fullLayout;"
    "var area = graph.querySelector('.nsewdrag').getBoundingClientRect();"
    "var across = layout.xaxis.l2p(arguments[0]);"
    "var down = layout.yaxis.l2p(arguments[1]);"
    "return [Math.round(across - area.width / 2), Math.round(down - area.height / 2)];"
)


def is_round(step):
    """True when a tick step is 1, 2, 2.5 or 5 times a power of ten."""
    while step >= 10:
        step = step / 10
    while step < 1:
        step = step * 10
    return any(abs(step - leading) < 1e-6 for leading in (1, 2, 2.5, 5))


class BrowserRunPage(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.run_shown = support.make_run("Lysozyme, 20 C", public=True, students=True)
        self.address = reverse("cdspec:detail", args=[self.run_shown.pk])

    def open_run(self):
        self.open(self.address)
        self.wait_until(
            lambda: self.script("var graph = document.getElementById('graph'); return graph && graph.data;"),
            "the graph to be drawn",
        )

    def drawing_area(self):
        """The part of the graph that takes the pointer."""
        return self.find("#graph .nsewdrag")

    def test_req017_ac4_graph_has_one_line(self):
        """REQ-017, AC 4: the graph of one run has one line."""
        self.open_run()

        self.assertEqual(self.script(LINES), 1)
        self.assertEqual(len(self.find_all("#graph .scatterlayer .trace")), 1)

    def test_req017_ac1_line_is_drawn_from_the_runs_points(self):
        """REQ-017, AC 1: the line has the wavelengths across and the signal up."""
        self.open_run()

        self.assertEqual(self.script(X_VALUES), WAVELENGTHS)
        self.assertEqual(self.script(Y_VALUES), SIGNAL)

    def test_req017_ac2_both_axes_are_labelled_with_the_files_units(self):
        """REQ-017, AC 2: each axis is labelled, on the drawing, with the units from the file."""
        self.open_run()

        self.assertEqual(self.script(AXIS_TITLES), ["NANOMETERS", "CD [mdeg]"])
        self.assertEqual(self.find("#graph .xtitle").text, "NANOMETERS")
        self.assertEqual(self.find("#graph .ytitle").text, "CD [mdeg]")

    def test_req017_ac3_tick_marks_are_at_round_numbers(self):
        """REQ-017, AC 3: the steps between tick marks are round numbers on both axes."""
        self.open_run()

        for step in self.script(TICK_STEPS):
            with self.subTest(step=step):
                self.assertTrue(is_round(step), "%s is not a round step" % step)

    def test_req018_ac1_display_voltage_draws_the_voltage(self):
        """REQ-018, AC 1: the "Display HT [V]" button redraws the line from the voltages, and relabels the axis."""
        self.open_run()

        self.find("button[onclick='changeY2()']").click()

        self.wait_until(lambda: self.script(Y_VALUES) == VOLTAGE, "the voltage to be drawn")
        self.assertEqual(self.script(AXIS_TITLES)[1], "HT [V]")

    def test_req024_ac1_pointing_at_a_point_shows_its_values(self):
        """REQ-024, AC 1: with the pointer on a data point, a label shows the point's values."""
        self.open_run()
        across, down = self.script(POINT_FROM_MIDDLE, WAVELENGTHS[2], SIGNAL[2])

        ActionChains(self.browser).move_to_element_with_offset(self.drawing_area(), across, down).perform()

        self.wait_until(lambda: self.find_all("#graph .hoverlayer .hovertext"), "a label at the point")
        label = self.find("#graph .hoverlayer").text
        self.assertIn("258", label)
        self.assertIn("0.75", label)

    def test_req024_ac2_dragging_zooms_in_and_a_double_click_shows_everything_again(self):
        """REQ-024, AC 2: dragging across part of the graph zooms to it; a double click returns to the whole run."""
        self.open_run()
        whole = self.script(X_RANGE)
        width_of_whole = abs(whole[1] - whole[0])

        drag = ActionChains(self.browser)
        drag.move_to_element_with_offset(self.drawing_area(), -80, -40).click_and_hold()
        drag.move_by_offset(40, 20).move_by_offset(40, 20).move_by_offset(40, 20).release().perform()
        self.wait_until(
            lambda: abs(self.script(X_RANGE)[1] - self.script(X_RANGE)[0]) < width_of_whole * 0.9,
            "the graph to zoom in",
        )

        ActionChains(self.browser).double_click(self.drawing_area()).perform()
        self.wait_until(
            lambda: abs(abs(self.script(X_RANGE)[1] - self.script(X_RANGE)[0]) - width_of_whole) < 0.01,
            "the whole run to be shown again",
        )

    def test_req015_ac2_cancelling_the_confirmation_deletes_nothing(self):
        """REQ-015, AC 2: Delete asks "are you sure?", and Cancel leaves the run in place."""
        self.sign_in("ann", support.ADMINISTRATOR)
        self.open_run()

        self.find("form[action$='/delete/'] [type=submit]").click()
        question = self.browser.switch_to.alert
        self.assertIn("sure", question.text.lower())
        question.dismiss()

        self.assertEqual(self.page_address(), self.address)
        self.assertTrue(SpecRun.objects.filter(pk=self.run_shown.pk).exists())

    def test_req015_ac2_confirming_deletes_the_run(self):
        """REQ-015, AC 2 and 3: Delete, then OK, removes the run."""
        self.sign_in("ann", support.ADMINISTRATOR)
        self.open_run()

        self.find("form[action$='/delete/'] [type=submit]").click()
        self.browser.switch_to.alert.accept()

        self.wait_until(
            lambda: not SpecRun.objects.filter(pk=self.run_shown.pk).exists(), "the run to be deleted"
        )
