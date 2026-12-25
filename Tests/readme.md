# Requirement Tests

This directory holds the tests that check CDSpecCollab against its specification, `Documentation/Requirements/srs.md`. Every requirement in the specification has one test file here, and every acceptance criterion in a requirement has at least one test in that file.

We keep these tests apart from the ones inside the Django apps on purpose. The tests inside an app check how a piece of code works; the tests here check what the client asked for. Think of a building inspector with the architect's plans in hand: the inspector does not care how the builder nailed the frame together, only whether the house has the rooms the plans show.

## Running the tests

1. Open a terminal in the repository's top directory.
2. Type `bash Tests/run-tests.sh` and press Enter.

The script finds the project's virtual environment and runs every test. The last lines of its output look like this:

```
Ran 120 tests in 9.412s

OK (skipped=30, expected failures=20)
```

To run less than everything, add `-k` and part of a name:

| To run | Type |
| --- | --- |
| The tests for one requirement | `bash Tests/run-tests.sh -k Req012` |
| The tests in one directory | `bash Tests/run-tests.sh -k Accounts` |
| One test | `bash Tests/run-tests.sh -k test_ac2_title` |
| Every test, naming each as it runs | `bash Tests/run-tests.sh -v 2` |

Notice that the tests never touch the site's real data: Django makes a separate, empty database for them and removes it afterwards.

