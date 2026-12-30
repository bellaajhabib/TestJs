# TestJs

A JavaScript calculator that validates form inputs and adds numbers. Vitest runs unit and integration tests. Playwright runs browser tests.

Run `yarn install` and `yarn start` to open the app at the local URL printed by Vite.

## Testing

Read the [Testing handbook](docs/testing-handbook.md) or [download the PDF](docs/testing-handbook.pdf)
for individual commands, coverage, debugging and the daily workflow.

| Command | Scope |
| --- | --- |
| `yarn test:unit` | Individual functions in `tests/unit/*.test.js` |
| `yarn test:integration` | Calculator form and helpers in `tests/integration/*.test.js` |
| `yarn test` or `yarn test:vitest` | Both Vitest suites |
| `yarn test:watch` | Vitest watch mode |
| `yarn test:coverage` | Vitest coverage of app.js and src/ |
| `yarn test:e2e` | Playwright in `tests/e2e/*.spec.js` |
| `yarn test:all` | Vitest followed by Playwright |


### Run a single file or case

Use the general Vitest command for a single file. The unit and integration
scripts already supply a directory filter, so adding a file can select extra tests.

```bash
yarn test:vitest tests/unit/math.test.js
yarn test:vitest tests/unit/parser.test.js
yarn test:vitest tests/unit/numbers.test.js
yarn test:vitest tests/unit/validation.test.js
yarn test:vitest tests/integration/calculator.test.js
yarn test:vitest tests/unit/math.test.js -t "floating-point"
yarn test:integration -t "replaces an error"
yarn test:e2e tests/e2e/calculator.spec.js -g "adds two numbers"
```

### Watch and measure coverage

```bash
yarn test:watch tests/unit/math.test.js
yarn test:watch tests/integration
yarn test:unit --coverage
yarn test:integration --coverage
yarn test:vitest tests/unit/math.test.js --coverage --coverage.include=src/math.js
yarn test:coverage --coverage.reporter=html
```

Press `q` to stop watch mode. Open `coverage/index.html` after generating the HTML report.

Run `yarn build` to create a production build in `dist/`.

## End-to-end tests

See the [Playwright developer guide](docs/e2e-testing.md) for all test commands,
interactive debugging, reports, CI examples and WSL troubleshooting.

After `yarn install`, install the Chromium headless shell once and run the test.

```bash
yarn playwright install --only-shell chromium
yarn test:e2e
```

Playwright starts Vite on port 4173 and stops it after the run. The browser test
in `tests/e2e/calculator.spec.js` fills both fields, clicks Calculate and checks
the visible result. Keep unit tests in `tests/unit/` and DOM integration tests in `tests/integration/`.
