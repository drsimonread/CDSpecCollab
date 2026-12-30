# Requirement Tests

This directory holds the tests that check CDSpecCollab against its specification, `Documentation/Requirements/srs.md`. Every requirement in the specification has one test file here, and every acceptance criterion in a requirement has at least one test in that file. The exceptions are requirements and criteria added to the specification since the tests were written: an issue asks for each of their tests, and the requirement's "Tests" and "Issues" lines name it.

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

Before the first run, the site needs its `.env` file and its database, both of which `bash setup.sh` makes (see `Documentation/Onboarding/12-run-the-project-and-its-tests.md`). The tests make a database of their own in MariaDB, use it and throw it away, so MariaDB must be running.

Notice that an account type (Public, Student, Administrator) is a "group" that an administrator sets up by hand in the administration site. The tests build the Student and Administrator groups themselves, with the permissions REQ-008 describes (see `support.py`), so they check the site's rules, not the groups in any one database. If a database's groups are set up differently, these tests will not notice.

## Getting a summary

Two more scripts run tests and then write a table of the results, which is easier to read (and to paste into a report) than Django's single total.

| To get | Type | The table is saved in |
| --- | --- | --- |
| The acceptance tests (the ones in this directory), one row for each requirement | `bash Tests/run-and-summarise.sh` | `Tests/Results/acceptance-summary.md` |
| The unit tests (the ones the developers keep beside the code, in each app), one row for each app, with a second table of how much of each app's code the tests ran (its "coverage", from `coverage.py`; reported, with no figure to reach) | `bash Tests/run-unit-tests.sh` | `Tests/Results/unit-summary.md` |

Each row counts the tests that passed, failed, ended in an error, were "not yet built", were "built early" (marked "not yet built" but passing: take the mark off) or were skipped (checked by hand or in a browser). The last line says `OK` or `NOT OK`.

The tables in `Tests/Results` are not committed, because they change with every run. The QA lead pastes the acceptance summary into the [acceptance test plan](../Documentation/Testing/acceptance-test-plan.md) and the weekly report; the developers paste the unit summary into the [notes on the unit tests](../Documentation/Testing/unit-tests.md).

## Running the browser tests

The tests in `Tests/Browser` are of a different kind. The tests in the other directories ask the site for a page and read the HTML that comes back; they never run a page's scripts or apply its styles. The browser tests start the site on a spare port, open a real browser with no window, and click, type and look, as a visitor would. They find what the others cannot: a button that does nothing when pressed, a page too wide for a phone, a script that stops with an error.

The browser is driven by a library called "Selenium". These tests are slower than the others and need more installed, so they have a script of their own and are left out of `run-tests.sh`.

### Installing what they need (once)

1. Open a terminal on your VM, in the repository's top directory.
2. Activate the project's virtual environment.
3. Type `pip install -r Tests/requirements-browser.txt` and press Enter. This installs Selenium.
4. Type `wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb` and press Enter. This downloads Google Chrome.
5. Type `sudo apt install ./google-chrome-stable_current_amd64.deb` and press Enter. This installs Chrome and the system libraries it needs.
6. Type `google-chrome --version` and press Enter. You should see a version number.
7. Type `rm google-chrome-stable_current_amd64.deb` and press Enter, to remove the download.

Notice that you never see Chrome's window: the tests run it "headless", which is what lets it work on a VM that has no screen. Selenium fetches the small "driver" program that matches your version of Chrome the first time you run the tests, so the first run needs a network connection and is slower.

### Running them

1. Type `bash Tests/run-browser-tests.sh` and press Enter.

| To run | Type |
| --- | --- |
| The tests in one file | `bash Tests/run-browser-tests.sh -k Layout` |
| The tests for one requirement | `bash Tests/run-browser-tests.sh -k req031` |
| Every test in Firefox or Edge (the browser must be installed) | `BROWSER=firefox bash Tests/run-browser-tests.sh` |

Where Selenium or Chrome is missing, every browser test is reported as `skipped`, with the reason.

