"""REQ-018: Show the voltage

The graph of a run can show the detector voltage recorded with it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The voltage can be shown for a run that has it.
2. Where the voltage is above 600, the run's page says so.
3. [Open question for the client: 600 in which unit, and should the warning mark the affected
   wavelengths?]
"""
from django.urls import reverse

import support

# The same spectrum, with the voltage climbing past 600 at the short wavelengths.
HIGH_VOLTAGE_POINTS = (
    (200.0, 1.25, 480.5, 0.91),
    (199.0, 1.5, 555.25, 0.93),
    (198.0, -0.75, 652.5, 0.96),
)

# Words that would tell the user about the voltage, near the number.
WARNING = r"(?i)(voltage|\bHT\b)[^<]{0,80}\b600\b|\b600\b[^<]{0,80}(voltage|\bV\b|volts)"


class Req018ShowTheVoltage(support.RequirementTest):

    def test_ac1_voltage_can_be_shown(self):
        """AC 1: the page gives the graph the voltages, and has a control to show them."""
        run = support.make_run("Lysozyme, 20 C", public=True)

        response = self.client.get(reverse("cdspec:detail", args=[run.pk]))

        self.assertEqual(response.context["y2"], [point[2] for point in support.SAMPLE_POINTS])
        self.assertPageHas(response, "Display HT [V]")

    @support.not_yet_built
    def test_ac2_page_says_so_when_the_voltage_is_above_600(self):
        """AC 2: a run whose voltage goes above 600 says so on its page."""
        run = support.make_run("Noisy run", public=True, points=HIGH_VOLTAGE_POINTS)

        response = self.client.get(reverse("cdspec:detail", args=[run.pk]))

        self.assertPageMatches(response, WARNING)

    def test_ac2_page_does_not_warn_when_the_voltage_stays_below_600(self):
        """AC 2: a run whose voltage stays below 600 carries no warning."""
        run = support.make_run("Quiet run", public=True)

        response = self.client.get(reverse("cdspec:detail", args=[run.pk]))

        self.assertNotRegex(support.page_text(response), WARNING)

    @support.open_question("600 in which unit, and should the warning mark the affected wavelengths?")
    def test_ac3_unit_and_marking(self):
        """AC 3: waits for the client."""
