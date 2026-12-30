"""REQ-029: Quick response

The system responds quickly enough that using it does not interrupt the user's work.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. [Open question for the client: no times have been agreed. Suggested starting point: the index
   and a run's page appear within 2 seconds, and a comparison of 10 runs within 5 seconds, on
   the College network.]
"""
import support


class Req029QuickResponse(support.RequirementTest):

    @support.open_question("no times have been agreed (suggested: 2 seconds for a page, 5 for a comparison of 10 runs)")
    def test_ac1_quick_response(self):
        """AC 1: waits for the client."""
