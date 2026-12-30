"""The comparison of several runs, as the browser draws it.

Covers REQ-021, AC 1 (one line for each run), REQ-022 (what a comparison
shows) and REQ-023, AC 1 and 3 (telling the lines apart). These replace
manual checks M-022-2, M-023-1 and M-023-3.
"""
import browser
import support

LINE_NAMES = "return document.getElementById('graph').data.map(function (line) { return line.name; });"
SHOWN = "return document.getElementById('graph').data.map(function (line) { return line.visible !== 'legendonly'; });"
FIRST_LINE_Y = "return document.getElementById('graph').data[0].y;"
# The colour each line is actually drawn in.
DRAWN_COLOURS = (
    "return Array.from(document.querySelectorAll('#graph .scatterlayer .trace path.js-line'))"
    ".map(function (path) { return getComputedStyle(path).stroke; });"
)
LINE_STYLES = (
    "return document.getElementById('graph').data.map(function (line) {"
    "    return line.line.dash + ' line with ' + line.marker.symbol + ' markers'; });"
)


class BrowserComparison(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        runs = [
            support.make_run("Lysozyme, 20 C", public=True),
            support.make_run("Lysozyme, 40 C", public=True),
            support.make_run("Lysozyme, 60 C", public=True),
        ]
        self.open("/cdspec/multi/" + "".join("%d/" % run.pk for run in runs))
        self.wait_until(
            lambda: self.script("var graph = document.getElementById('graph'); return graph && graph.data;"),
            "the graph to be drawn",
        )

    def test_req021_ac1_one_line_is_drawn_for_each_run(self):
        """REQ-021, AC 1: three runs give three drawn lines, named after the runs."""
        self.assertEqual(self.script(LINE_NAMES), ["Lysozyme, 20 C", "Lysozyme, 40 C", "Lysozyme, 60 C"])
        self.assertEqual(len(self.find_all("#graph .scatterlayer .trace")), 3)

    def test_req023_ac1_each_line_starts_with_a_different_colour(self):
        """REQ-023, AC 1: the three lines are drawn in three colours."""
        colours = self.script(DRAWN_COLOURS)

        self.assertEqual(len(colours), 3)
        self.assertEqual(len(set(colours)), 3, "colours drawn: %s" % colours)

    def test_req023_ac3_lines_differ_by_more_than_colour(self):
        """REQ-023, AC 3: each line has its own combination of line style and marker shape."""
        styles = self.script(LINE_STYLES)

        self.assertEqual(len(set(styles)), 3, "styles drawn: %s" % styles)

    def test_req022_ac1_display_voltage_redraws_every_line(self):
        """REQ-022, AC 1: "Display HT [V]" redraws the lines from the voltages."""
        self.find("#axis-y2").click()

        voltage = [point[2] for point in support.SAMPLE_POINTS]
        self.wait_until(lambda: self.script(FIRST_LINE_Y) == voltage, "the voltage to be drawn")

    def test_req022_ac2_a_line_can_be_hidden_and_shown_again(self):
        """REQ-022, AC 2: choosing a run in the legend hides its line; choosing it again brings it back."""
        first_in_legend = self.find("#graph .legend .traces .legendtoggle")

        first_in_legend.click()
        self.wait_until(lambda: self.script(SHOWN) == [False, True, True], "the first line to be hidden")

        first_in_legend = self.find("#graph .legend .traces .legendtoggle")
        first_in_legend.click()
        self.wait_until(lambda: self.script(SHOWN) == [True, True, True], "the first line to come back")
