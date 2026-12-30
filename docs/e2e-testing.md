# End-to-end testing with Playwright

[Project README](../README.md) · [Configuration](../playwright.config.js) · [Calculator test](../tests/e2e/calculator.spec.js)

Run commands from the **TestJS repository root** in Bash or WSL. The examples use Yarn 4 and Playwright 1.66.1. The script `yarn test:e2e` runs `playwright test` and forwards the options you add.

[Setup](#setup) · [Run tests](#run-tests) · [Debug](#debug) · [Reports and traces](#reports-and-traces) · [Browsers](#browsers) · [CI](#ci) · [Add a test](#add-a-test) · [Troubleshooting](#troubleshooting)

## Setup

On a fresh checkout, install the dependencies and the Chromium headless shell.

```bash
yarn install --immutable
yarn playwright install --only-shell chromium
yarn test:e2e
```

On a fresh Linux machine that also needs system libraries, use `yarn playwright install --with-deps --only-shell chromium` for the install step. It may request administrator rights. Repeat browser installation after upgrading Playwright.

Playwright starts Vite at `http://127.0.0.1:4173`, waits for it to respond and stops it after the run. Leave port 4173 free. A development server on port 5173 can stay open.

The calculator test opens the page, fills the fields with 2 and 3, clicks **Calculate** and checks that the visible output reads `Result: 5`.

## Run tests

| Goal | Command |
|---|---|
| Run the full suite in headless Chromium | `yarn test:e2e` |
| List discovered tests without running them | `yarn test:e2e --list` |
| Run one file | `yarn test:e2e tests/e2e/calculator.spec.js` |
| Run the test declared on line 3 | `yarn test:e2e tests/e2e/calculator.spec.js:3` |
| Match part of a title | `yarn test:e2e -g "adds two numbers"` |
| Exclude matching titles | `yarn test:e2e --grep-invert "slow"` |
| Run changed tests relative to a Git ref | `yarn test:e2e --only-changed=main` |
| Stop on the first failure | `yarn test:e2e -x` |
| Rerun failures from the previous run | `yarn test:e2e --last-failed` |
| Repeat each case five times in one worker | `yarn test:e2e --repeat-each=5 --workers=1` |
| Allow one retry and flag flaky tests as failures | `yarn test:e2e --retries=1 --fail-on-flaky-tests` |
| Set a 60-second timeout per case | `yarn test:e2e --timeout=60000` |
| Reproduce a shuffled run with a fixed seed | `yarn test:e2e --shuffle=42` |

File filters and title filters accept regular expressions. Use `--list` to check a filter before running it. Line numbers can change as a file grows.

## Debug

For visible windows, install full Chromium with `yarn playwright install chromium`. WSL needs graphical support such as WSLg.

| Goal | Command |
|---|---|
| Watch the browser run the test automatically | `yarn test:e2e --headed` |
| Explore actions and DOM snapshots interactively | `yarn test:e2e --ui` |
| Serve the UI on a local port for a Windows browser | `yarn test:e2e --ui-host=127.0.0.1 --ui-port=8080` |
| Step through one case in Inspector | `yarn test:e2e --debug -g "adds two numbers"` |
| Print Playwright API calls in Bash | `DEBUG=pw:api yarn test:e2e` |

Headed and headless runs close the browser automatically. Use `yarn test:e2e --debug`
to step through the test in Playwright Inspector.

For the local UI, open [127.0.0.1:8080](http://127.0.0.1:8080). Press Ctrl+C in the terminal to stop it.

### Record a new interaction

Codegen runs independently of the test runner. Start `yarn start` in one terminal. In another, use the URL Vite printed, typically as follows.

```bash
yarn playwright codegen http://127.0.0.1:5173
```

Review the generated locators and add assertions for the outcome before saving a test.

## Reports and traces

Generate a report with a trace even for a passing test. This is useful for learning the sequence of events.

```bash
PLAYWRIGHT_HTML_OPEN=never yarn test:e2e --reporter=list,html --trace=on
yarn playwright show-report
```

Open the case in the report and select its trace. Inspect the DOM before and after the click. Stop the report server with Ctrl+C.

| Goal | Command |
|---|---|
| Keep traces only for failures | `yarn test:e2e --trace=retain-on-failure` |
| Trace the first retry | `yarn test:e2e --retries=1 --trace=on-first-retry` |
| Find saved traces in Bash | `find test-results -name trace.zip` |
| Open a trace using the path returned above | `yarn playwright show-trace "path/to/trace.zip"` |
| Compact terminal output | `yarn test:e2e --reporter=dot` |
| JSON on standard output | `yarn test:e2e --reporter=json` |
| Write a JUnit file | `PLAYWRIGHT_JUNIT_OUTPUT_FILE=test-results/junit.xml yarn test:e2e --reporter=junit` |
| Use a separate artifact directory | `yarn test:e2e --output=test-results/investigation` |

The default directories are `test-results/` for run artifacts and `playwright-report/` for HTML. Git ignores both. Save evidence you need before rerunning because Playwright cleans its output directory.

## Browsers

The configuration uses Chromium by default. It has no named projects. Use the browser flag to switch engines.

```bash
yarn playwright install chromium firefox webkit
yarn test:e2e --browser=chromium
yarn test:e2e --browser=firefox
yarn test:e2e --browser=webkit
yarn test:e2e --browser=all
```

Use `yarn playwright install --list` to inspect installed browsers and `yarn playwright install --dry-run` to preview a download. Linux may also require `yarn playwright install-deps firefox webkit`.

## CI

Example for a Linux runner with Node and Yarn available. This is a suggested job, not an installed pipeline.

```bash
yarn install --immutable
yarn playwright install --with-deps --only-shell chromium
CI=1 PLAYWRIGHT_HTML_OPEN=never yarn test:e2e --workers=1 --forbid-only --retries=1 --fail-on-flaky-tests --trace=retain-on-failure --reporter=list,html
```

Upload both report directories even on failure. The command rejects accidental `test.only` calls and fails if a retry hides an intermittent failure.

For larger suites, run `yarn test:e2e --shard=1/2 --reporter=blob` and `yarn test:e2e --shard=2/2 --reporter=blob` in separate jobs. Collect their blob ZIP files in one directory and run `yarn playwright merge-reports --reporter=html all-blob-reports`. A single calculator case gains nothing from splitting the run.

## Add a test

1. Add a `*.spec.js` file under `tests/e2e/`. Keep unit tests in `tests/unit/` and DOM integration tests in `tests/integration/`.
2. Import `test` and `expect` from `@playwright/test`. Start each journey with `await page.goto('/')` so it uses the configured base URL.
3. Use labels for fields and roles with accessible names for buttons. Assert visible results with awaited Playwright assertions. Avoid fixed sleeps.
4. Run the new file, then the full suite. Run `yarn test:vitest` separately to check the application helpers.

For example, this additional scenario checks whether correcting the first field clears an error while preserving the second field.

```js
import { test, expect } from '@playwright/test';

test('replaces an error after correcting the first number', async ({ page }) => {
  await page.goto('/');
  const first = page.getByLabel('First Number');
  const calculate = page.getByRole('button', { name: 'Calculate' });
  const result = page.locator('#result');

  await first.fill('abc');
  await page.getByLabel('Second Number').fill('2');
  await calculate.click();
  await expect(result).toHaveText('Result: Invalid number input.');

  await first.fill('3');
  await calculate.click();
  await expect(result).toHaveText('Result: 5');
});
```

The current suite uses text assertions. If you add screenshot assertions later, create missing baselines with `yarn test:e2e --update-snapshots=missing`. Review visual differences before using `yarn test:e2e --update-snapshots=changed` to accept intentional changes.

## Troubleshooting

| Symptom | First check |
|---|---|
| No tests found | Run `yarn test:e2e --list` without filters. Check the directory and suffix. |
| Browser executable missing | Run `yarn playwright install chromium` in the same environment as Yarn. |
| Missing Linux libraries such as libnspr4.so | Run `yarn playwright install-deps chromium` inside WSL. |
| Port 4173 already in use | Run `ss -ltnp 'sport = :4173'` in Linux. Stop the conflicting process if it belongs to you. |
| Cannot open a display | Use headless mode or the local UI server above. |
| Timeout waiting for a locator | Open a trace and check the page URL, labels and output before changing timeouts. |

## Complete CLI reference

These commands print every command and flag supported by the installed version. Check them after upgrading Playwright.

```bash
yarn playwright --version
yarn playwright --help
yarn playwright install --help
yarn playwright test --help
yarn playwright codegen --help
yarn playwright show-report --help
yarn playwright show-trace --help
yarn playwright merge-reports --help
```
