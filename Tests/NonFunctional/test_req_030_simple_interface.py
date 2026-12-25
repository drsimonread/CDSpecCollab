"""REQ-030: Simple interface

The interface stays simple while showing a useful amount of detail about the data.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. [Open question for the client: "simplistic with good site visuals" needs a checkable form,
   such as the tasks a new student must manage without help.]
"""
import support


class Req030SimpleInterface(support.RequirementTest):

    @support.open_question('"simplistic with good site visuals" needs a form that can be checked')
    def test_ac1_simple_interface(self):
        """AC 1: waits for the client."""
