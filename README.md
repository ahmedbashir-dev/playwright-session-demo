# Playwright Python Demo

This repository demonstrates browser testing with Playwright and pytest. It covers SauceDemo login and checkout, plus a standalone test that checks the title of the Playwright homepage. The branches build on one another as the suite adds parameterization, configuration, and CI.

## Branch guide

| Branch | What it demonstrates | Browser mode by default |
| --- | --- | --- |
| `main` | Basic locators and assertions, a successful login, and an end-to-end checkout using page objects. | Headless |
| `02-parameterization` | Reusable login fixtures, inline parameterization for invalid logins and missing checkout fields, and HTML reports with failure screenshots and traces. | Headed |
| `03-config-driven` | Environment settings for SauceDemo and JSON test cases with readable pytest IDs. | Headed |
| `04-workflow` | Pinned dependencies and a GitHub Actions workflow that runs Chromium tests on pull requests and uploads test artifacts. | Headless |

## Run locally

Check out the branch you want to explore, for example `git switch 03-config-driven`. Use a virtual environment for the selected branch. The workflow uses Python 3.12.

From the repository root, run the install command for that branch.

| Branch | Install command |
| --- | --- |
| `main` | `python -m pip install pytest-playwright` |
| `02-parameterization` | `python -m pip install pytest-playwright pytest-html` |
| `03-config-driven` | `python -m pip install pytest-playwright pytest-html python-dotenv` |
| `04-workflow` | `python -m pip install -r requirements.txt` |

Install Chromium and run the suite.

```sh
python -m playwright install chromium
python -m pytest -v
```

To run just the SauceDemo login and checkout tests, use the following command.

```sh
python -m pytest -v tests/test_login.py tests/test_saucedemo_checkout.py
```

The suite needs network access to SauceDemo, and the homepage example also needs access to `playwright.dev`. To open a browser window on a branch that runs headless by default, add `--headed`.

## Configuration and test data

On `03-config-driven` and `04-workflow`, set environment variables directly or copy `.env-example` to `.env` and replace the placeholders. The default settings target the public SauceDemo site and its standard demo account, so you can run locally without a `.env` file.

| Variable | Where it is used |
| --- | --- |
| `BASE_URL` | The SauceDemo URL opened by the login page object. Defaults to `https://www.saucedemo.com`. |
| `STANDARD_USER` | The username used by the authenticated fixture for checkout. |
| `STANDARD_PASSWORD` | The password used by the authenticated fixture for checkout. |

The standalone successful-login test uses the built-in SauceDemo demo account. Edit `data/login_data.json` for invalid-login cases and `data/checkout_data.json` for the successful checkout and missing-field cases. Parameterized cases use their JSON `id` in pytest output.

## Reports and CI

Starting with `02-parameterization`, pytest writes a self-contained HTML report to `reports/report.html` and stores failure screenshots and traces under `test-results/`. Open a retained trace with `python -m playwright show-trace <path-to-trace.zip>`.

On `04-workflow`, `.github/workflows/playwright.yml` runs on pull requests with Python 3.12 and headless Chromium on Ubuntu 24.04. Set the optional `BASE_URL` repository variable to override the default site, and configure the `STANDARD_USER` and `STANDARD_PASSWORD` repository secrets for the checkout fixture. The workflow attempts to upload `reports/` and `test-results/` even when tests fail. Download the `playwright-test-artifacts` artifact from the workflow run within its seven-day retention period.

## Playwright concepts in the examples

- **Page objects** in `pages/` group actions and locators for login, inventory, cart, and checkout. Tests and shared fixtures live in `tests/`.
- **Locators** such as `get_by_role()`, `get_by_placeholder()`, and `get_by_test_id()` describe elements. The suite configures `get_by_test_id()` to use SauceDemo's `data-test` attribute.
- **Auto-waiting and web-first assertions** let actions wait for actionable elements and let assertions retry until the expected state appears or the timeout expires.
- **Browser isolation** comes from Playwright's pytest fixtures. The browser process is shared across the test session, a browser context isolates each test's cookies and storage, and a page represents a tab inside that context.
