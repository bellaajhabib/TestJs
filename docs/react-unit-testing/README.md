# React unit testing with Vitest

Working edition 0.1, 29 December 2026. Start with the [course](react-unit-testing.pdf) or open the [workshop](react-unit-testing.pptx) in PowerPoint Slide Show view. The green titles on slide 2 jump to sections. Use the Workshop map link on each later slide to return. Advance with a click or the right arrow. Presenter View holds the prompts and sources. Allow about 20 minutes plus questions.

The TestJS application uses plain JavaScript. The companion lab adapts the calculator to React and adds a pending state and retry behavior for teaching. It leaves the application and its package configuration intact. The JSX samples use an extra .example extension so application test runners leave them alone.

| Topic | Book pages | Workshop slides |
| --- | --- | --- |
| Test boundaries, conversions and assertions | 3–7 | 3–5 |
| DOM interaction, mock behavior and coverage | 8–12 | 6–9 |
| React state, queries, controlled promises and retry | 13–18 | 10–15 |
| Practice with worked answers | 19–21 | 16–17 |
| Evidence and open questions | 22–23 | Presenter notes |

## Run the application tests

From the TestJS root in WSL with the project dependencies installed, run the following. Edition 0.1 predates the test reorganization. The current default test script runs Vitest. The former src test files now live in tests/unit and tests/integration. Duplicate math cases were consolidated. The commands below select Vitest explicitly.

```bash
runner=node_modules/vitest/vitest.mjs
node "$runner" run --coverage --coverage.reporter=text --coverage.reportsDirectory=coverage/course-full
node "$runner" run --coverage --coverage.reporter=text --coverage.reportsDirectory=coverage/course-subset -t '^(?!handles the legacy)'
node "$runner" run tests/unit/math.test.js --coverage --coverage.include=src/math.js --coverage.reportsDirectory=coverage/course-math
```

## Run the separate React lab

Use Bash from the TestJS root. This creates a disposable lab, takes the current math and validation code, and installs the pinned direct dependencies in that directory. Transitive versions may change on a fresh install. Keep a version of Node compatible with jsdom, such as 22.22.2 or newer in the 22.x line.

```bash
labdir=$(mktemp -d)
cp src/math.js src/util/validation.js "$labdir/"
cp docs/react-unit-testing/lab/Calculator.jsx.example "$labdir/Calculator.jsx"
cp docs/react-unit-testing/lab/Calculator.test.jsx.example "$labdir/Calculator.test.jsx"
(
  cd "$labdir" || exit 1
  npm install --ignore-scripts --no-audit --no-fund --save-exact \
    react@19.3.1 react-dom@19.3.1 @testing-library/react@16.3.3 \
    @testing-library/dom@10.4.2 @testing-library/user-event@14.6.15 \
    vitest@5.1.2 jsdom@31.0.1
  node node_modules/vitest/vitest.mjs run Calculator.test.jsx --reporter=verbose
)
```

## Revision log

### 0.1 / 2026-12-29

The starting point was HEAD 05d797a with local changes to src/math.test.js and vitest.config.js plus untracked src/inputs.test.js and src/calculator.test.js. The first course follows the discussion from one floating-point assertion through numeric strings, parameterized edge cases, isolation, form recovery and legacy status tests. The React lab extends that sequence with component and async testing.

- Application run in WSL on Node 22.22.1 and Vitest 5.1.2 with V8 coverage. All 38 cases passed across five test files. Coverage of the five configured source files reached 34/34 statements, 8/8 branch outcomes, 6/6 functions and 34/34 lines. The isolated math run passed 22 cases. V8 counted no branch outcomes in math.js.
- Skipping both legacy status cases gave 36 passed and 2 skipped, 6/8 branch outcomes, 33/34 lines and 33/34 statements. The missing line was app.js:35. Check the filter if names change.
- Separate React example ran five passing tests. The optional code solutions for exercises 2, 4 and 5 passed in a separate three-case check. Neither run contributes to application coverage. npm warned that Node 22.22.1 was below the jsdom 31.0.1 engine range. The existing installation was left unchanged.
- Desktop PowerPoint 16 opened and rendered all 17 slides. Verification covered native click groups, five section transitions, notes with sources and the targets of 19 slide links. The motion uses native fades, with no macros or external media. Other viewers and live playback timing were not tested.
- Open topics include finite-number policy, whether the two legacy branches still have real callers, browser focus behavior and integrating the first real project React component.

## Maintaining the next edition

1. Inspect the current working tree, including new files, version changes, Vitest discovery patterns and any new JSX or TSX. Review available discussions, exercises and the log above. Compare changed behaviors with the previous edition.
2. Run each relevant suite separately and record the coverage denominator, mock conditions and any failures. Replace example results only with current evidence. Keep historical entries in this log.
3. Edit the existing PowerPoint with its notes and links. Review any manual changes made since the last edition. Edit [the course source](source/course.py) in parallel. Its excerpt selectors read from the project and lab. Update those selectors if code changes. Counts, dates and explanatory text are editorial and require a fresh review.
4. Rebuild on a working copy with Python 3 and ReportLab using `python source/course.py` from this folder. The script writes react-unit-testing.pdf here, draws the cover from the deck's ppt/media/image1.png and expects Windows Arial, Georgia and Consolas fonts. Set TESTJS_FONTS to their folder if needed. The current WSL Python lacks ReportLab. The original build used the bundled Windows Python. Check the cover relationship after resaving the deck.
5. Inspect rendered pages for overflow. Verify the course map, page references, native animations and navigation. Update both files under their existing names, and add an entry here with remaining questions.

Cover art used the built-in ImageGen tool. Both files embed it. The original generation prompt follows.

> Square full-bleed editorial still life for an engineering lecture about testing a calculator one function at a time. Three-quarter overhead view of a compact, beautifully engineered dark petrol blue desktop calculator. The large bright coral plus key floats directly above its exposed mechanical switch in a precise exploded view, with a single pale mint check mark on the tiny circuit board beneath it. Visible display shows only 5. Restrained Nordic industrial design, tactile matte ivory keys, realistic embossed digits, fine traces and subtle studio shadows, rich monochromatic deep teal studio background. Strong central diagonal composition. Keep the device centered with generous margins, striking clean silhouette for a book cover. No people, no titles, no logos, no extra lettering, no annotations.
