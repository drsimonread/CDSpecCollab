"""REQ-021: Compare several runs on one graph

A user can select several runs and see them drawn together on one graph.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Selecting two or more runs in the index and choosing the multi-graph button opens one graph
   with a line for each run.
2. There is no fixed limit on the number of runs.
3. Runs whose data cannot share axes cannot be graphed together; the user is told which runs are
   the problem.
4. A user sees only runs they are allowed to see, even when a run's number is typed into the
   address.
"""
import support


def comparison_of(*runs):
    """The address of the comparison graph for these runs."""
    return "/cdspec/multi/" + "".join("%d/" % run.pk for run in runs)


class Req021CompareSeveralRuns(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.first = support.make_run("Lysozyme, 20 C", public=True)
        self.second = support.make_run("Lysozyme, 60 C", public=True)

    def test_ac1_one_graph_with_a_line_for_each_run(self):
        """AC 1: comparing two runs gives one page with both runs' data."""
        response = self.client.get(comparison_of(self.first, self.second))
        titles = [line["run_title"] for line in response.context["proteins"]]

        self.assertEqual(response.status_code, 200)
        self.assertEqual(titles, ["Lysozyme, 20 C", "Lysozyme, 60 C"])

    def test_ac2_no_fixed_limit_on_the_number_of_runs(self):
        """AC 2: twelve runs can be compared at once."""
        runs = [support.make_run("Run %d" % number, public=True) for number in range(1, 13)]

        response = self.client.get(comparison_of(*runs))

        self.assertEqual(len(response.context["proteins"]), 12)

    def test_ac3_runs_that_cannot_share_axes_are_not_graphed_together(self):
        """AC 3: runs with different units give a message, and no graph."""
        absorbance = support.make_run("Absorbance run", public=True, y_units="ABSORBANCE")

        response = self.client.get(comparison_of(self.first, absorbance), follow=True)

        self.assertNotIn("proteins", response.context or {})
        self.assertPageMatches(response, r"(?i)different axes")

    # The message says only that the graphs have different axes.
    @support.not_yet_built
    def test_ac3_user_is_told_which_runs_are_the_problem(self):
        """AC 3: the message names the run that does not fit."""
        absorbance = support.make_run("Absorbance run", public=True, y_units="ABSORBANCE")

        response = self.client.get(comparison_of(self.first, absorbance), follow=True)

        self.assertPageMatches(response, r"(?is)different axes.{0,200}Absorbance run|Absorbance run.{0,200}different axes")

    def test_ac4_public_account_cannot_graph_a_hidden_run_by_typing_its_number(self):
        """AC 4: a Public account that types a hidden run's number gets no graph of it."""
        hidden = support.make_run("Private run")
        support.sign_in(self.client, "pat", support.PUBLIC)

        response = self.client.get(comparison_of(self.first, hidden), follow=True)

        self.assertNotIn("proteins", response.context or {})
        self.assertPageMatches(response, r"(?i)do not have permission")

    def test_ac4_student_sees_only_permitted_runs_in_a_comparison(self):
        """AC 4: a Student who adds a hidden run's number gets a graph without it."""
        hidden = support.make_run("Private run")
        support.sign_in(self.client, "sam", support.STUDENT)

        response = self.client.get(comparison_of(self.first, hidden))
        titles = [line["run_title"] for line in response.context["proteins"]]

        self.assertEqual(titles, ["Lysozyme, 20 C"])
