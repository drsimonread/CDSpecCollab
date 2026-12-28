# Software Requirements Specification: CDSpecCollab

This specification gathers the requirements from the five earlier Software Requirements Specifications (Fall 2020 to Fall 2026), the 2021 FAQ and the client's user-story notes into the course's standard SRS format. It renumbers every requirement (REQ-001 onwards); section 8 is a concordance showing where each one came from, and where each numbered item of the old documents went.

BEWARE: every requirement here starts in the Draft column of the requirements board. The old documents do not record what the client agreed or what has been tested, so each requirement needs checking with the client and against the site before it moves on. Passages in square brackets are open questions for the client.

## 1. Introduction

### 1.1 Purpose

CDSpecCollab is a web application in which the readings from St. Mary's College of Maryland's circular dichroism spectrometer are stored, shared, graphed and compared, for research and teaching. This document says what the application must do. It is written for the client (Dr. Sherrer), for the team building the application, and for next year's team.

### 1.2 Scope

The software will:

- store runs uploaded from the spectrometer's exported files, with a description of each;
- control who can see, upload, edit and delete runs through three account types;
- graph a run, and compare several runs on one graph;
- let users search the runs and download their data.

The software will not:

- control the spectrometer or collect data from it directly: runs arrive as files exported by the instrument's own software;
- replace analysis software: users download data to finish their analysis elsewhere;
- say how each requirement is built or tested (those belong in the issues, the design document and the test plan).

### 1.3 Definitions

| Term | Meaning |
|---|---|
| CD spectrometer | The circular dichroism spectrometer, an instrument that measures how a sample absorbs left and right circularly polarised light at each wavelength |
| Run | One measurement made on the spectrometer: one exported file, stored with its title, description and details. Earlier documents also say "data", "molecule data" and "spec run" |
| Index | The page listing the runs a user may see |
| Multi-graph | A graph showing several runs together. Earlier documents also say "compare contrast" |
| Public, Student, Administrator | The three account types (REQ-008) |
| Visibility | Who may see a run: the public, students, or administrators only (REQ-009) |
| OIT | The College's Office of Information Technology |

### 1.4 References

- [SRS, Fall 2026 (version 5.0)](../Core%20Documentation%20by%20Semester/2026FA%20Documentation/FA26-SRS.md)
- [SRS, Spring 2023 (version 4.0)](../Core%20Documentation%20by%20Semester/2023SP%20Documentation/SP23%20SRS.md)
- [SRS, Fall 2022 (version 3.0)](../Core%20Documentation%20by%20Semester/2022FA%20Documentation/FA22%20SRS.md)
- [SRS, Spring 2021 (version 2.0)](../Core%20Documentation%20by%20Semester/2021SP%20Documentation/SP21%20SRS.md)
- [SRS, Fall 2020 (version 1.0)](../Core%20Documentation%20by%20Semester/2020FA%20Documentation/FA20%20SRS.md)
- [FAQ, March 22, 2021](../Meetings%20with%20Client/2021.3.22%20FAQ.md)
- [Client user-story notes](../Meetings%20with%20Client/UserStory_Questions.md)
- [Traceability matrix, Fall 2026](../Core%20Documentation%20by%20Semester/2026FA%20Documentation/FA26-Traceability-Matrix.md), which uses the Fall 2026 SRS's numbering

## 2. Overall Description

### 2.1 Product perspective

The application continues a system first built by the capstone classes of Fall 2020 and Spring 2021 and maintained since. It is a Django web application with a PostgreSQL database. It takes its data from files exported by the spectrometer's software (Jasco), sends email for account confirmation and password resets, and lets College members sign in with Google.

### 2.2 Users

| User class | Who they are | What they need from the software |
|---|---|---|
| Public | Anyone with an account and no further permission, such as researchers elsewhere | To find, view, graph and download the runs made public |
| Student | Students working with the instrument, given the type by an administrator | The same for student-visible runs, and to upload their own runs |
| Administrator | Dr. Sherrer and those she appoints | Everything: all runs, editing and deleting, and managing accounts |

### 2.3 Operating environment

- This version has not been released. Hosting is to be agreed with OIT; the meeting of Sept. 22, 2022 described two servers: a web server (nginx in front of Django) and a PostgreSQL database server.
- Developers run the application on their own Google Cloud virtual machines, with Python and Django, on a SQLite database for development (the onboarding guides in `docs`).
- Users need a computer or tablet with a current web browser (REQ-028) and an internet connection. The earlier SRS's hardware list (2 GB of memory, a 2 GHz processor, a 360p display) describes any such device and is not kept as requirements.
- [Open question: the earlier SRS says "the system shall run on Windows 11, Version 22H2". The servers run Linux and users need only a browser; if this meant the lab computer beside the instrument, say so here.]

### 2.4 Constraints

- Every page must meet WCAG 2.1 AA.
- Hosting is OIT's to decide: it controls the servers, the site's certificate and what may be released.
- The application is written in Python with Django. The finished site keeps its data in a MariaDB database, the same database server as Chesapeake Community Connect; developers use a SQLite file.
- Keys and passwords are never kept in the repository (student guide 09a).

### 2.5 Assumptions and dependencies

- The spectrometer's software goes on exporting runs in the format the application reads.
- Account confirmation and password reset depend on the site being able to send email; how the released site will send it is not settled (the meeting notes of Oct. 17, 2024 describe sign-in failing when it cannot).
- Signing in with Google depends on a Google Cloud project owned by the College or the client.
- OIT keeps the site's certificate current.

