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
| `cd_spec_viewer_web/users/tests/test_forms.py` | 1 | `TestUserCreationForm` | [what they check] |
| `cd_spec_viewer_web/users/tests/test_models.py` | 1 |  | [what they check] |
| `cd_spec_viewer_web/users/tests/test_urls.py` | 3 |  | [what they check] |
| `cd_spec_viewer_web/users/tests/test_views.py` | 6 | `TestUserUpdateView`, `TestUserRedirectView`, `TestUserDetailView` | [what they check] |

## Coverage

[Paste the coverage table here once `coverage.py` is in place. Coverage is reported, not targeted: use it to find code nobody has tested, and never write a test only to raise the figure.]

## What is not covered, and why

- [Each part of the code with no unit tests, and the reason: it is only configuration, an acceptance test covers it, or nobody has got to it.]

## Rules we keep

1. New code comes with its unit tests, in the same branch.
2. A fault that is fixed gets a test that fails without the fix.
3. A test never depends on another test having run first.
4. No test uses a real account, a real key or the network.

## Last run

From `bash Tests/run-unit-tests.sh`:

Run on 2026-12-27, branch `development`, commit `255adec`.

| App | Tests | Passed | Failed | Error | Not yet built | Built early | Skipped |
|---|---|---|---|---|---|---|---|
| users | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| **All** | **4** | **0** | **0** | **4** | **0** | **0** | **0** |

Result: `NOT OK`.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