BEWARE: these tests need a network connection every time. The site's pages load their table and graph libraries (DataTables and Plotly) from other web sites, so with no network the table stays empty and no graph is drawn, and the tests fail while waiting for them.

### What they cover

| File | What it is about | Requirements | Tests |
| --- | --- | --- | --- |
| [`test_browser_comparison.py`](Browser/test_browser_comparison.py) | The comparison of several runs, as the browser draws it | REQ-021, REQ-022, REQ-023 | 5 |
| [`test_browser_index.py`](Browser/test_browser_index.py) | The index of runs, as the browser draws it | REQ-010, REQ-011, REQ-012, REQ-021, REQ-031 | 8 |
| [`test_browser_journeys.py`](Browser/test_browser_journeys.py) | Journeys: several pages in a row, using the site's own buttons | REQ-001, REQ-012, REQ-017 | 2 |
| [`test_browser_layout.py`](Browser/test_browser_layout.py) | Layout: whether each page fits a phone | REQ-031 | 2 |
| [`test_browser_run_page.py`](Browser/test_browser_run_page.py) | A run's page: the graph the browser draws, and the Delete control | REQ-015, REQ-017, REQ-018, REQ-024 | 9 |
| [`test_browser_script_errors.py`](Browser/test_browser_script_errors.py) | Faults in the pages' own scripts | REQ-028 | 2 |

Each browser test names its requirement in its own name (`test_req031_ac1_...`), because one file here covers criteria from several requirements. In a requirement's own file, a criterion that is checked in a browser has an empty test marked `@support.in_browser(...)`, which is reported as skipped and names the file to look in.

`browser.py` holds the helpers these tests share (`open`, `find`, `wait_until`, `sign_in`, `use_phone_screen`). Read it before you write one.

BEWARE: a page changes while you look at it. A script may fill a table half a second after the page arrives, so a test that looks at once finds nothing. Never use `time.sleep` to wait; say what you are waiting for with `self.wait_until(...)`, which looks again and again until it is true and fails with your message if it never is.

## Reading the results

Each test ends in one of five ways.

| Result | What it means | What to do |
| --- | --- | --- |
| `ok` | The site meets this criterion. | Nothing. |
| `FAIL` or `ERROR` | The site met this criterion before and does not now. | Somebody broke it; find out who (it may be you) and fix it before merging. |
| `expected failure` | The site does not meet this criterion yet. The test carries the mark `@support.not_yet_built`. | Nothing, until you build the feature. |
| `unexpected success` | A test marked "not yet built" now passes, so the feature has been built. The run fails to make sure you notice. | Delete the `@support.not_yet_built` line above the test, and bring the requirement's status up to date. |
| `skipped` | A program cannot check this criterion. A person must (the reason gives the number of a check in [`manual-checks.md`](manual-checks.md)), or a browser test does (the reason names its file), or the criterion is a question the client has not answered. | Do the manual check, run the browser tests, or put the question to the client. |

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

`Browser/` holds the tests that drive a real browser; they are arranged by what they do, not by section.

These files sit beside the directories:

- `support.py` holds the helpers every test uses (making users and test data, signing in, the marks). Read it before you write a test.
- `browser.py` holds the helpers for the browser tests.
- `manual-checks.md` holds the checks a person does by hand.
- `run-tests.sh` runs the tests, and `run-browser-tests.sh` runs the browser tests.
- `run-and-summarise.sh` and `run-unit-tests.sh` run tests and write a summary; `summary_runner.py` is the part of them that keeps count.
- `requirements-browser.txt` lists what the browser tests need installed.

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

- Anything a person has to judge: whether the text is the client's, whether a picture is suitable, how a page looks on a real phone. Those are manual checks.
- Speed, and behaviour under many users at once.
- Other operating systems and real devices. The browser tests use Chrome unless you ask for another browser.
- A released site's own set-up (its keys, its web server, its real database).

## Acknowledgement

Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.