## 3. Requirements Index

Every requirement in sections 4 and 5, with its card on the requirements board. This document does not say how far a requirement has got; its card does ([19 Use the requirements board](../../docs/19-use-the-requirements-board.md)). Keep this table in step with the requirements themselves.

| ID | Title | Card |
|---|---|---|
| REQ-001 | Sign in with a username and password | #109 |
| REQ-002 | Try again after a failed sign-in | #110 |
| REQ-003 | Create an account | #111 |
| REQ-004 | Give an account the Student or Administrator type | #112 |
| REQ-005 | Sign in with a College Google account | #113 |
| REQ-006 | Reset a forgotten password | #114 |
| REQ-007 | Help with signing in | #115 |
| REQ-008 | Three account types with different permissions | #116 |
| REQ-009 | Choose who can see a run | #117 |
| REQ-010 | Index of runs | #118 |
| REQ-011 | Search, sort and filter runs | #119 |
| REQ-012 | Upload a run | #120 |
| REQ-013 | Describe a run in up to 2,000 characters | #121 |
| REQ-014 | Edit a run's details | #122 |
| REQ-015 | Delete a run | #123 |
| REQ-016 | Download a run's data | #124 |
| REQ-017 | Graph of a single run | #125 |
| REQ-018 | Show the voltage | #126 |
| REQ-019 | Show data over time | #127 |
| REQ-020 | Show temperature as a third axis | #128 |
| REQ-021 | Compare several runs on one graph | #129 |
| REQ-022 | Choose what a comparison shows | #130 |
| REQ-023 | Choose line colours | #131 |
| REQ-024 | Inspect points and zoom | #132 |
| REQ-025 | Add and subtract runs | #133 |
| REQ-026 | Help page | #134 |
| REQ-027 | About page | #135 |
| REQ-028 | Works in current browsers with nothing to install | #140 |
| REQ-029 | Quick response | #137 |
| REQ-030 | Simple interface | #141 |
| REQ-031 | Usable by touch as well as mouse and keyboard | #142 |
| REQ-032 | Signed in on several devices at once | #139 |
| REQ-033 | Safe settings by default | #136 |
| REQ-034 | Meets WCAG 2.1 at level AA | #138 |

## 4. Functional Requirements

### 4.1 Accounts and signing in

#### REQ-001: Sign in with a username and password

**Statement:** A visitor with an account can sign in from a sign-in page.

**Reason:** Uploading, and seeing runs that are not public, depend on knowing who the user is.

**Acceptance criteria:**

1. The sign-in page is reachable from every page while the visitor is signed out.
2. It has a field for the account name (or email address) and a field for the password.
3. Correct details sign the user in and show the index of runs.
4. Wrong details leave the visitor on the sign-in page with a message that does not say which of the two was wrong.

**Source:** SRS Fall 2026 2.1.1, 2.1.1.2; section 5 of the same document.

**Issues:** Card #109. Built by: #74 (D-4.3).

**Tests:** `Tests/Accounts/test_req_001_sign_in.py`; browser tests in `Tests/Browser/test_browser_journeys.py`.

#### REQ-002: Try again after a failed sign-in

**Statement:** A visitor whose sign-in fails can try again, up to a limit.

**Reason:** People mistype passwords; a limit slows down anyone guessing them.

**Acceptance criteria:**

1. After a failed attempt the sign-in form is shown again, ready for another try.
2. [Open question for the client: is there a limit on attempts, and what happens when it is reached? The Fall 2020 SRS suggested "possible 3 retry limit"; later versions say only that the user can try again; the site at present limits only the administration page (5 failures, then 30 minutes).]

**Source:** SRS Fall 2026 2.1.1.3.

**Issues:** Card #110. None yet to build it.

**Tests:** `Tests/Accounts/test_req_002_try_again_after_a_failed_sign_in.py`.

#### REQ-003: Create an account

**Statement:** A visitor can create an account from an account creation page.

**Reason:** Students and outside researchers need accounts of their own before an administrator can give them more access.

**Acceptance criteria:**

1. The account creation page is reachable from the sign-in page.
2. It asks for an email address and a password, and asks for the password twice.
3. If the two passwords differ, no account is made and a message says so.
4. The new account must confirm its email address through a link sent to that address before it can sign in.
5. A new account has the Public account type (REQ-008).

**Source:** SRS Fall 2026 2.1.1.1, 2.2.1, 2.2.2, 2.2.4; FAQ, March 22, 2021.

**Issues:** Card #111. None yet to build it.

**Tests:** `Tests/Accounts/test_req_003_create_an_account.py`.

#### REQ-004: Give an account the Student or Administrator type

**Statement:** An administrator can give an account the Student or Administrator type.

**Reason:** Only people Dr. Sherrer trusts should be able to upload or change data.

**Acceptance criteria:**

1. An administrator can change the account type of any account, and the change takes effect at that user's next page.
2. A user cannot change their own account type.
3. [Open question for the client: every SRS says the application "shall give a user a key for student or admin creation", while the 2021 FAQ says an administrator grants the Student type on request. Is a key (a code entered at sign-up) still wanted, or is granting by an administrator enough?]

**Source:** SRS Fall 2026 2.2.3; FAQ, March 22, 2021.

**Issues:** Card #112. None yet to build it.

**Tests:** `Tests/Accounts/test_req_004_give_an_account_a_type.py`.

#### REQ-005: Sign in with a College Google account

**Statement:** A user with a St. Mary's College Google account can sign in with it instead of a password.

