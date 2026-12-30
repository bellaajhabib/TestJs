# TestJS testing handbook

Developer guide · Edition 1.0 · TestJS 251faee · Yarn 4 / Vitest 5.1.2 / Playwright 1.66.1

[Download the PDF](testing-handbook.pdf) · [Playwright reference](e2e-testing.md)

1. [Run tests independently](#1-run-tests-independently)
2. [Run individual unit test files](#2-run-individual-unit-test-files)
3. [Run an individual test function](#3-run-an-individual-test-function)
4. [Run integration tests independently](#4-run-integration-tests-independently)
5. [Run E2E tests independently](#5-run-e2e-tests-independently)
6. [Run coverage independently](#6-run-coverage-independently)
7. [Watch mode](#7-watch-mode)
8. [Generate HTML reports](#8-generate-html-reports)
9. [Recommended daily workflow](#9-recommended-daily-workflow)

## 1. Run tests independently

Choose the smallest suite that exercises the change. Run the commands from the TestJS root in Bash or WSL.

### Install dependencies once

```bash
yarn install --immutable
yarn playwright install --only-shell chromium
```

Use the repository’s Yarn lockfile. The second command downloads the headless Chromium shell for browser tests. Repeat it after upgrading Playwright.

### Select a test level

```bash
yarn test:unit
yarn test:integration
yarn test:e2e
```

The unit suite checks individual functions. Integration tests connect the form to validation and calculation in jsdom. Playwright opens the running calculator in Chromium.

### Run a broader check

```bash
yarn test
yarn test:vitest
yarn test:all
```

The first two commands are equivalent. Each runs both Vitest suites once. The last runs Vitest first and starts Playwright only if Vitest passes.

> At revision 251faee, the suite contained 26 unit cases, 11 integration cases and one browser case. Counts will change as tests evolve.

## 2. Run individual unit test files

Use the general Vitest script with one file path. Each command below runs independently.

### Arithmetic

```bash
yarn test:vitest tests/unit/math.test.js
```

Use this when changing add(). The cases cover conversion, floating-point precision, empty arrays and invalid arguments.

### Form data extraction

```bash
yarn test:vitest tests/unit/parser.test.js
```

Checks that fields return in calculator order and preserve spaces, leading zeros and missing values.

### Numeric conversion

```bash
yarn test:vitest tests/unit/numbers.test.js
```

Checks that a signed decimal converts correctly and that a partially numeric string such as 12px yields NaN.

### Input validation

```bash
yarn test:vitest tests/unit/validation.test.js
```

Checks that blank text and NaN fail while zero remains valid.

> The test:unit script already adds tests/unit as a filter. Adding another path can still select the whole directory. Use test:vitest for exactly one file.

## 3. Run an individual test function

Vitest matches the test title with -t. A short phrase can match several cases, especially when it.each expands a table.

### Find the test title

```bash
yarn vitest list
yarn vitest list tests/unit/math.test.js
```

Use the first command to browse all Vitest files. The second limits the listing to math. Parameterized titles can appear as templates with %s placeholders.

### Combine a file and a title

```bash
yarn test:vitest tests/unit/math.test.js -t "floating-point"
```

This selects the precision test. The verified run reported one pass and 21 skipped cases in that file. Skipped cases were outside the filter.

### Search by behavior

```bash
yarn test:vitest -t "floating-point precision"
yarn test:vitest -t "negative numbers"
yarn test:vitest -t "empty array"
yarn test:vitest -t "convert numeric strings"
yarn test:vitest -t "invalid number"
```

Quotes keep spaces together in Bash. The pattern is a regular expression. Add anchors to match an entire title when several names share a phrase.

> If the report lists more matches than expected, add the file path first. A filter selects tests by title, even when the implementation function has a different name.

## 4. Run integration tests independently

Choose these tests when a problem involves multiple modules, such as a validation error that stays visible after the user corrects a field.

### Run the suite or the calculator file

```bash
yarn test:integration
yarn test:vitest tests/integration/calculator.test.js
```

Both select the same file today. The first will include future integration files. Each test starts with fresh HTML and a newly initialized submit listener.

### Check submissions and correction

```bash
yarn test:integration -t "submits"
yarn test:integration -t "replaces an error"
yarn test:integration -t "replaces a previous sum"
```

The first command ran seven input combinations. The second checks correction after an error. The third clicks Calculate twice and verifies that clearing an input replaces the old sum with a validation message.

### Investigate legacy output states

```bash
yarn test:integration -t "legacy"
```

These two cases use a spy to simulate the invalid and no-calc statuses. They check formatting and clearing a previous result. The ordinary validators do not emit these status strings.

> If direct submission passes but clicking fails, inspect the button and form wiring. Confirm the same interaction in Chromium with the next section.

## 5. Run E2E tests independently

Playwright starts Vite on 127.0.0.1:4173 and stops it after the run. Keep that port free. Your usual development server can stay on port 5173.

### Collect, select and rerun

```bash
yarn test:e2e --list
yarn test:e2e
yarn test:e2e tests/e2e/calculator.spec.js
yarn test:e2e -g "adds two numbers"
yarn test:e2e --last-failed
```

Use --list to check discovery. The -g pattern filters titles. Use --last-failed immediately after a failure while the previous run record is available.

### Observe the browser

```bash
yarn playwright install chromium
yarn test:e2e --headed
yarn test:e2e --ui
yarn test:e2e --debug
```

Install full Chromium once for visible windows. Headed mode shows the browser, UI mode lets you explore actions and snapshots, and debug mode opens Inspector. Pick one mode per session.

### Use WSL without a desktop window

```bash
yarn test:e2e --ui-host=127.0.0.1 --ui-port=8080
```

Open http://127.0.0.1:8080 from Windows. Stop the local UI with Ctrl+C. For a missing Linux library, run yarn playwright install-deps chromium with administrator access.

> The browser test fills 2 and 3, clicks Calculate and expects a visible Result: 5. See docs/e2e-testing.md for browser selection, CI and troubleshooting.

## 6. Run coverage independently

Test filters select which tests execute. Coverage filters select which source files contribute to the percentages. Treat these as separate choices.

### Measure a suite

```bash
yarn test:coverage
yarn test:unit --coverage
yarn test:integration --coverage
```

The project includes app.js and JavaScript under src/. A unit-only run can show uncovered UI code because that code stays in the denominator.

### Measure one source file at a time

```bash
yarn test:vitest tests/unit/math.test.js --coverage \
  --coverage.include=src/math.js
yarn test:vitest tests/unit/parser.test.js --coverage \
  --coverage.include=src/parser.js
yarn test:vitest tests/unit/validation.test.js --coverage \
  --coverage.include=src/util/validation.js
yarn test:vitest tests/unit/numbers.test.js --coverage \
  --coverage.include=src/util/numbers.js
```

Each pair of lines is one Bash command. The backslash continues the command on the next line. For validation, the report should list validation.js as the only source file.

### Inspect branch coverage

```bash
yarn test:coverage --coverage.reporter=text
```

Statements and lines show what ran. Functions count invoked functions. Branches measure recognized decision outcomes. Review uncovered paths alongside assertion quality.

> A 100% score can include simulated error paths. A math-only run also cannot establish that the calculator button works.

## 7. Watch mode

Watch mode keeps Vitest running during development. Save a source or test file to rerun related tests automatically.

### Watch all Vitest tests

```bash
yarn test:watch
```

Start here when editing shared helpers. The process stays open in an interactive terminal. A normal one-shot test command exits after printing its result.

### Focus on one layer

```bash
yarn test:watch tests/unit
yarn test:watch tests/integration
```

Choose the unit directory for arithmetic and validation. Choose integration while editing the HTML, event handler or output formatting.

### Focus on one file or case

```bash
yarn test:watch tests/unit/math.test.js
yarn test:watch tests/unit/math.test.js -t "floating-point"
```

Use the second command while investigating decimal behavior. Save a change, inspect the result and restore the intended behavior before broadening the run.

### Leave watch mode

```bash
yarn test:all
```

Press q to quit the watcher before running this command. Ctrl+C also stops the process. The full command runs both Vitest suites and the browser test.

> Watch mode is for interactive work. Use a one-shot command in CI so the job can finish.

## 8. Generate HTML reports

Choose the report that answers your question. Vitest identifies unexecuted source lines. Playwright records what happened during browser interactions.

### Generate the Vitest coverage report

```bash
yarn test:coverage --coverage.reporter=html
```

Open coverage/index.html. Select a file to inspect missed lines and branch markers. From WSL, run explorer.exe coverage to open the report folder in Windows.

### Generate and reopen a Playwright report

```bash
yarn test:e2e --reporter=html
yarn playwright show-report
```

The first command writes playwright-report/index.html. A failed run may open the report automatically. The second command serves an existing report. Use Ctrl+C to stop the server.

### Record a trace for a passing or failing journey

```bash
PLAYWRIGHT_HTML_OPEN=never yarn test:e2e --reporter=list,html --trace=on
yarn playwright show-report
```

Choose the test and open its trace. Inspect the inputs before the click and the result afterward. Trace files live under test-results/. For routine runs, use --trace=retain-on-failure.

> Save reports you need to compare before rerunning. The next run can replace files in the same output directory.

## 9. Recommended daily workflow

Start with the behavior you are changing. Broaden the scope before committing so that a focused passing result does not hide a regression elsewhere.

### 1   Develop a function

```bash
yarn test:watch tests/unit/math.test.js
```

For an arithmetic change, save frequently and inspect failing examples. Exit with q when the focused cases pass.

### 2   Check adjacent modules

```bash
yarn test:unit
yarn test:integration
```

Check that conversion and validation still agree with the function. Verify both a successful calculation and a corrected input in the form.

### 3   Inspect the interface and coverage

```bash
yarn test:e2e --ui
yarn test:coverage
```

Use the UI for form changes. Close the UI before the next run. Inspect any missed conditions and ask which realistic defect a new case would catch.

### 4   Verify before committing

```bash
yarn test:all
git status --short
```

Confirm both runner summaries and inspect the changed files. If Vitest fails, fix the failure and rerun the full command so Playwright also executes.

> For more flags, run yarn vitest --help or yarn playwright test --help. The project scripts live in package.json, vitest.config.js and playwright.config.js.