Before the first run, the site needs its `.env` file (see `docs/09a-set-up-your-env-file.md`), and PostgreSQL must be running, because the tests make their own database beside the real one (it is called `test_` followed by the real database's name). The database user in your `.env` file must be allowed to create a database; the `postgres` user is.

Notice that an account type (Public, Student, Administrator) is a "group" that an administrator sets up by hand in the administration site. The tests build the Student and Administrator groups themselves, with the permissions REQ-008 describes (see `support.py`), so they check the site's rules, not the groups in any one database. If the live site's groups are set up differently, these tests will not notice.

## Reading the results

Each test ends in one of five ways.

| Result | What it means | What to do |
| --- | --- | --- |
| `ok` | The site meets this criterion. | Nothing. |
| `FAIL` or `ERROR` | The site met this criterion before and does not now. | Somebody broke it; find out who (it may be you) and fix it before merging. |
| `expected failure` | The site does not meet this criterion yet. The test carries the mark `@support.not_yet_built`. | Nothing, until you build the feature. |
| `unexpected success` | A test marked "not yet built" now passes, so the feature has been built. The run fails to make sure you notice. | Delete the `@support.not_yet_built` line above the test, and bring the requirement's status up to date. |
| `skipped` | A program cannot check this criterion. Either a person must (the reason gives the number of a check in [`manual-checks.md`](manual-checks.md)), or the criterion is a question the client has not answered. | Do the manual check, or put the question to the client. |

To see why a "not yet built" test fails, switch the mark off for one run:

```
SHOW_NOT_YET_BUILT=1 bash Tests/run-tests.sh -k Req012
```

BEWARE: a run that ends in `OK` does not mean the site meets the specification. It means nothing that used to work has stopped working. The expected failures and the skipped tests are the list of what is still to do.

## What is where

| Directory | Section of the specification | Requirements |
| --- | --- | --- |
| `Accounts/` | 4.1, Accounts and signing in | REQ-001 to REQ-009 |
| `Runs/` | 4.2, Runs: uploading, finding and downloading | REQ-010 to REQ-016 |
| `Graphs/` | 4.3, Graphs | REQ-017 to REQ-025 |
| `HelpAndInformation/` | 4.4, Help and information | REQ-026 to REQ-027 |
| `NonFunctional/` | 5, Non-functional requirements | REQ-028 to REQ-032 |

Three more files sit beside the directories:

- `support.py` holds the helpers every test uses (making users and test data, signing in, the three marks). Read it before you write a test.
- `manual-checks.md` holds the checks a person does by hand.
- `run-tests.sh` runs the tests.

Test files are named `test_req_` followed by the requirement's number and a few words of its title. Python cannot import a file with hyphens in its name, which is why these files use underscores where the rest of the repository uses hyphens.

## Which file tests which requirement

| Requirement | Title | Test file |
| --- | --- | --- |
| REQ-001 | Sign in with a username and password | [`test_req_001_sign_in.py`](Accounts/test_req_001_sign_in.py) |
| REQ-002 | Try again after a failed sign-in | [`test_req_002_try_again_after_a_failed_sign_in.py`](Accounts/test_req_002_try_again_after_a_failed_sign_in.py) |
| REQ-003 | Create an account | [`test_req_003_create_an_account.py`](Accounts/test_req_003_create_an_account.py) |
| REQ-004 | Give an account the Student or Administrator type | [`test_req_004_give_an_account_a_type.py`](Accounts/test_req_004_give_an_account_a_type.py) |
| REQ-005 | Sign in with a College Google account | [`test_req_005_sign_in_with_google.py`](Accounts/test_req_005_sign_in_with_google.py) |
| REQ-006 | Reset a forgotten password | [`test_req_006_reset_a_forgotten_password.py`](Accounts/test_req_006_reset_a_forgotten_password.py) |
| REQ-007 | Help with signing in | [`test_req_007_help_with_signing_in.py`](Accounts/test_req_007_help_with_signing_in.py) |
| REQ-008 | Three account types with different permissions | [`test_req_008_three_account_types.py`](Accounts/test_req_008_three_account_types.py) |
| REQ-009 | Choose who can see a run | [`test_req_009_choose_who_can_see_a_run.py`](Accounts/test_req_009_choose_who_can_see_a_run.py) |
| REQ-010 | Index of runs | [`test_req_010_index_of_runs.py`](Runs/test_req_010_index_of_runs.py) |
| REQ-011 | Search, sort and filter runs | [`test_req_011_search_sort_and_filter_runs.py`](Runs/test_req_011_search_sort_and_filter_runs.py) |
| REQ-012 | Upload a run | [`test_req_012_upload_a_run.py`](Runs/test_req_012_upload_a_run.py) |
| REQ-013 | Describe a run in up to 2,000 characters | [`test_req_013_describe_a_run.py`](Runs/test_req_013_describe_a_run.py) |
| REQ-014 | Edit a run's details | [`test_req_014_edit_a_runs_details.py`](Runs/test_req_014_edit_a_runs_details.py) |
| REQ-015 | Delete a run | [`test_req_015_delete_a_run.py`](Runs/test_req_015_delete_a_run.py) |
| REQ-016 | Download a run's data | [`test_req_016_download_a_runs_data.py`](Runs/test_req_016_download_a_runs_data.py) |
| REQ-017 | Graph of a single run | [`test_req_017_graph_of_a_single_run.py`](Graphs/test_req_017_graph_of_a_single_run.py) |
| REQ-018 | Show the voltage | [`test_req_018_show_the_voltage.py`](Graphs/test_req_018_show_the_voltage.py) |
| REQ-019 | Show data over time | [`test_req_019_show_data_over_time.py`](Graphs/test_req_019_show_data_over_time.py) |
| REQ-020 | Show temperature as a third axis | [`test_req_020_temperature_as_a_third_axis.py`](Graphs/test_req_020_temperature_as_a_third_axis.py) |
| REQ-021 | Compare several runs on one graph | [`test_req_021_compare_several_runs.py`](Graphs/test_req_021_compare_several_runs.py) |
| REQ-022 | Choose what a comparison shows | [`test_req_022_choose_what_a_comparison_shows.py`](Graphs/test_req_022_choose_what_a_comparison_shows.py) |
| REQ-023 | Choose line colours | [`test_req_023_choose_line_colours.py`](Graphs/test_req_023_choose_line_colours.py) |
| REQ-024 | Inspect points and zoom | [`test_req_024_inspect_points_and_zoom.py`](Graphs/test_req_024_inspect_points_and_zoom.py) |
| REQ-025 | Add and subtract runs | [`test_req_025_add_and_subtract_runs.py`](Graphs/test_req_025_add_and_subtract_runs.py) |
| REQ-026 | Help page | [`test_req_026_help_page.py`](HelpAndInformation/test_req_026_help_page.py) |
| REQ-027 | About page | [`test_req_027_about_page.py`](HelpAndInformation/test_req_027_about_page.py) |
| REQ-028 | Works in current browsers with nothing to install | [`test_req_028_works_in_current_browsers.py`](NonFunctional/test_req_028_works_in_current_browsers.py) |
| REQ-029 | Quick response | [`test_req_029_quick_response.py`](NonFunctional/test_req_029_quick_response.py) |
| REQ-030 | Simple interface | [`test_req_030_simple_interface.py`](NonFunctional/test_req_030_simple_interface.py) |
| REQ-031 | Usable by touch as well as mouse and keyboard | [`test_req_031_usable_by_touch.py`](NonFunctional/test_req_031_usable_by_touch.py) |
| REQ-032 | Signed in on several devices at once | [`test_req_032_signed_in_on_several_devices.py`](NonFunctional/test_req_032_signed_in_on_several_devices.py) |

## What these tests do not check

- Anything that happens only in the browser (drawing, dragging, colours, layout). Those are manual checks.
- Speed, and behaviour under many users at once.
- Other browsers and devices.
- The live site's own set-up (its keys, its web server, its real database).

## Acknowledgement

Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.