**Reason:** Students already have a College account, and one fewer password is one fewer to forget.

**Acceptance criteria:**

1. The sign-in page offers a button to sign in with Google.
2. A first sign-in with Google makes a Public account for that address without asking for a password.
3. Cancelling at Google returns the visitor to the sign-in page, signed out.
4. [Open question for the client: should Google sign-in be limited to smcm.edu addresses?]

**Source:** FAQ, March 22, 2021; the site's About page.

**Issues:** Card #113. None yet to build it.

**Tests:** `Tests/Accounts/test_req_005_sign_in_with_google.py`; manual checks M-005-2, M-005-3 in `Tests/manual-checks.md`.

#### REQ-006: Reset a forgotten password

**Statement:** A user who has forgotten their password can set a new one through a link sent to their email address.

**Reason:** Without it, a user who forgets their password loses access to their account.

**Acceptance criteria:**

1. The sign-in page has a "Forgot password" link to a page with one field, for an email address.
2. After the form is submitted, the page says that an email has been sent, below the field, whether or not the address belongs to an account.
3. The email contains a link that lets the user choose a new password, once.
4. [Open question: how long the link stays valid.]

**Source:** SRS Fall 2026 2.1.1.4, 2.3.1, 2.3.2, 2.3.3; section 5 of the same document.

**Issues:** Card #114. None yet to build it.

**Tests:** `Tests/Accounts/test_req_006_reset_a_forgotten_password.py`; manual check M-006-2 in `Tests/manual-checks.md`.

#### REQ-007: Help with signing in

**Statement:** A visitor can open help about signing in from the sign-in page.

**Reason:** A visitor who cannot sign in cannot reach help that sits behind the sign-in.

**Acceptance criteria:**

1. The sign-in page has a "Help" link that works while signed out.
2. The help it opens covers creating an account, signing in with Google and resetting a password.

**Source:** SRS Fall 2026 2.1.1.5.

**Issues:** Card #115. Built by: #81 (D-6.1).

**Tests:** `Tests/Accounts/test_req_007_help_with_signing_in.py`.

#### REQ-008: Three account types with different permissions

**Statement:** The system gives each account one of three types (Public, Student or Administrator), and the type decides what its user may do.

**Reason:** The database serves the public, students and the instructors who run the instrument, who need different amounts of control.

**Acceptance criteria:**

