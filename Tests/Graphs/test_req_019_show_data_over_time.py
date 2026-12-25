"""REQ-019: Show data over time

The graph of a run measured over time can use time as an axis.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. [Open question for the client: what does a "timeframe parameter (temporal scale)" look like
   in the instrument's files, and how should it be drawn?]
"""
import support


class Req019ShowDataOverTime(support.RequirementTest):

    @support.open_question('what does a "timeframe parameter" look like in the files, and how should it be drawn?')
    def test_ac1_data_over_time(self):
        """AC 1: waits for the client."""
