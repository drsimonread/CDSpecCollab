"""REQ-020: Show temperature as a third axis

The graph of a run measured at several temperatures can show temperature as a third axis.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A run with temperature data can be drawn with wavelength, signal and temperature on three
   axes.
2. A run without temperature data offers no third axis.
3. [Open question for the client: is a three-dimensional graph wanted, or one line for each
   temperature?]
"""
import support


class Req020TemperatureAsAThirdAxis(support.RequirementTest):
    """The site reads four columns from a file (wavelength, signal, voltage
    and absorbance) and has nowhere to put a temperature."""

    @support.not_yet_built
    def test_ac1_run_with_temperature_data_has_three_axes(self):
        """AC 1: a run with temperature data can be drawn on three axes."""
        support.nothing_to_test_yet(self, "the site does not read temperature data from a file")

    @support.not_yet_built
    def test_ac2_run_without_temperature_data_offers_no_third_axis(self):
        """AC 2: a run without temperature data offers no third axis."""
        support.nothing_to_test_yet(self, "the site does not read temperature data from a file")

    @support.open_question("a three-dimensional graph, or one line for each temperature?")
    def test_ac3_how_to_draw_temperature(self):
        """AC 3: waits for the client."""
