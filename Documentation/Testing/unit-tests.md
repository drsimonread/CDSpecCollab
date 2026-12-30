# Unit Tests: CDSpecCollab

This is a first draft, written for the team from the tests as they stand. The developers keep this document and the unit tests from here on: whoever changes a piece of code updates its tests, and its row here, in the same branch.

A "unit test" checks one small piece of the code on its own (a function, a model's method, a form), where an acceptance test checks that the whole site does what a requirement says. The acceptance tests belong to QA and are described in [the acceptance test plan](acceptance-test-plan.md); these belong to the developers.

## Running them

```
bash Tests/run-unit-tests.sh
```

It runs every unit test, prints one row for each app, and saves the same table in `Tests/Results/unit-summary.md`.

## What is covered

| Test file | Tests | Test classes | What its tests check |
|---|---|---|---|
| `cd_spec_viewer_web/users/tests/test_forms.py` | 2 | `UserCreationFormTests` | The form that makes a user accepts a new username and refuses one already taken |
| `cd_spec_viewer_web/users/tests/test_models.py` | 1 | `UserModelTests` | A user's own address is their detail page |
| `cd_spec_viewer_web/users/tests/test_urls.py` | 3 | `UserUrlTests` | Each of the three user addresses has its name, and leads to the view of that name |
| `cd_spec_viewer_web/users/tests/test_views.py` | 6 | `UserUpdateViewTests`, `UserRedirectViewTests`, `UserDetailViewTests` | A user edits only their own details; the redirect goes to their own page; a user's page needs a sign-in, and an unknown username is not found |

`cd_spec_viewer_web/users/tests/helpers.py` holds what these tests share: a made-up username and password, and `make_user`.

## Coverage

`bash Tests/run-unit-tests.sh` prints this table under its summary, from `coverage.py`: how much of each app's code the unit tests ran. "Statements" are the lines that do something; "branches" are the places where the code can go one way or another. Migrations and the tests themselves are left out. This is the table from the run that this first draft was written from; paste a new one in whenever you bring this document up to date.

| App | Statements | Run by the tests | Branches | Run by the tests |
|---|---|---|---|---|
| cd_spec_viewer_web | 90 | 93% | 4 | 50% |
| cdspec | 239 | 39% | 74 | 0% |
| users | 116 | 84% | 10 | 0% |
| **All** | **445** | **62%** | **88** | **2%** |

BEWARE: only the `users` app has unit tests. The statements counted as run in `cdspec` and the project folder are the ones Python runs merely by loading the code (each `import`, `class` and `def` line), which is why almost no branch is counted there.

Coverage is reported, not targeted: use it to find code nobody has tested, and never write a test only to raise the figure.

## What is not covered, and why

- `cdspec`, the app that holds the spectra and their data sets: it has no unit tests at all, because nobody has got to it. It is the largest untested part of the code.
- [Each other part of the code with no unit tests, and the reason: it is only configuration, an acceptance test covers it, or nobody has got to it.]

## Rules we keep

1. New code comes with its unit tests, in the same branch.
2. A fault that is fixed gets a test that fails without the fix.
3. A test never depends on another test having run first.
4. No test uses a real account, a real key or the network.
5. A test's name says what should happen: `test_second_renewal_is_refused`, not `test_renew_2`.
6. Before any branch is merged into `development`, every test is run, the acceptance tests as well as these (`bash Tests/run-and-summarise.sh`, then `bash Tests/run-unit-tests.sh`), and no test that passed before may fail.

## Last run

From `bash Tests/run-unit-tests.sh`:

| App | Tests | Passed | Failed | Error | Not yet built | Built early | Skipped |
|---|---|---|---|---|---|---|---|
| users | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| **All** | **12** | **12** | **0** | **0** | **0** | **0** | **0** |

Result: `OK`.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
