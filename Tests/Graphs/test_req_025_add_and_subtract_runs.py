"""REQ-025: Add and subtract runs

A user can make a new line on a graph by adding one run's data to another's, or subtracting it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. [Open question for the client: "graph manipulation (add/subtract data for viewing/comparing
   purposes)" was asked for; which operations, and should the result be saved as a run?]
"""
import support


class Req025AddAndSubtractRuns(support.RequirementTest):

    @support.open_question("which operations, and should the result be saved as a run?")
    def test_ac1_add_and_subtract_runs(self):
        """AC 1: waits for the client."""
