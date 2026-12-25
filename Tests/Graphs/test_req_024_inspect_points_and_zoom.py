"""REQ-024: Inspect points and zoom

A user can zoom in on part of a graph and read the values at a point.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Pointing at a line shows the wavelength and signal at that point.
2. The user can zoom to a chosen region and return to the whole graph.
3. A chosen point can be highlighted so that it stays marked.
"""
import support


class Req024InspectPointsAndZoom(support.RequirementTest):

    @support.manual("M-024-1")
    def test_ac1_pointing_at_a_line_shows_the_values(self):
        """AC 1: a person points at a line in the browser."""

    @support.manual("M-024-2")
    def test_ac2_zoom_to_a_region_and_back(self):
        """AC 2: a person zooms in and returns to the whole graph."""

    @support.manual("M-024-3")
    def test_ac3_a_chosen_point_stays_marked(self):
        """AC 3: a person highlights a point."""
