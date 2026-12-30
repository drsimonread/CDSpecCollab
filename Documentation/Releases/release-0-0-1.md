# CDSpecCollab Release 0.0.1

**Released:** Dec. 30, 2026
**Tag:** `v0.0.1`
**Released by:** the instructor. (From here on, the team's project lead makes the releases.)

## What is new

This is the first numbered release. It brings `main` level with `development`, so that the released code, its documentation and its tests agree with one another. No requirement has yet been through the requirements board to Verified and Accepted, so there is no table of accepted requirements; the next release will have one.

Since `main` last changed:

- The project is set up with `bash setup.sh` and started with `bash start.sh`, the same two scripts as the course's other project.
- It runs on Python 3.15 and Django 6.1.4, with MariaDB as its database in development as on the finished site.
- Signing in uses the `users.User` model, with django-allauth and django-axes, by username or email address.
- Every secret is read from `.env`; none is in the files of this release.
- The specification (`Documentation/Requirements/srs.md`), a test for each requirement (`Tests`), the test plans (`Documentation/Testing`) and the onboarding guides (`Documentation/Onboarding`) are part of the release.

## What is fixed

Nothing is claimed as fixed in this release: it sets a starting point to measure later releases from.

## Known problems

- **Security (#105):** in debug mode the site serves its own `.env` file and source code under `/media/`. Do not run this release where anyone else can reach it until #105 is fixed.
- The leftover unit tests in `users/tests` do not load (#62).
- 17 acceptance tests are for requirements that nobody has built yet.
- PostgreSQL is no longer used. Data held in a PostgreSQL database is not carried across by itself (#102, #103).
- This release has been set up and tested in a test workspace only, not on a team member's VM.

## To update a running copy

1. Type `git checkout main`.
2. Type `git pull`.
3. In the top folder of the repository, type `bash setup.sh`.
4. Type `bash start.sh`.
5. Make your accounts again: the database starts empty.

## The numbers

- **Acceptance tests:** 146 run: 91 passed, none failed, 17 for requirements not yet built, 38 checked by hand or in a browser (`bash Tests/run-and-summarise.sh`).
- **Unit tests:** the four test files in `users/tests` do not load (#62), so no unit test runs yet.
- **Requirements:** none accepted yet, of 34 in the specification.

## Acknowledgement

This release and these notes were prepared with the assistance of Claude Fable 5.2, an AI model made by Anthropic.
