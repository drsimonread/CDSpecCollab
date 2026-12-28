# Acceptance Test Plan: CDSpecCollab

**Plan identifier:** ATP-CDSpecCollab-2027
**Prepared by:** a first draft, written for the team from the tests as they stand; the QA lead checks it, corrects it and keeps it from here on
**For release:** the next release to `main`

This plan follows the traditional layout of a test plan (IEEE 829). It does not repeat the requirements or the tests; it refers to them, so keep its references in step with `Documentation/Requirements/srs.md` and `Tests`.

## 1. Introduction

This plan says how we check that CDSpecCollab does what its specification says. It covers acceptance testing only: each test checks one acceptance criterion of one requirement, from the outside, as a user or the client would. It is written for the client, who needs to know what "tested" means when we say it; for the team; and for the instructor.

The unit tests, which check small pieces of the code on their own, belong to the developers and are described in [the notes on the unit tests](unit-tests.md).

## 2. References

| Document | Where |
|---|---|
| Software requirements specification | [`Documentation/Requirements/srs.md`](../Requirements/srs.md) |
| The requirements board | [19 Use the requirements board](../Onboarding/19-use-the-requirements-board.md) |
| The acceptance tests | [`Tests/`](../../Tests) |
| How to run and read them | [`Tests/readme.md`](../../Tests/readme.md) |
| The manual checks | [`Tests/manual-checks.md`](../../Tests/manual-checks.md) |
| The unit tests and their notes | [`unit-tests.md`](unit-tests.md) |

## 3. Test items

The CDSpecCollab web application (a site that stores, shares and graphs the readings of a circular dichroism spectrometer), on the `development` branch, running on a team VM as the set-up guides in `Documentation/Onboarding` describe.

## 4. Features to be tested

Every requirement in the specification that has a test or a manual check: 32 of the 34 requirements. Section 14 lists each test case against its requirement and criterion.

A test for a requirement that nobody has built yet is marked "not yet built". It is still run, and is expected to fail until the feature exists; this is how the plan covers requirements at every stage of the board.

## 5. Features not to be tested

- REQ-033 (Safe settings by default): no test and no manual check.
- REQ-034 (Meets WCAG 2.1 at level AA): no test and no manual check.
- Sending real email, and signing in through outside services: the tests check what the site does, not that another service delivers.
- [The QA lead adds anything else left out, with the reason.]

## 6. Approach

- **Automatic acceptance tests:** Django's test runner. There is one file for each requirement (named for it, for example `test_req_007_...py`) and at least one test for each criterion (named `test_ac1_...`, `test_ac2_...`).
- **Browser tests:** Selenium, for what only a real browser shows (the files in `Tests/Browser`: `test_browser_comparison.py`, `test_browser_index.py`, `test_browser_journeys.py`, `test_browser_layout.py`, `test_browser_run_page.py`, `test_browser_script_errors.py`). They run in Chrome unless another browser is chosen; `Tests/readme.md` says how.
- **Manual checks:** 10 checks that need a person's judgement, each numbered for its requirement and criterion (`M-007-1`), in `Tests/manual-checks.md`. [Say who does them, and when.]
- **Accessibility:** the site must meet WCAG 2.1 AA. [Say how each page is checked: an automatic checker, and by hand with the keyboard alone and with a screen reader.]

## 7. Pass and fail criteria

- **A test case passes** when its automatic test passes, or the expected result of its manual check is seen and recorded.
- **A requirement passes** when every one of its test cases passes.
- **A run is `OK`** when no test fails, none ends in an error, and no test marked "not yet built" passes unnoticed.

These criteria guide the decision to release; they do not forbid one. The project lead may release a version that does not yet meet every requirement, provided it is secure and runs, and the release notes then list what is missing.

## 8. Suspension and resumption

Testing stops if `development` does not start or its migrations fail. It starts again, from the beginning of the suite, once the project lead confirms that `development` runs.

## 9. Test deliverables

- This plan.
- The tests, in `Tests/`.
- `Tests/Results/acceptance-summary.md`, written by `bash Tests/run-and-summarise.sh` (it is not committed; paste it into section 15).
- The record of manual checks.
- The QA lead's weekly reports.

## 10. Testing tasks and schedule

| Task | Who | When |
|---|---|---|
| Write acceptance tests for each Agreed requirement | QA | Before its card moves to Ready |
| Run the whole suite and read the summary | QA lead | [every class, and before each review] |
| Do the manual checks | [who] | [before each release] |
| Update this plan | QA lead | When a requirement is added, changed or withdrawn |

## 11. Environment

A team VM set up as the guides in `Documentation/Onboarding` describe, with the project's Python environment and database; for the browser tests, a browser and its driver (`Tests/requirements-browser.txt`). The tests make their own users and data, and never use a real person's account.

## 12. Responsibilities

| Role | Responsible for |
|---|---|
| QA lead | This plan, the acceptance tests, the summary of each run, and showing each release to the client |
| Developers | The unit tests and their notes; fixing what the acceptance tests find |
| Project lead | Deciding when to release, with section 7 as the guide, and telling the QA lead when it is done |
| Client | Accepting or rejecting each requirement |

## 13. Risks

