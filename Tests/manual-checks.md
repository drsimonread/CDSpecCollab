# Manual Checks

Some acceptance criteria describe what a person sees or does in a browser: the labels on a graph, a line's colour, what happens at Google's sign-in page. A test program cannot judge those, so a person checks them by hand, following the steps here.

Each check has a number such as M-017-2: "M" for manual, then the requirement's number, then the number of the check. A test that needs a manual check is reported as "skipped", with that number, when you run the tests.

## How to do a check

1. Start the site (run `bash start.sh` in the repository's top directory), or open the live site.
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

Do this on the live site, because the development server does not serve files the same way.

1. As an Administrator, upload a run with neither visibility box ticked.
2. Open the run's page.
3. Copy the address of the link beside "File:".
4. Sign out.
5. Paste the address into the browser's address bar.

Expect: the file is not downloaded.

## Runs

### M-010-4: Several rows can be selected (REQ-010)

1. Open the index.
2. Tick the boxes of two rows.
3. Type a word in the search box, then clear it.

Expect: both boxes are still ticked.

### M-015-2: Cancelling the confirmation deletes nothing (REQ-015)

1. As an Administrator, open a run's page.
2. Choose "Delete".
3. Choose "Cancel" when asked.
4. Open the index.

Expect: the run is still listed.

### M-016-2: A downloaded file matches the upload (REQ-016)

1. As an Administrator, upload one of the instrument files.
2. Open the new run's page.
3. Download its file from the link beside "File:".
4. Compare the downloaded file with the one you uploaded (in a terminal: `cmp original.csv downloaded.csv`).

Expect: `cmp` prints nothing, which means the two files are the same, byte for byte.

## Graphs

### M-017-2: Both axes are labelled (REQ-017)

1. Open a run's page.
2. Read the label on each axis of the graph.

Expect: the horizontal axis is labelled with the wavelength and its units, and the vertical axis with the signal and its units, as the run's file gives them.

### M-017-3: The axis ranges have round numbers (REQ-017)

1. Open a run's page.
2. Read the numbers at the tick marks on each axis.

Expect: the ranges cover the data, and the tick marks are at round numbers (such as 200, 220, 240, not 198.7, 219.3).

### M-017-4: Each run is one line (REQ-017)

1. Open a run's page.

Expect: the graph has one line.

### M-022-2: Each line can be hidden and shown again (REQ-022)

1. In the index, tick two runs.
2. Choose "Multi-Graph".
3. Hide one run's line.
4. Show it again.

Expect: the line goes and comes back, and the page does not reload.

### M-023-1: Each run starts with a different colour (REQ-023)

1. Open a comparison of three runs.

Expect: three lines, in three colours.

### M-023-2: Changing a colour changes the line (REQ-023)

1. Open a comparison of two runs.
2. Under "Choose the run to recolor", choose the second run.
3. Choose a new colour.

Expect: the second run's line, and its entry in the legend, take the new colour.

### M-023-3: Lines differ by more than colour (REQ-023)

1. Open a comparison of three runs.
2. Print the page in black and white (or take a screenshot and remove its colour).

Expect: you can still tell which line belongs to which run, from the marker shapes, the line styles or the labels.

### M-024-1: Pointing at a line shows the values (REQ-024)

1. Open a run's page.
2. Move the pointer onto the line.

Expect: the wavelength and the signal at that point are shown.

### M-024-2: Zoom to a region and back (REQ-024)

1. Open a run's page.
2. Drag across part of the graph to zoom in.
3. Use the graph's control to return to the whole graph.

Expect: the graph shows the chosen region, then the whole run again.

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

### M-031-1: Every page fits a width of 360 pixels (REQ-031)

1. Open the site in Google Chrome.
2. Press F12 to open the developer tools.
3. Choose the "Toggle device toolbar" button (a phone and tablet icon).
4. Set the width to 360.
5. Open each page listed in M-028-1 in turn.

Expect: no page needs scrolling sideways, and no text or button is cut off.

### M-031-2: Every control works by touch and by keyboard (REQ-031)

1. On a phone or tablet, sign in, search the index, open a run and open a comparison, using touch alone.
2. On a computer, do the same using the keyboard alone (Tab, Shift+Tab, Enter, Space and the arrow keys).

Expect: every step can be completed both ways, and with the keyboard you can always see which control has the focus.

## Acknowledgement

Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.
