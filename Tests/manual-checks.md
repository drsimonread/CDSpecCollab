# Manual Checks

Some acceptance criteria describe what a person sees or does in a browser: the labels on a graph, a line's colour, what happens at Google's sign-in page. A test program cannot judge those, so a person checks them by hand, following the steps here.

Each check has a number such as M-017-2: "M" for manual, then the requirement's number, then the number of the check. A test that needs a manual check is reported as "skipped", with that number, when you run the tests.

Notice that some things a person could check are not in this list, because a program checks them by driving a real browser: whether a page fits a phone, whether a graph or a folded answer responds to a click. Those are the tests in `Tests/Browser`; `readme.md` says how to run them.

## How to do a check

1. Start the site (run `bash start.sh` in the repository's top directory).
2. Find the check below by its number.
3. Follow its steps, in order.
4. Compare what you see with the line beginning "Expect".
5. Write the result (the check's number, the date in the form 2027-02-10, your username, and "pass" or "fail" with a sentence saying what you saw) in a comment on the requirement's issue.

A check that fails is a fault, like a test that fails: raise an issue for it.

Several checks need runs to look at. Before you start, sign in as an Administrator and upload three of the instrument files in `dev_docs/cdspecruns/csv`, each visible to students and to the public.

## Accounts and signing in

### M-005-2: A first sign-in with Google makes a Public account (REQ-005)

1. Sign out.
2. Open the sign-in page.
3. Choose the Google button.
4. At Google, choose an account that has never signed in to this site.
5. Open "My Profile".
6. Open the index.

Expect: you are signed in without being asked for a password for this site, and the index has no Upload button (the account is Public).

### M-005-3: Cancelling at Google returns signed out (REQ-005)

1. Sign out.
2. Open the sign-in page.
3. Choose the Google button.
4. At Google, cancel (or close Google's page and go back).

Expect: you are on the sign-in page, signed out.

### M-006-2: The reset message appears below the field (REQ-006)

1. Open the sign-in page.
2. Choose "Forgot password".
3. Type an email address.
4. Submit the form.

Expect: the message saying an email has been sent appears below the field for the email address.

### M-009-2: A hidden run's file is downloaded only by Administrators (REQ-009)

This check needs the site running behind a real web server (nginx), as it will be when it is released, because the development server does not serve files the same way. Until then it cannot be done.

1. As an Administrator, upload a run with neither visibility box ticked.
2. Open the run's page.
3. Copy the address of the link beside "File:".
4. Sign out.
5. Paste the address into the browser's address bar.

Expect: the file is not downloaded.

## Runs

### M-016-2: A downloaded file matches the upload (REQ-016)

1. As an Administrator, upload one of the instrument files.
2. Open the new run's page.
3. Download its file from the link beside "File:".
4. Compare the downloaded file with the one you uploaded (in a terminal: `cmp original.csv downloaded.csv`).

Expect: `cmp` prints nothing, which means the two files are the same, byte for byte.

## Graphs

### M-023-2: Changing a colour changes the line (REQ-023)

1. Open a comparison of two runs.
2. Under "Choose the run to recolor", choose the second run.
3. Choose a new colour.

Expect: the second run's line, and its entry in the legend, take the new colour.

### M-024-3: A chosen point stays marked (REQ-024)

1. Open a run's page.
2. Choose a point on the line.
3. Move the pointer away.

Expect: the point is still marked.

## Non-functional requirements

### M-028-1: Every page works in Chrome, Firefox and Edge (REQ-028)

1. In the current version of Google Chrome, open the home page, the About page, the index, a run's page, a comparison of two runs, the upload page and the sign-in page.
2. Do the same in Mozilla Firefox.
3. Do the same in Microsoft Edge.

Expect: every page is drawn correctly and every control works. Record each browser's version number with the result.

### M-028-2: Nothing has to be installed (REQ-028)

1. Open the site in a browser with no extensions (a private window will do).
2. Open a run's page and a comparison.

Expect: the graphs are drawn, and the browser never asks to install anything.

### M-031-2: Every control works by touch and by keyboard (REQ-031)

1. On a phone or tablet, sign in, search the index, open a run and open a comparison, using touch alone.
2. On a computer, do the same using the keyboard alone (Tab, Shift+Tab, Enter, Space and the arrow keys).

Expect: every step can be completed both ways, and with the keyboard you can always see which control has the focus.

## Acknowledgement

Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.