1. A Public account can search, view, graph and download runs that are visible to the public, and nothing else.
2. A Student account can do the same for runs visible to students, and can upload runs.
3. An Administrator account can view, upload, edit, delete and download every run, and manage accounts.
4. A page or action the user's type does not allow is refused with a message, including when its address is typed in directly.
5. [Open question for the client: may a Student edit runs? The account-type requirements (2.8.1.2) say Students can edit; the upload requirements (2.6.1, 2.6.2) say upload and edit are "admin only"; the 2021 FAQ says only an administrator can edit, even the uploader's own run.]
6. [Open question for the client: can a visitor who is not signed in see public runs, or is a Public account needed?]
7. A newly installed copy of the site has the Student and Administrator account types, without anybody making them by hand.

**Source:** SRS Fall 2026 2.5.2, 2.8.1, 2.8.1.1, 2.8.1.2, 2.8.1.3; section 1.5 of the same document; FAQ, March 22, 2021; criterion 7 found by test, December 2026.

**Issues:** Card #116. Built by: #60 (D-1.2), #92 (tests for D-1.2).

**Tests:** `Tests/Accounts/test_req_008_three_account_types.py`.

#### REQ-009: Choose who can see a run

**Statement:** The person uploading a run chooses whether it is visible to the public, to students only, or to administrators only.

**Reason:** Unpublished results must not be visible to everyone, while teaching data should be.

**Acceptance criteria:**

1. The upload form has a choice for "visible to students" and one for "visible to the public"; both are off unless chosen.
2. A run visible to neither is listed, shown, graphed and downloaded only for administrators.
3. An administrator can change a run's visibility afterwards (REQ-014).

**Source:** SRS Fall 2026 2.5.2; FAQ, March 22, 2021.

**Issues:** Card #117. Built by: #64 (D-2.1), #66 (D-2.3), #94 (tests for D-2.3).

**Tests:** `Tests/Accounts/test_req_009_choose_who_can_see_a_run.py`; manual check M-009-2 in `Tests/manual-checks.md`.

### 4.2 Runs: uploading, finding and downloading

#### REQ-010: Index of runs

**Statement:** A user can see a table of the runs they are allowed to see, and open or select runs from it.

**Reason:** The index is the starting point for finding a run and for choosing runs to compare.

**Acceptance criteria:**

1. The index lists one run per row, with at least its title, who ran it, the run date and the upload date.
2. It lists only runs the user's account type may see (REQ-008, REQ-009).
3. Choosing a run's title opens that run's page (REQ-017).
4. Several rows can be selected at once, to compare them (REQ-021).
5. A user's index also lists the runs that user uploaded, whoever else may see them. (Assumed from the site as built; to be confirmed with the client.)

**Source:** SRS Fall 2026 2.5.1; criterion 5 found by test, December 2026.

**Issues:** Card #118. Built by: #73 (D-4.2).

**Tests:** `Tests/Runs/test_req_010_index_of_runs.py`; browser tests in `Tests/Browser/test_browser_index.py`.

#### REQ-011: Search, sort and filter runs

**Statement:** A user can search the index, and sort and filter it.

**Reason:** The client wants to find runs by date, name and specific enzyme as the database grows.

**Acceptance criteria:**

1. A search box narrows the index to runs whose title, description or "run by" name contains the text typed.
2. The index can be sorted by run date and by title.
3. [Open question for the client: how should runs be filtered by enzyme? Runs have no enzyme field at present.]

**Source:** SRS Fall 2026 2.5.3; client user-story notes (undated), questions 13 to 15.

**Issues:** Card #119. Built by: #72 (D-4.1), #73 (D-4.2).

**Tests:** `Tests/Runs/test_req_011_search_sort_and_filter_runs.py`; browser tests in `Tests/Browser/test_browser_index.py`.

#### REQ-012: Upload a run

**Statement:** A Student or Administrator can upload a data file from the spectrometer as a new run.

**Reason:** Getting the instrument's data into a shared, permanent place is the purpose of the system.

**Acceptance criteria:**

1. The upload page is offered only to account types allowed to upload (REQ-008).
2. The form asks for a title, who ran it, a description, the visibility (REQ-009), the data file, and the protein concentration, pathlength and number of amino acids.
3. A file in the instrument's export format is read completely: its header values, every data point and any extended data.
4. A file that is not in that format is refused with a message saying what is wrong, and no run is made.
5. After a successful upload the user sees the new run's page.
6. [Open question for the client: which file types? The SRS says "CSV or Text File" and "2 document types"; the 2021 FAQ and the site accept only .csv.]
7. The protein concentration, the path length and the number of amino acids must each be greater than zero.
8. The run's page shows the file's extended data.

**Source:** SRS Fall 2026 2.6.1, 2.9.1; FAQ, March 22, 2021; client user-story notes (undated); criteria 7 and 8 found by test, December 2026.

**Issues:** Card #120. Built by: #65 (D-2.2), #93 (tests for D-2.2), #69 (D-3.1), #96 (tests for D-3.1), #70 (D-3.2), #97 (tests for D-3.2).

**Tests:** `Tests/Runs/test_req_012_upload_a_run.py`; browser tests in `Tests/Browser/test_browser_index.py`, `Tests/Browser/test_browser_journeys.py`.

#### REQ-013: Describe a run in up to 2,000 characters

**Statement:** The person uploading a run can describe it in a text box that holds up to 2,000 characters.

**Reason:** The conditions of a run (sample, buffer, anything unusual) are what make its data usable later.

**Acceptance criteria:**

1. The description box accepts 2,000 characters and no more, and says so.
2. The description is shown on the run's page.

**Source:** SRS Fall 2026 2.6.3.

**Issues:** Card #121. None yet to build it.

**Tests:** `Tests/Runs/test_req_013_describe_a_run.py`.

#### REQ-014: Edit a run's details

**Statement:** An administrator can correct a run's title, description and visibility after it has been uploaded.

**Reason:** Mistakes in the details should not need the data to be uploaded again.

**Acceptance criteria:**

1. The run's page offers "Edit" only to account types allowed to edit (REQ-008).
2. The title, description and visibility can be changed; the measured data cannot.
3. The change is shown on the run's page and in the index straight away.

**Source:** SRS Fall 2026 2.6.2; FAQ, March 22, 2021.

**Issues:** Card #122. None yet to build it.

**Tests:** `Tests/Runs/test_req_014_edit_a_runs_details.py`.

#### REQ-015: Delete a run

**Statement:** An administrator can delete a run.

**Reason:** Runs uploaded by mistake, or twice, should not stay in the database.

**Acceptance criteria:**

1. The run's page offers "Delete" only to administrators.
2. Deleting asks for confirmation first.
3. A deleted run no longer appears in the index, in graphs or at its old address.
4. A user who may not delete a run is returned to the run's page, with a message.

**Source:** section 1.5 of the same document; the site's About page; criterion 4 found by test, December 2026.

**Issues:** Card #123. Built by: #67 (D-2.4), #95 (tests for D-2.4).

**Tests:** `Tests/Runs/test_req_015_delete_a_run.py`; browser tests in `Tests/Browser/test_browser_run_page.py`.

#### REQ-016: Download a run's data

**Statement:** A user can download the data of any run they are allowed to see.

**Reason:** Researchers finish their analysis elsewhere (in Excel, for example), so the data must come out as well as go in.

**Acceptance criteria:**

1. A run's page has a download link for its data.
2. The downloaded file holds every value of the original upload, unchanged (the client asked for export "without data loss or skewed data").
3. [Open question for the client: in which format, the original file or a tidied CSV, or both?]

**Source:** SRS Fall 2026 2.9.2; client user-story notes (undated), questions 1 and 11; FAQ, March 22, 2021.

**Issues:** Card #124. None yet to build it.

**Tests:** `Tests/Runs/test_req_016_download_a_runs_data.py`; manual check M-016-2 in `Tests/manual-checks.md`.

### 4.3 Graphs

#### REQ-017: Graph of a single run

**Statement:** A user can see a run's data as a graph on the run's page.

**Reason:** A graph is how a spectrum is read; the client's students now make them by hand in Excel.

**Acceptance criteria:**

1. The graph plots wavelength on the horizontal axis and the signal on the vertical axis.
2. Both axes are labelled with their quantity and units, taken from the file.
3. The axis ranges are chosen from the data, with round numbers at the tick marks.
4. Each data file is one run and one line on the graph.

**Source:** SRS Fall 2026 2.10.1.2, 2.10.2; client user-story notes (undated).

**Issues:** Card #125. None yet to build it.

**Tests:** `Tests/Graphs/test_req_017_graph_of_a_single_run.py`; browser tests in `Tests/Browser/test_browser_journeys.py`, `Tests/Browser/test_browser_run_page.py`.

#### REQ-018: Show the voltage

**Statement:** The graph of a run can show the detector voltage recorded with it.

**Reason:** The client treats a voltage above 600 as a warning that the reading may be unreliable.

**Acceptance criteria:**

1. The voltage can be shown for a run that has it.
2. Where the voltage is above 600, the run's page says so.
3. [Open question for the client: 600 in which unit, and should the warning mark the affected wavelengths?]

**Source:** SRS Fall 2026 2.10.2.1; client user-story notes (undated), question 8.

**Issues:** Card #126. Built by: #76 (D-5.1).

**Tests:** `Tests/Graphs/test_req_018_show_the_voltage.py`; browser tests in `Tests/Browser/test_browser_run_page.py`.

#### REQ-019: Show data over time

**Statement:** The graph of a run measured over time can use time as an axis.

**Reason:** Some experiments follow a sample as it changes, and the timeframe is one of the client's parameters of importance.

**Acceptance criteria:**

1. [Open question for the client: what does a "timeframe parameter (temporal scale)" look like in the instrument's files, and how should it be drawn?]

**Source:** SRS Fall 2026 2.10.2.2; client user-story notes (undated).

**Issues:** Card #127. Built by: #79 (D-5.4).

**Tests:** `Tests/Graphs/test_req_019_show_data_over_time.py`.

#### REQ-020: Show temperature as a third axis

**Statement:** The graph of a run measured at several temperatures can show temperature as a third axis.

**Reason:** Users sometimes change the temperature during a run, which the client calls notable.

**Acceptance criteria:**

1. A run with temperature data can be drawn with wavelength, signal and temperature on three axes.
2. A run without temperature data offers no third axis.
3. [Open question for the client: is a three-dimensional graph wanted, or one line for each temperature?]

**Source:** SRS Fall 2026 2.10.1.3; client user-story notes (undated), question 8.

**Issues:** Card #128. Built by: #78 (D-5.3).

**Tests:** `Tests/Graphs/test_req_020_temperature_as_a_third_axis.py`.

#### REQ-021: Compare several runs on one graph

**Statement:** A user can select several runs and see them drawn together on one graph.

**Reason:** Comparing spectra, by overlaying them, is the first thing the client asked the application to do.

**Acceptance criteria:**

1. Selecting two or more runs in the index and choosing the multi-graph button opens one graph with a line for each run.
2. There is no fixed limit on the number of runs.
3. Runs whose data cannot share axes cannot be graphed together; the user is told which runs are the problem.
4. A user sees only runs they are allowed to see, even when a run's number is typed into the address.

**Source:** SRS Fall 2026 2.10.1, 2.10.2.3; FAQ, March 22, 2021; client user-story notes (undated), questions 2, 3 and 10.

**Issues:** Card #129. Built by: #64 (D-2.1), #77 (D-5.2).

**Tests:** `Tests/Graphs/test_req_021_compare_several_runs.py`; browser tests in `Tests/Browser/test_browser_comparison.py`, `Tests/Browser/test_browser_index.py`.

#### REQ-022: Choose what a comparison shows

**Statement:** A user comparing runs can choose which quantity is graphed and which runs are shown.

**Reason:** Different questions need different readings from the same files.

**Acceptance criteria:**

1. The comparison graph offers a choice of the quantities the selected runs have in common.
2. Each run's line can be hidden and shown again without leaving the page.
3. [Open question for the client: which parameters should be offered for comparison?]

**Source:** SRS Fall 2026 2.10.1.1; FAQ, March 22, 2021; client user-story notes (undated), question 5.

**Issues:** Card #130. None yet to build it.

**Tests:** `Tests/Graphs/test_req_022_choose_what_a_comparison_shows.py`; browser tests in `Tests/Browser/test_browser_comparison.py`.

#### REQ-023: Choose line colours

**Statement:** A user comparing runs can choose the colour of each run's line.

**Reason:** Each line is a different molecule, and the client wants them told apart at a glance.

**Acceptance criteria:**

1. Each run on a comparison graph starts with a different colour.
2. The user can change any line's colour.
3. Lines are also told apart by something other than colour (a label or line style), for users who cannot distinguish the colours.

**Source:** FAQ, March 22, 2021; client user-story notes (undated).

**Issues:** Card #131. None yet to build it.

**Tests:** `Tests/Graphs/test_req_023_choose_line_colours.py`; manual check M-023-2 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_comparison.py`.

#### REQ-024: Inspect points and zoom

**Statement:** A user can zoom in on part of a graph and read the values at a point.

**Reason:** The client wants to point to particular features of a spectrum and view them in detail.

**Acceptance criteria:**

1. Pointing at a line shows the wavelength and signal at that point.
2. The user can zoom to a chosen region and return to the whole graph.
3. A chosen point can be highlighted so that it stays marked.

**Source:** client user-story notes (undated), question 12.

**Issues:** Card #132. None yet to build it.

**Tests:** `Tests/Graphs/test_req_024_inspect_points_and_zoom.py`; manual check M-024-3 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_run_page.py`.

#### REQ-025: Add and subtract runs

**Statement:** A user can make a new line on a graph by adding one run's data to another's, or subtracting it.

**Reason:** Subtracting a baseline or a buffer run is a routine step in analysing spectra.

**Acceptance criteria:**

1. [Open question for the client: "graph manipulation (add/subtract data for viewing/comparing purposes)" was asked for; which operations, and should the result be saved as a run?]

**Source:** client user-story notes (undated), question 12.

**Issues:** Card #133. Built by: #79 (D-5.4).

**Tests:** `Tests/Graphs/test_req_025_add_and_subtract_runs.py`.

### 4.4 Help and information

#### REQ-026: Help page

**Statement:** A user can open a help page that explains how to use the database.

**Reason:** New students should be able to use the site without being shown.

**Acceptance criteria:**

1. Every page links to the help page.
2. It explains, in steps, how to find a run, upload a run, graph runs and manage an account.

**Source:** SRS Fall 2026 2.4.1, 2.4.2.

**Issues:** Card #134. Built by: #81 (D-6.1).

**Tests:** `Tests/HelpAndInformation/test_req_026_help_page.py`.

#### REQ-027: About page

**Statement:** A user can open an About page that says what the system is, whose it is and how its parts fit together.

**Reason:** Visitors from outside the College need to know what they are looking at and whom to contact.

**Acceptance criteria:**

1. Every page links to the About page.
2. It names the project and Dr. Sherrer, and gives a short tour of the index, the run page, graphs and uploading.

**Source:** SRS Fall 2026 2.7.1.

**Issues:** Card #135. None yet to build it.

**Tests:** `Tests/HelpAndInformation/test_req_027_about_page.py`.

## 5. Non-Functional Requirements

Requirements about how well the software works rather than what it does, in the same format as section 4 and numbered in the same sequence. The earlier documents give no requirements for security or accessibility; WCAG 2.1 AA is a constraint on every page (section 2.4).

### 5.1 Security

#### REQ-033: Safe settings by default

**Statement:** The site runs with settings that are safe for public use unless a developer deliberately chooses otherwise.

**Reason:** In Django's debug mode, any error shows a visitor the site's code, settings and database queries.

**Acceptance criteria:**

1. Debug mode is off unless the `.env` file turns it on.
2. The site answers only to the host names the `.env` file lists.
3. The site hands out uploaded files only; an address under `/media/` never returns the site's own code or its `.env` file.

**Source:** Reading of the site's settings, December 2026. No earlier document asks for it.

**Issues:** Card #136. Built by: #59 (D-1.1), #91 (tests for D-1.1), #105 (D-1.5), #106 (tests for D-1.5).

**Tests:** None yet; asked for in #91 and #106.

### 5.2 Performance

#### REQ-029: Quick response

**Statement:** The system responds quickly enough that using it does not interrupt the user's work.

**Reason:** The client asked for a "quick UI response time".

**Acceptance criteria:**

1. [Open question for the client: no times have been agreed. Suggested starting point: the index and a run's page appear within 2 seconds, and a comparison of 10 runs within 5 seconds, on the College network.]

**Source:** client user-story notes (undated), question 3; SRS Fall 2026, section 5.

**Issues:** Card #137. None yet to build it.

**Tests:** `Tests/NonFunctional/test_req_029_quick_response.py`.

### 5.3 Accessibility

#### REQ-034: Meets WCAG 2.1 at level AA

**Statement:** Every page meets the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA.

**Reason:** Web sites of public colleges must be usable by people with disabilities. These criteria are the parts of WCAG a test can check, and the parts the site is known to miss.

**Acceptance criteria:**

1. Each graph has a sentence saying what it shows, and the page gives the same data as a table.
2. Every form control and text box has a label.
3. Every page has a title of its own, which names the page (a run's title names the run).
4. Every page has a "skip to content" link as its first control, one main region and one top-level heading.
5. All text has a contrast of 4.5:1 or better against its background, at every size.
6. An automatic checker (axe-core), run on every page signed out, as a Student and as an Administrator, reports no failure.
7. Every function can be used with the keyboard alone, and the control that has the focus can always be seen.

**Source:** WCAG 2.1; open issues 13, 32 and 45; an automatic check of every page, December 2026.

**Issues:** Card #138. Built by: #83 (D-7.1), #98 (tests for D-7.1), #84 (D-7.2), #85 (D-7.3), #87 (D-7.5), #99 (tests for D-7.5), #88 (D-7.6), #100 (tests for D-7.6), #89 (D-7.7).

**Tests:** None yet; asked for in #98, #99, #100.

### 5.4 Reliability and availability

#### REQ-032: Signed in on several devices at once

**Statement:** A user can be signed in on more than one device at the same time.

**Reason:** Students move between lab computers and their own laptops.

**Acceptance criteria:**

1. Signing in on a second device does not sign the user out on the first.

**Source:** FAQ, March 22, 2021.

**Issues:** Card #139. None yet to build it.

**Tests:** `Tests/NonFunctional/test_req_032_signed_in_on_several_devices.py`.

### 5.5 Usability and compatibility

#### REQ-028: Works in current browsers with nothing to install

**Statement:** The system works in the current versions of Chrome, Firefox and Edge, with nothing for the user to install.

**Reason:** Students use their own laptops and the College's computers.

**Acceptance criteria:**

1. Every page works in the current versions of Google Chrome, Mozilla Firefox and Microsoft Edge.
2. No plug-in, driver or other installation is asked of the user.
3. [Open question for the client: Safari is named in the system requirements (3.2) but not in the delivery list (6).]
4. Every page works when the browser can reach the site and nothing else: the site serves its own script libraries. (Assumed from the site as built; to be confirmed with the client.)

**Source:** SRS Fall 2026, sections 3.2 and 6; criterion 4 found by test, December 2026.

**Issues:** Card #140. Built by: #61 (D-1.3).

**Tests:** `Tests/NonFunctional/test_req_028_works_in_current_browsers.py`; manual checks M-028-1, M-028-2 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_script_errors.py`.

#### REQ-030: Simple interface

**Statement:** The interface stays simple while showing a useful amount of detail about the data.

**Reason:** The client compared what she wants to Excel: familiar, plain and quick to read.

**Acceptance criteria:**

1. [Open question for the client: "simplistic with good site visuals" needs a checkable form, such as the tasks a new student must manage without help.]

**Source:** client user-story notes (undated), questions 3 and 9.

**Issues:** Card #141. None yet to build it.

**Tests:** `Tests/NonFunctional/test_req_030_simple_interface.py`.

#### REQ-031: Usable by touch as well as mouse and keyboard

**Statement:** Every function can be used with a touchscreen, and with a keyboard and pointing device.

**Reason:** The earlier SRS says touchscreen operation should be supported; keyboard use is also needed for accessibility.

**Acceptance criteria:**

1. Every page can be used at a width of 360 pixels without scrolling sideways.
2. Every control can be reached and operated by touch and by keyboard alone.

**Source:** SRS Fall 2026, sections 3.1 and 4.

**Issues:** Card #142. Built by: #86 (D-7.4).

**Tests:** `Tests/NonFunctional/test_req_031_usable_by_touch.py`; manual check M-031-2 in `Tests/manual-checks.md`; browser tests in `Tests/Browser/test_browser_index.py`, `Tests/Browser/test_browser_layout.py`.

## 6. External Interfaces

| System | What the software sends | What it receives |
|---|---|---|
| The spectrometer's export files | Nothing | A .csv file for each run: header values, the data points and any extended data (REQ-012) |
| An email service | Account confirmation and password reset messages (REQ-003, REQ-006) | Nothing |
| Google sign-in | A request to identify the user | The user's name and email address (REQ-005) |
| The user's browser | Pages, graphs and downloaded files | Form entries and uploaded files |

## 7. Withdrawn Requirements

Requirements the client no longer wants stay in the document, moved here with the reason, so that their identifiers are never reused and anyone reading old issues or commits can still find them.

None yet.

## 8. Concordance

### 8.1 From the earlier SRS documents

The Spring 2021, Fall 2022 and Spring 2023 documents share one numbering. An item marked "Not present" was added in a later version. Where two old items say the same thing, they share a row's requirement.

| Fall 2026 SRS | Spring 2021 to Spring 2023 SRS | Fall 2020 SRS | What it said (Fall 2026 wording, shortened) | Now |
|---|---|---|---|---|
| 2.1.1 | 2.1, 2.1.1 | 2.1, 2.1.1 | There shall be a login page | REQ-001 |
| 2.1.1.1 | Not present | Not present | The application shall be account creation for the users | REQ-003 |
| 2.1.1.2 | 2.1.1.2 | 2.1.1.2 | The application shall have areas for the user to be able to enter the login page. | REQ-001 |
| 2.1.1.3 | 2.1.1.3 | 2.1.1.3 | The application shall allow the user to reattempt login. | REQ-002 |
| 2.1.1.4 | 2.1.1.4 | 2.1.1.4 | The application shall have a button for forgot password | REQ-006 |
| 2.1.1.5 | 2.1.1.5 | 2.1.1.5 | The application shall have a “help” option on login screen for sign in help | REQ-007 |
| 2.2.1 | 2.2 | 2.2 | There shall be an user creation page | REQ-003 |
| 2.2.2 | 2.2.1 | 2.2.1 | The application shall have a user interface for login credentials | REQ-003 |
| 2.2.3 | 2.2.2 | 2.2.2 | The application shall give a user a key for student or admin creation. | REQ-004 |
| 2.2.4 | 2.2.3 | 2.2.3 | The application shall have password confirmation | REQ-003 |
| 2.3.1 | 2.3 | 2.3 | There shall be a Forgot Password page | REQ-006 |
| 2.3.2 | 2.3.1 | 2.3.1 | the screen shall have an email account submission block | REQ-006 |
| 2.3.3 | 2.3.2 | 2.3.2 | the screen shall show that a forgot password email was sent below the block for UI | REQ-006 |
| 2.4.1 | 2.4 | 2.4 | There shall be a designated Help page | REQ-026 |
| 2.4.2 | 2.4.1 | 2.4.1 | The help page shall display information about how to use the CD Spec database. | REQ-026 |
| 2.5.1 | 2.5 | 2.5 | There shall be a index page that shows the user a screen where they can access and compare data | REQ-010 |
| 2.5.2 | 2.5.1 | 2.5.1 | The application shall have a back end that will have specific data unlocks based on the user access level | REQ-008, REQ-009 |
| 2.5.3 | 2.5.2 | 2.5.2 | The application shall have a search bar for finding data from the database | REQ-011 |
| 2.6.1 | 2.5.5 | 2.5.5 | The application shall have a separate upload page (admin only): the upload will consist of a way to take 2... | REQ-012 |
| 2.6.2 | 2.5.5.1 | Not present | The application shall have an edit / create data button (admin only): allows the admin to insert new data... | REQ-014 |
| 2.6.3 | 2.5.5.2 | Not present | The application shall have a description box with a 2000 character limit | REQ-013 |
| 2.7.1 | 2.5.3 | 2.5.3 | The application shall have an About page that gives the user a tour of the whole system and how it functions. | REQ-027 |
| 2.8.1 | 2.5.6 | Not present | The application shall have three possible account types with varying permissions. | REQ-008 |
| 2.8.1.1 | 2.5.6.1 | Not present | The application shall have an Administrator account which has full permissions. | REQ-008 |
| 2.8.1.2 | 2.5.6.2 | Not present | The application shall have a Student account with data searching, viewing, upload, edit, and download... | REQ-008 |
| 2.8.1.3 | 2.5.6.3 | Not present | The application shall have a Public account with only data viewing/searching permissions. | REQ-008 |
| 2.9.1 | 2.6, 2.6.1 | 2.5.5.2 | The application shall allow data (CSV or Text File) to be uploaded to a database. | REQ-012 |
| 2.9.2 | 2.6.2 | Not present | The application shall allow data to be downloaded from a database (CSV or Text File) | REQ-016 |
| 2.10.1 | 2.5.4 | 2.5.4 | The application shall have a compare contrast button: a button that grants the user the ability to compare... | REQ-021 |
| 2.10.1.1 | 2.5.4.1 | 2.5.4.1 | The application shall have a way to choose the parameters for comparison on a graphical representation | REQ-022 |
| 2.10.1.2 | 2.5.4.2 | 2.5.4.2 | The application shall create a proper graphical representation using practical numbers for the X & Y axis | REQ-017 |
| 2.10.1.3 | 2.5.4.3 | Not present | The application shall create a graphical representation of a third Z-axis, displaying temperature information. | REQ-020 |
| 2.10.2 | 2.7 | Not present | The application shall provide a graphical representation of each molecule data, each a separate instance... | REQ-017 |
| 2.10.2.1 | 2.7.1 | Not present | The application shall take into account a voltage parameter when generating graphs. | REQ-018 |
| 2.10.2.2 | 2.7.2 | Not present | The application shall take into account a timeframe parameter (temporal scale) when generating graphs. | REQ-019 |
| 2.10.2.3 | 2.7.3 | Not present | The application shall have a multi-graph function that will graph and display multiple graphs simultaneously. | REQ-021 |
| 1.5 System Overview | Same section | Same section | Who may view, upload, edit, delete and download | REQ-008, REQ-015; section 2.2 |
| 3.1 Hardware Requirements | Same section | Same section | Memory, processor, storage, display, pointing device and keyboard for the user's computer | Section 2.3 (not kept as requirements: they describe any computer that runs a browser); REQ-031 |
| 3.2 Software Requirements: Platform | Same section | Same section | "The system shall run on Windows 11, Version 22H2" | Section 2.3, with a question: the server runs Linux, and users need only a browser |
| 3.2 Software Requirements: APIs and Drivers | Same section | Same section | No additional APIs or drivers to install | REQ-028 |
| 3.2 Software Requirements: Web Browser | Same section | Same section | Runs in a web browser (Chrome, Edge, Firefox, Safari) | REQ-028 |
| 4 Interfaces and 4.1 Standalone Program | Same section | Same section | Needs an internet connection, the database, a keyboard and mouse; touchscreen should be supported | Section 6; REQ-031 |
| 5 Performance | Same section | Same section | The path from the address to signing in and the index; a refresh "in just a few seconds" | REQ-001, REQ-003, REQ-006, REQ-007; REQ-029 |
| 6 Delivery | Same section | Same section | A web application reached by its address in Chrome, Firefox or Edge; no training needed | REQ-028; section 2.3 |
| 7 Schedule | Same section | Same section | Dates of document drafts | Not a requirement; the schedule is kept in the iteration plan |
| 8 Miscellaneous | Same section | Same section | "None." | Nothing to carry over |

### 8.2 From other documents

| Source | Requirements that draw on it |
|---|---|
| FAQ, March 22, 2021 (`Documentation/Meetings with Client/2021.3.22 FAQ.md`) | REQ-003, REQ-004, REQ-005, REQ-008, REQ-009, REQ-012, REQ-014, REQ-016, REQ-021, REQ-022, REQ-023, REQ-032 |
| Client user-story notes, undated (`Documentation/Meetings with Client/UserStory_Questions.md`) | REQ-011, REQ-012, REQ-016, REQ-017, REQ-018, REQ-019, REQ-020, REQ-021, REQ-022, REQ-023, REQ-024, REQ-025, REQ-029, REQ-030 |
| The site's About page (`cd_spec_viewer_web/templates/pages/about.html`) | REQ-005, REQ-015 |
| Meeting with the Office of Information Technology, Sept. 22, 2022 (`2022.9.22 OIT web app Meeting.md`) | None; section 2.3 (servers) |
| Meeting notes, Oct. 17, 2024 (`2024.10.17 Leon Meeting`) | None; sections 2.3 and 2.5 (hosting, email, certificate) |

### 8.3 What the old documents disagree about

These are recorded as open questions in the requirements named.

- Whether Students may edit runs, and whether upload is for administrators only (REQ-008, REQ-012, REQ-014).
- Whether accounts are raised to Student or Administrator by a key or by an administrator (REQ-004).
- Which file types can be uploaded: "CSV or Text File" in every SRS, .csv only in the FAQ and the site (REQ-012).
- Whether there is a limit on failed sign-ins (REQ-002).
- Which browsers are supported: Safari appears in one list and not the other (REQ-028).

### 8.4 Requirements added from testing

These come from no earlier document. They record what running and reading the site showed it must do, so that each fault has an acceptance criterion and a test. REQ-033 and REQ-034 are new. Criteria were added at the end of REQ-008, REQ-010, REQ-012, REQ-015 and REQ-028.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