| Risk | What we do about it |
|---|---|
| A test passes for the wrong reason | Every test is written, and seen to fail, before the feature is built |
| The specification and the tests drift apart | A requirement is changed and its tests are changed in the same branch |
| [The QA lead adds the team's own] | |

## 14. Test cases

The identifier joins the requirement and the criterion: TC-007-2 is REQ-007, criterion 2. A test case ending in B is checked in a browser. Manual checks are numbered M-007-1 and so on. This table was made from the tests themselves; when a test is added, add its row.

| Test case | Requirement and criterion | What is checked | The actual test |
|---|---|---|---|
| TC-001-1 | REQ-001, criterion 1 | while signed out, the home, About and index pages link to the sign-in page | `Tests/Accounts/test_req_001_sign_in.py`: `test_ac1_sign_in_page_is_reachable_from_every_page` |
| TC-001-2 | REQ-001, criterion 2 | the page has a field for the email address and one for the password | `Tests/Accounts/test_req_001_sign_in.py`: `test_ac2_form_has_an_account_field_and_a_password_field` |
| TC-001-3 | REQ-001, criterion 3 | the right email address and password start a session; after signing in, the user is taken to the index of runs | `Tests/Accounts/test_req_001_sign_in.py`: `test_ac3_correct_details_sign_the_user_in`, `test_ac3_user_then_sees_the_index_of_runs` |
| TC-001-4 | REQ-001, criterion 4 | a wrong password signs nobody in and shows the form again; a wrong password and an unknown email address get the same message | `Tests/Accounts/test_req_001_sign_in.py`: `test_ac4_wrong_details_leave_the_visitor_on_the_sign_in_page`, `test_ac4_message_does_not_say_which_detail_was_wrong` |
| TC-001-B | REQ-001, in a browser | REQ-001, AC 3, with REQ-031, AC 2: type the address, Tab, type the password, Enter | `Tests/Browser/test_browser_journeys.py`: `test_req001_sign_in_with_the_keyboard_alone` |
| TC-002-1 | REQ-002, criterion 1 | after a wrong password, a second attempt with the right one signs in | `Tests/Accounts/test_req_002_try_again_after_a_failed_sign_in.py`: `test_ac1_form_is_ready_for_another_try` |
| TC-002-2 | REQ-002, criterion 2 | waits for the client | `Tests/Accounts/test_req_002_try_again_after_a_failed_sign_in.py`: `test_ac2_limit_on_attempts` |
| TC-003-1 | REQ-003, criterion 1 | the sign-in page links to the account creation page | `Tests/Accounts/test_req_003_create_an_account.py`: `test_ac1_creation_page_is_reachable_from_the_sign_in_page` |
| TC-003-2 | REQ-003, criterion 2 | the form has an email field and two password fields | `Tests/Accounts/test_req_003_create_an_account.py`: `test_ac2_asks_for_an_email_address_and_the_password_twice` |
| TC-003-3 | REQ-003, criterion 3 | with two different passwords, no account is made and a message says so | `Tests/Accounts/test_req_003_create_an_account.py`: `test_ac3_passwords_that_differ_make_no_account` |
| TC-003-4 | REQ-003, criterion 4 | creating an account sends one email, to the address given; before the address is confirmed, signing in does not work; after the link in the email is used, signing in works | `Tests/Accounts/test_req_003_create_an_account.py`: `test_ac4_a_link_is_sent_to_the_email_address`, `test_ac4_account_cannot_sign_in_before_the_link_is_used`, `test_ac4_account_can_sign_in_after_the_link_is_used` |
| TC-003-5 | REQ-003, criterion 5 | a new account belongs to no group, and may not upload, edit or delete | `Tests/Accounts/test_req_003_create_an_account.py`: `test_ac5_new_account_has_the_public_type` |
| TC-004-1 | REQ-004, criterion 1 | the administration site lets an administrator choose a user's group; a signed-in user who is made a Student can upload at once, without signing in again | `Tests/Accounts/test_req_004_give_an_account_a_type.py`: `test_ac1_administrator_can_choose_an_accounts_type`, `test_ac1_change_takes_effect_at_the_users_next_page` |
| TC-004-2 | REQ-004, criterion 2 | a Student is turned away from the page where account types are changed; sending a group with the user's own profile form changes nothing | `Tests/Accounts/test_req_004_give_an_account_a_type.py`: `test_ac2_user_cannot_open_the_administration_site`, `test_ac2_users_own_profile_form_cannot_change_the_type` |
| TC-004-3 | REQ-004, criterion 3 | waits for the client | `Tests/Accounts/test_req_004_give_an_account_a_type.py`: `test_ac3_key_for_student_or_administrator_accounts` |
| TC-005-1 | REQ-005, criterion 1 | the sign-in page has a link that starts a Google sign-in | `Tests/Accounts/test_req_005_sign_in_with_google.py`: `test_ac1_sign_in_page_offers_google` |
| TC-005-2 | REQ-005, criterion 2 | a person signs in with a Google account the site has not seen | `Tests/Accounts/test_req_005_sign_in_with_google.py`: `test_ac2_first_google_sign_in_makes_a_public_account` |
| TC-005-3 | REQ-005, criterion 3 | a person cancels at Google's page | `Tests/Accounts/test_req_005_sign_in_with_google.py`: `test_ac3_cancelling_at_google_returns_signed_out` |
| TC-005-4 | REQ-005, criterion 4 | waits for the client | `Tests/Accounts/test_req_005_sign_in_with_google.py`: `test_ac4_which_google_accounts` |
| M-005-2 | REQ-005, criterion 2 | A first sign-in with Google makes a Public account (by hand) | `Tests/manual-checks.md`, M-005-2 |
| M-005-3 | REQ-005, criterion 3 | Cancelling at Google returns signed out (by hand) | `Tests/manual-checks.md`, M-005-3 |
| TC-006-1 | REQ-006, criterion 1 | the sign-in page has a "Forgot password" link; the reset form asks for an email address and nothing else | `Tests/Accounts/test_req_006_reset_a_forgotten_password.py`: `test_ac1_sign_in_page_links_to_the_reset_page`, `test_ac1_reset_page_has_one_field_for_an_email_address` |
| TC-006-2 | REQ-006, criterion 2 | the page says an email was sent, for a known address and for an unknown one; a person checks where the message appears | `Tests/Accounts/test_req_006_reset_a_forgotten_password.py`: `test_ac2_same_answer_whether_or_not_the_address_has_an_account`, `test_ac2_message_appears_below_the_field` |
| TC-006-3 | REQ-006, criterion 3 | the emailed link leads to a form that changes the password; after the password is changed, the same link no longer offers the form | `Tests/Accounts/test_req_006_reset_a_forgotten_password.py`: `test_ac3_link_in_the_email_lets_the_user_choose_a_new_password`, `test_ac3_link_works_only_once` |
| TC-006-4 | REQ-006, criterion 4 | waits for an answer | `Tests/Accounts/test_req_006_reset_a_forgotten_password.py`: `test_ac4_how_long_the_link_lasts` |
| M-006-2 | REQ-006, criterion 2 | The reset message appears below the field (by hand) | `Tests/manual-checks.md`, M-006-2 |
| TC-007-1 | REQ-007, criterion 1 | the sign-in page has a "Help" link, and it opens without signing in | `Tests/Accounts/test_req_007_help_with_signing_in.py`: `test_ac1_sign_in_page_has_a_help_link_that_works_signed_out` |
| TC-007-2 | REQ-007, criterion 2 | the help covers creating an account, Google sign-in and resetting a password | `Tests/Accounts/test_req_007_help_with_signing_in.py`: `test_ac2_help_covers_accounts_google_and_passwords` |
| TC-008-1 | REQ-008, criterion 1 | a Public account finds and opens public runs, and no others; a Public account's attempts to upload, edit and delete change nothing | `Tests/Accounts/test_req_008_three_account_types.py`: `test_ac1_public_account_sees_only_public_runs`, `test_ac1_public_account_cannot_upload_edit_or_delete` |
| TC-008-2 | REQ-008, criterion 2 | a Student finds and opens public and student runs, and no others; a Student's upload makes a run; AC 2 and 3: deleting is for Administrators only | `Tests/Accounts/test_req_008_three_account_types.py`: `test_ac2_student_sees_public_and_student_runs`, `test_ac2_student_can_upload`, `test_ac2_student_cannot_delete` |
| TC-008-3 | REQ-008, criterion 3 | an Administrator finds and opens every run; an Administrator's upload, edit and delete all take effect; an Administrator can open the list of users in the administration site | `Tests/Accounts/test_req_008_three_account_types.py`: `test_ac3_administrator_sees_every_run`, `test_ac3_administrator_can_upload_edit_and_delete`, `test_ac3_administrator_can_manage_accounts` |
| TC-008-4 | REQ-008, criterion 4 | a Public account that types a private run's address is sent away with a message; a Public account that types the upload page's address is sent away with a message | `Tests/Accounts/test_req_008_three_account_types.py`: `test_ac4_typing_a_hidden_runs_address_is_refused_with_a_message`, `test_ac4_typing_the_upload_address_is_refused_with_a_message` |
| TC-008-5 | REQ-008, criterion 5 | waits for the client | `Tests/Accounts/test_req_008_three_account_types.py`: `test_ac5_whether_a_student_may_edit` |
| TC-008-6 | REQ-008, criterion 6 | waits for the client | `Tests/Accounts/test_req_008_three_account_types.py`: `test_ac6_whether_a_visitor_sees_public_runs` |
| TC-009-1 | REQ-009, criterion 1 | the form has the two visibility choices, neither ticked; a run uploaded with neither box ticked is hidden from students and the public | `Tests/Accounts/test_req_009_choose_who_can_see_a_run.py`: `test_ac1_upload_form_has_both_choices_and_both_are_off`, `test_ac1_run_uploaded_without_choosing_is_visible_to_neither` |
| TC-009-2 | REQ-009, criterion 2 | a run visible to neither is not listed or shown for a Student; a Student who asks for a graph of a hidden run is sent away, with no error; a person tries the file's address behind a real web server while signed out | `Tests/Accounts/test_req_009_choose_who_can_see_a_run.py`: `test_ac2_hidden_run_is_listed_and_shown_only_for_administrators`, `test_ac2_hidden_run_is_not_graphed_for_a_student`, `test_ac2_hidden_runs_file_is_downloaded_only_by_administrators` |
| TC-009-3 | REQ-009, criterion 3 | editing a run can make it visible to the public | `Tests/Accounts/test_req_009_choose_who_can_see_a_run.py`: `test_ac3_administrator_can_change_visibility_afterwards` |
| M-009-2 | REQ-009, criterion 2 | A hidden run's file is downloaded only by Administrators (by hand) | `Tests/manual-checks.md`, M-009-2 |
| TC-010-1 | REQ-010, criterion 1 | a run's row has its title, who ran it and the upload date; the index has a column for the date of the run | `Tests/Runs/test_req_010_index_of_runs.py`: `test_ac1_one_row_for_each_run_with_title_who_ran_it_and_upload_date`, `test_ac1_index_has_a_column_for_the_run_date` |
| TC-010-2 | REQ-010, criterion 2 | a Student's index has public and student runs, and not the private one | `Tests/Runs/test_req_010_index_of_runs.py`: `test_ac2_lists_only_runs_the_user_may_see` |
| TC-010-3 | REQ-010, criterion 3 | the address the index builds for a title opens that run's page | `Tests/Runs/test_req_010_index_of_runs.py`: `test_ac3_a_runs_title_leads_to_its_page` |
| TC-010-4 | REQ-010, criterion 4 | the index offers the multi-graph button; checked in a real browser | `Tests/Runs/test_req_010_index_of_runs.py`: `test_ac4_index_has_the_multi_graph_button`, `test_ac4_several_rows_can_be_selected` |
| TC-010-B | REQ-010, in a browser | REQ-010, AC 1 and 2: the drawn table lists the public runs, with who ran each, and not the private one; REQ-010, AC 3: clicking a title in the table opens that run's page; REQ-010, AC 4: rows ticked before a search are still ticked when the search is cleared | `Tests/Browser/test_browser_index.py`: `test_req010_ac1_and_ac2_table_has_a_row_for_each_run_the_visitor_may_see`, `test_req010_ac3_choosing_a_title_opens_the_runs_page`, `test_req010_ac4_ticked_rows_stay_ticked_through_a_search` |
| TC-011-1 | REQ-011, criterion 1 | searching finds a run by how its title begins, whatever its capitals; searching finds runs by how the name of the person who ran them begins; searching finds a run by a word from the middle of its title (and 2 more) | `Tests/Runs/test_req_011_search_sort_and_filter_runs.py`: `test_ac1_search_finds_a_run_by_the_start_of_its_title`, `test_ac1_search_finds_runs_by_the_start_of_the_run_by_name`, `test_ac1_search_finds_text_in_the_middle_of_a_title`, `test_ac1_search_finds_text_in_the_middle_of_the_run_by_name`, `test_ac1_search_finds_text_in_the_description` |
| TC-011-2 | REQ-011, criterion 2 | sorting by title puts the runs in alphabetical order, and the reverse; the index has a run date column to sort by (see REQ-010) | `Tests/Runs/test_req_011_search_sort_and_filter_runs.py`: `test_ac2_index_can_be_sorted_by_title`, `test_ac2_index_can_be_sorted_by_run_date` |
| TC-011-3 | REQ-011, criterion 3 | waits for the client | `Tests/Runs/test_req_011_search_sort_and_filter_runs.py`: `test_ac3_filter_by_enzyme` |
| TC-011-B | REQ-011, in a browser | REQ-011, AC 1: typing in the search box leaves only the matching run; REQ-011, AC 2: clicking the title column's heading puts the runs in alphabetical order | `Tests/Browser/test_browser_index.py`: `test_req011_ac1_typing_in_the_search_box_narrows_the_table`, `test_req011_ac2_choosing_the_title_heading_sorts_by_title` |
| TC-012-1 | REQ-012, criterion 1 | a Student gets the upload page; a Public account is sent away from the upload page; the index shows its Upload button to a Student, and not to a Public account | `Tests/Runs/test_req_012_upload_a_run.py`: `test_ac1_upload_page_opens_for_a_student`, `test_ac1_upload_page_is_refused_to_a_public_account`, `test_ac1_index_offers_upload_only_to_those_who_may` |
| TC-012-2 | REQ-012, criterion 2 | the form has a field for each item the requirement lists | `Tests/Runs/test_req_012_upload_a_run.py`: `test_ac2_form_asks_for_everything_the_requirement_lists` |
| TC-012-3 | REQ-012, criterion 3 | the run takes its date, units and number of points from the file's header; the run holds every point of the file, in order, with nothing changed; the lines after the data points (the extended data) are kept with the run (and 1 more) | `Tests/Runs/test_req_012_upload_a_run.py`: `test_ac3_header_values_are_read`, `test_ac3_every_data_point_is_read`, `test_ac3_extended_data_is_kept`, `test_ac3_upload_records_who_uploaded` |
| TC-012-4 | REQ-012, criterion 4 | a .csv file that is not an instrument export makes no run, and a message says why; a file whose header promises more points than it holds makes no run; a file with another extension makes no run | `Tests/Runs/test_req_012_upload_a_run.py`: `test_ac4_file_in_another_format_is_refused_with_a_message`, `test_ac4_file_cut_short_is_refused`, `test_ac4_file_that_is_not_csv_is_refused` |
| TC-012-5 | REQ-012, criterion 5 | after a successful upload the user is sent to the new run's page; a Student who ticks "visible to students" sees the page of the run just uploaded; a Student who ticks neither box still sees the page of the run just uploaded | `Tests/Runs/test_req_012_upload_a_run.py`: `test_ac5_user_is_sent_to_the_new_runs_page`, `test_ac5_user_sees_the_new_runs_page_when_students_may_see_it`, `test_ac5_student_sees_the_page_of_their_own_hidden_run` |
| TC-012-6 | REQ-012, criterion 6 | waits for the client | `Tests/Runs/test_req_012_upload_a_run.py`: `test_ac6_which_file_types` |
| TC-012-B | REQ-012, in a browser | REQ-012, AC 1: a Student has an Upload button, and it opens the upload page; a Public account has none | `Tests/Browser/test_browser_index.py`: `test_req012_ac1_upload_button_is_drawn_only_for_those_who_may_upload` |
| TC-012-B | REQ-012, in a browser | REQ-012 and REQ-017: a Student opens the upload page from the index, fills in the form, | `Tests/Browser/test_browser_journeys.py`: `test_req012_and_req017_student_uploads_a_file_and_sees_its_graph` |
| TC-013-1 | REQ-013, criterion 1 | a description of exactly 2,000 characters is accepted; one character more is refused, and no run is made; the form tells the user the limit | `Tests/Runs/test_req_013_describe_a_run.py`: `test_ac1_description_of_2000_characters_is_accepted`, `test_ac1_description_of_2001_characters_is_refused`, `test_ac1_form_says_what_the_limit_is` |
| TC-013-2 | REQ-013, criterion 2 | the run's page shows the description | `Tests/Runs/test_req_013_describe_a_run.py`: `test_ac2_description_is_shown_on_the_runs_page` |
| TC-014-1 | REQ-014, criterion 1 | an Administrator's view of the run has the Edit control; a Public account's view of the run has no Edit control | `Tests/Runs/test_req_014_edit_a_runs_details.py`: `test_ac1_runs_page_offers_edit_to_an_administrator`, `test_ac1_runs_page_does_not_offer_edit_to_a_public_account` |
| TC-014-2 | REQ-014, criterion 2 | an edit changes the title, the description and both visibility choices; data sent with an edit is ignored | `Tests/Runs/test_req_014_edit_a_runs_details.py`: `test_ac2_title_description_and_visibility_can_be_changed`, `test_ac2_measured_data_cannot_be_changed` |
| TC-014-3 | REQ-014, criterion 3 | straight after an edit, the run's page and the index show the new title | `Tests/Runs/test_req_014_edit_a_runs_details.py`: `test_ac3_change_is_shown_on_the_runs_page_and_in_the_index` |
| TC-015-1 | REQ-015, criterion 1 | an Administrator's view of the run has the Delete control; a Student's view of the run has no Delete control; a Student who sends the delete request anyway deletes nothing | `Tests/Runs/test_req_015_delete_a_run.py`: `test_ac1_runs_page_offers_delete_to_an_administrator`, `test_ac1_runs_page_does_not_offer_delete_to_a_student`, `test_ac1_students_attempt_to_delete_changes_nothing` |
| TC-015-2 | REQ-015, criterion 2 | the Delete control asks "are you sure?" before sending; checked in a real browser | `Tests/Runs/test_req_015_delete_a_run.py`: `test_ac2_delete_control_asks_for_confirmation`, `test_ac2_cancelling_the_confirmation_deletes_nothing` |
| TC-015-3 | REQ-015, criterion 3 | after deletion the run is not in the index, and its address is not found; after deletion a comparison that names the run is not found | `Tests/Runs/test_req_015_delete_a_run.py`: `test_ac3_deleted_run_is_gone_from_the_index_and_its_address`, `test_ac3_deleted_run_is_gone_from_graphs` |
| TC-015-B | REQ-015, in a browser | REQ-015, AC 2: Delete asks "are you sure?", and Cancel leaves the run in place; REQ-015, AC 2 and 3: Delete, then OK, removes the run | `Tests/Browser/test_browser_run_page.py`: `test_req015_ac2_cancelling_the_confirmation_deletes_nothing`, `test_req015_ac2_confirming_deletes_the_run` |
| TC-016-1 | REQ-016, criterion 1 | the run's page links to the run's data file | `Tests/Runs/test_req_016_download_a_runs_data.py`: `test_ac1_runs_page_has_a_download_link` |
| TC-016-2 | REQ-016, criterion 2 | the file the site keeps is, byte for byte, the file that was uploaded; a person downloads a run on the running site and compares it with the original | `Tests/Runs/test_req_016_download_a_runs_data.py`: `test_ac2_stored_file_is_the_uploaded_file_unchanged`, `test_ac2_downloaded_file_matches_the_upload` |
| TC-016-3 | REQ-016, criterion 3 | waits for the client | `Tests/Runs/test_req_016_download_a_runs_data.py`: `test_ac3_download_format` |
| M-016-2 | REQ-016, criterion 2 | A downloaded file matches the upload (by hand) | `Tests/manual-checks.md`, M-016-2 |
| TC-017-1 | REQ-017, criterion 1 | the page gives the graph the wavelengths as x and the signal as y | `Tests/Graphs/test_req_017_graph_of_a_single_run.py`: `test_ac1_wavelength_goes_to_the_horizontal_axis_and_signal_to_the_vertical` |
| TC-017-2 | REQ-017, criterion 2 | the page carries the units the file gave for each axis; checked in a real browser | `Tests/Graphs/test_req_017_graph_of_a_single_run.py`: `test_ac2_units_come_from_the_file`, `test_ac2_both_axes_are_labelled_on_the_graph` |
| TC-017-3 | REQ-017, criterion 3 | checked in a real browser | `Tests/Graphs/test_req_017_graph_of_a_single_run.py`: `test_ac3_axis_ranges_have_round_numbers` |
| TC-017-4 | REQ-017, criterion 4 | uploading two files makes two runs, each with its own points; checked in a real browser | `Tests/Graphs/test_req_017_graph_of_a_single_run.py`: `test_ac4_each_data_file_is_one_run`, `test_ac4_each_run_is_one_line` |
| TC-017-B | REQ-017, in a browser | REQ-017, AC 4: the graph of one run has one line; REQ-017, AC 1: the line has the wavelengths across and the signal up; REQ-017, AC 2: each axis is labelled, on the drawing, with the units from the file (and 1 more) | `Tests/Browser/test_browser_run_page.py`: `test_req017_ac4_graph_has_one_line`, `test_req017_ac1_line_is_drawn_from_the_runs_points`, `test_req017_ac2_both_axes_are_labelled_with_the_files_units`, `test_req017_ac3_tick_marks_are_at_round_numbers` |
| TC-018-1 | REQ-018, criterion 1 | the page gives the graph the voltages, and has a control to show them | `Tests/Graphs/test_req_018_show_the_voltage.py`: `test_ac1_voltage_can_be_shown` |
| TC-018-2 | REQ-018, criterion 2 | a run whose voltage goes above 600 says so on its page; a run whose voltage stays below 600 carries no warning | `Tests/Graphs/test_req_018_show_the_voltage.py`: `test_ac2_page_says_so_when_the_voltage_is_above_600`, `test_ac2_page_does_not_warn_when_the_voltage_stays_below_600` |
| TC-018-3 | REQ-018, criterion 3 | waits for the client | `Tests/Graphs/test_req_018_show_the_voltage.py`: `test_ac3_unit_and_marking` |
| TC-018-B | REQ-018, in a browser | REQ-018, AC 1: the "Display HT [V]" button redraws the line from the voltages, and relabels the axis | `Tests/Browser/test_browser_run_page.py`: `test_req018_ac1_display_voltage_draws_the_voltage` |
| TC-019-1 | REQ-019, criterion 1 | waits for the client | `Tests/Graphs/test_req_019_show_data_over_time.py`: `test_ac1_data_over_time` |
| TC-020-1 | REQ-020, criterion 1 | a run with temperature data can be drawn on three axes | `Tests/Graphs/test_req_020_temperature_as_a_third_axis.py`: `test_ac1_run_with_temperature_data_has_three_axes` |
| TC-020-2 | REQ-020, criterion 2 | a run without temperature data offers no third axis | `Tests/Graphs/test_req_020_temperature_as_a_third_axis.py`: `test_ac2_run_without_temperature_data_offers_no_third_axis` |
| TC-020-3 | REQ-020, criterion 3 | waits for the client | `Tests/Graphs/test_req_020_temperature_as_a_third_axis.py`: `test_ac3_how_to_draw_temperature` |
| TC-021-1 | REQ-021, criterion 1 | comparing two runs gives one page with both runs' data | `Tests/Graphs/test_req_021_compare_several_runs.py`: `test_ac1_one_graph_with_a_line_for_each_run` |
| TC-021-2 | REQ-021, criterion 2 | twelve runs can be compared at once | `Tests/Graphs/test_req_021_compare_several_runs.py`: `test_ac2_no_fixed_limit_on_the_number_of_runs` |
| TC-021-3 | REQ-021, criterion 3 | runs with different units give a message, and no graph; the message names the run that does not fit | `Tests/Graphs/test_req_021_compare_several_runs.py`: `test_ac3_runs_that_cannot_share_axes_are_not_graphed_together`, `test_ac3_user_is_told_which_runs_are_the_problem` |
| TC-021-4 | REQ-021, criterion 4 | a Public account that types a hidden run's number gets no graph of it; a Student who adds a hidden run's number gets a graph without it | `Tests/Graphs/test_req_021_compare_several_runs.py`: `test_ac4_public_account_cannot_graph_a_hidden_run_by_typing_its_number`, `test_ac4_student_sees_only_permitted_runs_in_a_comparison` |
| TC-021-B | REQ-021, in a browser | REQ-021, AC 1: three runs give three drawn lines, named after the runs | `Tests/Browser/test_browser_comparison.py`: `test_req021_ac1_one_line_is_drawn_for_each_run` |
| TC-021-B | REQ-021, in a browser | REQ-010, AC 4, and REQ-021, AC 1: tick two rows, press Multi-Graph, and one graph has a line for each | `Tests/Browser/test_browser_index.py`: `test_req021_ac1_ticking_two_runs_and_multi_graph_opens_one_graph` |
| TC-022-1 | REQ-022, criterion 1 | the comparison page has a control for each quantity in the runs | `Tests/Graphs/test_req_022_choose_what_a_comparison_shows.py`: `test_ac1_comparison_offers_the_quantities_the_runs_share` |
| TC-022-2 | REQ-022, criterion 2 | checked in a real browser | `Tests/Graphs/test_req_022_choose_what_a_comparison_shows.py`: `test_ac2_each_line_can_be_hidden_and_shown_again` |
| TC-022-3 | REQ-022, criterion 3 | waits for the client | `Tests/Graphs/test_req_022_choose_what_a_comparison_shows.py`: `test_ac3_which_parameters` |
| TC-022-B | REQ-022, in a browser | REQ-022, AC 1: "Display HT [V]" redraws the lines from the voltages; REQ-022, AC 2: choosing a run in the legend hides its line; choosing it again brings it back | `Tests/Browser/test_browser_comparison.py`: `test_req022_ac1_display_voltage_redraws_every_line`, `test_req022_ac2_a_line_can_be_hidden_and_shown_again` |
| TC-023-1 | REQ-023, criterion 1 | checked in a real browser | `Tests/Graphs/test_req_023_choose_line_colours.py`: `test_ac1_each_run_starts_with_a_different_colour` |
| TC-023-2 | REQ-023, criterion 2 | the comparison page has a colour chooser; a person changes a line's colour in the browser | `Tests/Graphs/test_req_023_choose_line_colours.py`: `test_ac2_page_has_a_control_for_changing_a_lines_colour`, `test_ac2_changing_a_colour_changes_the_line` |
| TC-023-3 | REQ-023, criterion 3 | the comparison page offers marker shapes and line styles as well as colours; checked in a real browser | `Tests/Graphs/test_req_023_choose_line_colours.py`: `test_ac3_lines_can_be_told_apart_without_colour`, `test_ac3_lines_differ_by_more_than_colour_when_first_drawn` |
| TC-023-B | REQ-023, in a browser | REQ-023, AC 1: the three lines are drawn in three colours; REQ-023, AC 3: each line has its own combination of line style and marker shape | `Tests/Browser/test_browser_comparison.py`: `test_req023_ac1_each_line_starts_with_a_different_colour`, `test_req023_ac3_lines_differ_by_more_than_colour` |
| M-023-2 | REQ-023, criterion 2 | Changing a colour changes the line (by hand) | `Tests/manual-checks.md`, M-023-2 |
| TC-024-1 | REQ-024, criterion 1 | checked in a real browser | `Tests/Graphs/test_req_024_inspect_points_and_zoom.py`: `test_ac1_pointing_at_a_line_shows_the_values` |
| TC-024-2 | REQ-024, criterion 2 | checked in a real browser | `Tests/Graphs/test_req_024_inspect_points_and_zoom.py`: `test_ac2_zoom_to_a_region_and_back` |
| TC-024-3 | REQ-024, criterion 3 | a person highlights a point | `Tests/Graphs/test_req_024_inspect_points_and_zoom.py`: `test_ac3_a_chosen_point_stays_marked` |
| TC-024-B | REQ-024, in a browser | REQ-024, AC 1: with the pointer on a data point, a label shows the point's values; REQ-024, AC 2: dragging across part of the graph zooms to it; a double click returns to the whole run | `Tests/Browser/test_browser_run_page.py`: `test_req024_ac1_pointing_at_a_point_shows_its_values`, `test_req024_ac2_dragging_zooms_in_and_a_double_click_shows_everything_again` |
| M-024-3 | REQ-024, criterion 3 | A chosen point stays marked (by hand) | `Tests/manual-checks.md`, M-024-3 |
| TC-025-1 | REQ-025, criterion 1 | waits for the client | `Tests/Graphs/test_req_025_add_and_subtract_runs.py`: `test_ac1_add_and_subtract_runs` |
| TC-026-1 | REQ-026, criterion 1 | the home, About, index and sign-in pages each have a "Help" link | `Tests/HelpAndInformation/test_req_026_help_page.py`: `test_ac1_every_page_links_to_the_help_page` |
| TC-026-2 | REQ-026, criterion 2 | the help page explains finding, uploading, graphing and accounts, in numbered steps | `Tests/HelpAndInformation/test_req_026_help_page.py`: `test_ac2_help_explains_the_four_tasks_in_steps` |
| TC-027-1 | REQ-027, criterion 1 | the home, index and sign-in pages each link to the About page | `Tests/HelpAndInformation/test_req_027_about_page.py`: `test_ac1_every_page_links_to_the_about_page` |
| TC-027-2 | REQ-027, criterion 2 | the About page names the project and Dr. Sherrer; the About page talks about the index, a run's page, graphs and uploading | `Tests/HelpAndInformation/test_req_027_about_page.py`: `test_ac2_names_the_project_and_dr_sherrer`, `test_ac2_gives_a_tour_of_the_site` |
| TC-028-1 | REQ-028, criterion 1 | a person tries every page in each browser | `Tests/NonFunctional/test_req_028_works_in_current_browsers.py`: `test_ac1_every_page_works_in_chrome_firefox_and_edge` |
| TC-028-2 | REQ-028, criterion 2 | a person uses the site in a browser with no add-ons | `Tests/NonFunctional/test_req_028_works_in_current_browsers.py`: `test_ac2_nothing_has_to_be_installed` |
| TC-028-3 | REQ-028, criterion 3 | waits for the client | `Tests/NonFunctional/test_req_028_works_in_current_browsers.py`: `test_ac3_safari` |
| TC-028-B | REQ-028, in a browser | REQ-028, AC 1: no page a visitor can open writes a script error to the browser's console; REQ-028, AC 1: nor do the pages an Administrator uses | `Tests/Browser/test_browser_script_errors.py`: `test_req028_ac1_public_pages_have_no_script_errors`, `test_req028_ac1_administrators_pages_have_no_script_errors` |
| M-028-1 | REQ-028, criterion 1 | Every page works in Chrome, Firefox and Edge (by hand) | `Tests/manual-checks.md`, M-028-1 |
| M-028-2 | REQ-028, criterion 2 | Nothing has to be installed (by hand) | `Tests/manual-checks.md`, M-028-2 |
| TC-029-1 | REQ-029, criterion 1 | waits for the client | `Tests/NonFunctional/test_req_029_quick_response.py`: `test_ac1_quick_response` |
| TC-030-1 | REQ-030, criterion 1 | waits for the client | `Tests/NonFunctional/test_req_030_simple_interface.py`: `test_ac1_simple_interface` |
| TC-031-1 | REQ-031, criterion 1 | every page has a "viewport" line, which a narrow layout needs; checked in a real browser | `Tests/NonFunctional/test_req_031_usable_by_touch.py`: `test_ac1_every_page_tells_phones_to_use_their_own_width`, `test_ac1_every_page_fits_a_width_of_360_pixels` |
| TC-031-2 | REQ-031, criterion 2 | a person uses the site by touch, and with the keyboard alone | `Tests/NonFunctional/test_req_031_usable_by_touch.py`: `test_ac2_every_control_works_by_touch_and_by_keyboard` |
| TC-031-B | REQ-031, in a browser | REQ-031, AC 2: the Space key ticks the box that has the focus | `Tests/Browser/test_browser_index.py`: `test_req031_ac2_a_row_can_be_ticked_with_the_keyboard` |
| TC-031-B | REQ-031, in a browser | REQ-031, AC 1: the home, About, sign-in, account creation and upload pages fit the screen; REQ-031, AC 1: the index, a run's page and a comparison fit the screen | `Tests/Browser/test_browser_layout.py`: `test_req031_ac1_text_pages_fit_a_phone_360_pixels_wide`, `test_req031_ac1_index_and_run_pages_fit_a_phone_360_pixels_wide` |
| M-031-2 | REQ-031, criterion 2 | Every control works by touch and by keyboard (by hand) | `Tests/manual-checks.md`, M-031-2 |
| TC-032-1 | REQ-032, criterion 1 | after signing in on a second device, the first is still signed in | `Tests/NonFunctional/test_req_032_signed_in_on_several_devices.py`: `test_ac1_second_sign_in_does_not_end_the_first` |

## 15. Results

From `bash Tests/run-and-summarise.sh`:

Run on 2026-12-27, branch `development`, commit `255adec`.

| Requirement | Tests | Passed | Failed | Error | Not yet built | Built early | Skipped |
|---|---|---|---|---|---|---|---|
| REQ-001 Sign in with a username and password | 6 | 5 | 0 | 0 | 1 | 0 | 0 |
| REQ-002 Try again after a failed sign-in | 2 | 1 | 0 | 0 | 0 | 0 | 1 |
| REQ-003 Create an account | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| REQ-004 Give an account the Student or Administrator type | 5 | 4 | 0 | 0 | 0 | 0 | 1 |
| REQ-005 Sign in with a College Google account | 4 | 1 | 0 | 0 | 0 | 0 | 3 |
| REQ-006 Reset a forgotten password | 7 | 5 | 0 | 0 | 0 | 0 | 2 |
| REQ-007 Help with signing in | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| REQ-008 Three account types with different permissions | 12 | 10 | 0 | 0 | 0 | 0 | 2 |
| REQ-009 Choose who can see a run | 6 | 4 | 0 | 0 | 1 | 0 | 1 |
| REQ-010 Index of runs | 6 | 4 | 0 | 0 | 1 | 0 | 1 |
| REQ-011 Search, sort and filter runs | 8 | 3 | 0 | 0 | 4 | 0 | 1 |
| REQ-012 Upload a run | 15 | 12 | 0 | 0 | 2 | 0 | 1 |
| REQ-013 Describe a run in up to 2,000 characters | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| REQ-014 Edit a run's details | 5 | 5 | 0 | 0 | 0 | 0 | 0 |
| REQ-015 Delete a run | 7 | 6 | 0 | 0 | 0 | 0 | 1 |
| REQ-016 Download a run's data | 4 | 2 | 0 | 0 | 0 | 0 | 2 |
| REQ-017 Graph of a single run | 6 | 3 | 0 | 0 | 0 | 0 | 3 |
| REQ-018 Show the voltage | 4 | 2 | 0 | 0 | 1 | 0 | 1 |
| REQ-019 Show data over time | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REQ-020 Show temperature as a third axis | 3 | 0 | 0 | 0 | 2 | 0 | 1 |
| REQ-021 Compare several runs on one graph | 6 | 5 | 0 | 0 | 1 | 0 | 0 |
| REQ-022 Choose what a comparison shows | 3 | 1 | 0 | 0 | 0 | 0 | 2 |
| REQ-023 Choose line colours | 5 | 2 | 0 | 0 | 0 | 0 | 3 |
| REQ-024 Inspect points and zoom | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| REQ-025 Add and subtract runs | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REQ-026 Help page | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| REQ-027 About page | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| REQ-028 Works in current browsers with nothing to install | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| REQ-029 Quick response | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REQ-030 Simple interface | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REQ-031 Usable by touch as well as mouse and keyboard | 3 | 1 | 0 | 0 | 0 | 0 | 2 |
| REQ-032 Signed in on several devices at once | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| **All** | **146** | **91** | **0** | **0** | **17** | **0** | **38** |

Result: `OK`.

"Not yet built" counts tests for requirements nobody has built yet; they are expected, and do not make the result NOT OK. "Built early" counts tests still marked "not yet built" that now pass: take the mark off.

## 16. Approvals

| Role | Name | Date |
|---|---|---|
| QA lead | | |
| Project lead | | |
| Client | | |

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
