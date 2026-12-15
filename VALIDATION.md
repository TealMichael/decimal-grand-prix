# Version 1.2 verification and game balance

All measurements below come from local executions. No school device was used and no live app was deployed. The math and simulation tests read the JavaScript inside the standalone game. The browser tests run the game itself. Automated tests establish arithmetic and software behavior. Only a classroom pilot can measure engagement or learning.

## Version 1.2 checks

The change applies to division by 10, 100 and 1,000 in both Powers of 10 and Mixed practice. The correct direction for the decimal point is Left. The number generator, place-value targets, point limits, racing data and upgraded car behavior are unchanged.

- The general verification suite passed again, including 315,000 generated problems. Independent checks now assert the number of places, direction, place-value target and final quotient for all 155,000 powers-of-ten cases. The wrong-direction test uses Right and verifies that a correction is required.
- Both engines exercised 327 ÷ 100, 0.84 ÷ 1,000 and 305.2 ÷ 10. Tests covered the starting point, decimal places, repeated wrong-direction attempts, hints, selecting a new place, equivalent quotients and exactly one arrow per move on the completed model. Test windows included 390 × 844, 768 × 1024 and 1024 × 768.
- The migration check used the actual v1.1 HTML in temporary browser sessions, then switched to v1.2 at the same origin. An unsubmitted choice and a pending correction on the old checkpoint each started fresh with no inherited penalty. An already-correct direction checkpoint stayed credited. These three cases passed in Chromium and WebKit.
- On the final build, Chromium 158 finished a powers-only season with 84/84 and WebKit 26.5 finished a mixed season with one deliberate correction on each problem for 63/84. Both ran seven races and used reduced motion. The two division layouts, wrapper URL options and reloading were also checked. The 21,007 paired division cases and general verification results matched the previous JSON results.
- All device checks used simulated touch. The checks do not establish performance on a physical school iPad. The earlier balance study below covers the unchanged racing model.

Run `python tests/point.py` for the new worksheet cases. To include migration testing, pass the path to the extracted v1.1 HTML as a final argument. See the repeatable checks at the end for setup.

## Earlier version 1.1 changes and checks

Students can solve the decimal-by-whole-number problems in Box Method or Long Division. The generator, race engine and championship rules are unchanged. I ran the math, race and large-scale balance scripts against the version 1.1 HTML and compared each resulting JSON file byte for byte with its version 1.0 equivalent. The counts and simulation results matched.

### Checking the box method

The extra test in `tests/box.cjs` reads the engine embedded in `index.html`. It computes the row values independently from the dividend’s printed digits, then checks the exact fields shown for each layout. The set contains 1,000 seeded, 21-problem seasons and seven fixed examples. These overlap with the general verification suite and should not be added to its totals.

| Check | Observed result |
| --- | ---: |
| Decimal division cases exercised in both layouts | 21,007 |
| Checked groups of digits | 60,023 |
| Single digits entered beside printed digits | 39,759 |
| Of those, initial two-digit groups | 11,769 |
| Later boxes following a zero remainder | 11,026 |
| Zero quotient digits | 9,476 |
| Quotients below one | 5,002 |
| Perfect scoring paths, four points each | 42,014 |
| Deliberate mistakes corrected for three points each | 42,192 |
| Checks for a hint after a miss | 126,576 |
| Duplicate checks with no score change | 84,206 |

All assertions passed. The fixtures include 91.32 ÷ 6, 12.75 ÷ 5, 2.48 ÷ 4, 4.08 ÷ 4, 7.28 ÷ 4, 84.96 ÷ 4 and 0.24 ÷ 4. In 91.32 ÷ 6, the first subtraction leaves 3. The second box expects a carried 3 next to its printed 1. Long Division expects 31 in Bring down. One mistaken transfer affects only the remainder checkpoint in either layout. A zero remainder needs no carry in the next box. All required quotient zeros still count.

### Browser checks for the update

In each complete season, the game ran seven four-lap races, scored 21 problems and displayed the final standings. Each 63-point run included one deliberate mistake and its correction per problem. The 84-point runs used correct first attempts. A new script verifies the actual touch controls with three fixed questions in disposable pages. This exercise uses the same game code with test questions substituted only in memory.

| Engine | Size | Practice | Motion | Points | Race finishes |
| --- | --- | --- | --- | ---: | --- |
| WebKit 26.5 | 768 × 1024 | Box Method | Reduced | 63/84 | 7, 1, 1, 6, 2, 2, 3 |
| Chromium 158 | 768 × 1024 | Long Division | Reduced | 63/84 | 8, 1, 7, 5, 1, 3, 3 |
| Chromium 158 | 1024 × 768 | Mixed | Reduced | 84/84 | 2, 2, 4, 1, 3, 4, 1 |
| WebKit 26.5 | 1024 × 768 | Powers of 10 | Reduced | 84/84 | 5, 2, 3, 1, 2, 3, 2 |
| Chromium 158 | 768 × 1024 | Box Method | Animated | 84/84 | 4, 6, 4, 1, 3, 1, 1 |

The full-animation season started before a final CSS adjustment for five-digit products and the addition of place-value labels. The four reduced-motion reruns used the final standalone HTML. No JavaScript errors were reported by these runs.

- **Touch worksheet.** Both engines passed the fixed example, including circling a fact without changing answers, switching layouts, locking a started problem, correcting an incorrect carry, reloading, and entering an equivalent decimal. The tests restored a simulated version 1.0 save missing the new preference fields, then moved to a new problem using the new setting. They checked the footprint of active and completed fields in portrait and landscape. The viewport sizes were 390 × 844, 744 × 1133, 768 × 1024, 820 × 1180, 1024 × 768 and 1180 × 820.
- **Local Streamlit.** In Chromium and WebKit, the unmodified URL, `?method=box`, `?method=standard` and an unrecognized value all opened the expected worksheet. Reloading preserved the problem and a typed value in all eight cases. This was a local server test. The shared URL determines the available layouts for new work. A student can edit the URL.
- **Fixes verified.** Early runs found that the selected method could be missing in a newly saved problem and that two-digit products could extend beyond their space in a narrow five-digit worksheet. The corrected save and layout passed repeat checks.

The desktop browser engines used simulated touch input. Classroom hardware, managed Safari, persistent storage under district policies and a deployed Cloud app still need an on-site check.


## Math

The generator creates exact decimal strings from scaled integers. Long division starts from a quotient measured in tenths or hundredths. Multiplying that integer by a divisor from 2 through 9 yields the printed dividend at the same scale. A zero in the final printed tenths or hundredths position is rejected to avoid hiding a required digit. A zero in the quotient remains valid. Answers compare normalized decimal strings to avoid floating-point tolerances.

The verifier used exact integer cross-products and checked partial dividends independently using prefixes of the printed number. It checked digit alignment, product, subtraction, bounds on every remainder and termination on the final printed digit. The place-value checks matched the highlighted digit to its position in the independently verified quotient.

| Check | Result |
| --- | ---: |
| Generated questions across 15,000 season schedules | 315,000 |
| Powers-of-ten problems | 155,000 |
| Long-division problems | 160,000 |
| Individual long-division rows | 455,000 |
| Long divisions requiring an appended dividend zero | 0 |
| Long divisions with a quotient below one | 40,000 |
| Long divisions with a zero between other quotient digits | 30,968 |
| Long divisions requiring regrouping | 140,156 |
| Two / three / four rows | 40,000 / 105,000 / 15,000 |
| Mixed rounds containing both skills | 35,000 of 35,000 |
| Clean four-point grading paths | 6,300 |
| Repeated misses, hints, corrections and closed resubmissions | 6,300 |

All checks passed. Every mixed season included all eight whole-number divisors and 10 powers-of-ten problems. Each three-problem round contained both skills. The tests also covered partial misses, locked fields, empty submissions, duplicate checks and equivalent decimal entries. The example problems in the handoff were checked directly.

## Balance study

The experiment used 5,000 shared random seeds for each of 32 configurations. In total it evaluated 160,000 seasons and 1,120,000 race outcomes. Each season has exactly 0, 21, 42, 63 or 84 first-try points distributed randomly over 84 opportunities. This controls scoring while leaving student learning patterns unmodeled. The generator for opponents, track conditions, starting grid and individual pace variation was held constant across paired comparisons. Identical opponent runs were reused. Cars do not interfere with one another’s timed progress.

Balanced builds use Auto tune. Specialized builds assign a weight of 2.55 to one part and 1 to the others, subject to the same ceiling. Random strategy chooses among each stage’s legal actions with equal probability. Race and podium percentages cover all seven rounds. Title percentages are observed rates out of 5,000 seasons for each configuration. A sample rate of zero does not prove a title is impossible. At 5,000 trials a proportion near 50% has a rough 95% sampling margin of 1.4 percentage points.

### Balanced upgrades with recommended calls

| First-try accuracy | Mean finish | Race win | Podium | Championship |
| --- | ---: | ---: | ---: | ---: |
| 0% | 6.73 | 1.18% | 6.08% | 0.00% |
| 25% | 5.72 | 2.54% | 12.98% | 0.00% |
| 50% | 4.51 | 5.91% | 29.85% | 0.26% |
| 75% | 3.10 | 21.00% | 64.27% | 20.68% |
| 100% | 2.13 | 49.26% | 84.33% | 78.40% |

### Balanced upgrades with random calls

| First-try accuracy | Mean finish | Race win | Podium | Championship |
| --- | ---: | ---: | ---: | ---: |
| 0% | 7.24 | 0.61% | 3.16% | 0.00% |
| 25% | 6.52 | 1.27% | 6.51% | 0.00% |
| 50% | 5.52 | 2.86% | 15.84% | 0.00% |
| 75% | 4.14 | 10.51% | 42.83% | 2.26% |
| 100% | 3.02 | 28.62% | 66.36% | 29.64% |

### Recommended calls with different upgrade priorities

| Build | Title at 50% | Title at 75% | Title at 100% | Mean finish at 100% |
| --- | ---: | ---: | ---: | ---: |
| Balanced | 0.26% | 20.68% | 78.40% | 2.13 |
| Engine | 0.72% | 17.18% | 69.12% | 2.23 |
| Tires | 0.38% | 11.94% | 67.48% | 2.24 |
| Aerodynamics | 0.48% | 16.20% | 69.82% | 2.20 |
| Pit crew | 0.16% | 9.02% | 61.22% | 2.37 |

At full accuracy the balanced car won most often among the tested builds. The strongest specialization differed by course. Engine investment was particularly effective early and aerodynamics helped at Harbor. Pit-heavy teams generally underperformed other specialists. With 50% accuracy, engine specialists had a slightly better average finish than balanced cars.

The largest scoring difference persisted even across different racing knowledge. Perfect checkpoints with random calls produced 29.64% titles. Half the checkpoints with recommended calls produced 0.26%. A capable student can still lose a close championship. Championship wins were very rare below 75% accuracy. For students who need more practice, use podiums, passes and corrected checkpoints as progress goals.

A fixed attack, pit, attack policy won 79.30% of titles at perfect accuracy. With the same accuracy, conserving, staying out and then holding pace won 36.32%. The aggressive policy narrowly exceeded the guide at high accuracy but finished behind it at 0%, 25% and 50% by mean finish. There was no universal winner across all tested settings. The crew is a rule-based suggestion and does not see future random draws. Early and late opponents have progressively larger budgets. No score bonus or scripted catch-up changes the results.

No configuration reached the cap on all four parts. Maxing one specialization can happen in race 3 by committing 32 points to it. The four ratings have 128 combined levels and there are only 84 upgrade points.

### Measured time saved in milliseconds by a single upgrade

Each row compares level 8 against level 9 for one category with the others fixed at 8. The test used grid position four, attack, pit, attack, and 500 paired seeds per track. These values are specific to that starting build. Grip and pit changes depend on strategy.

| Part | All tracks | Sunshine | Harbor | Desert | Mountain | Rainwater | Midnight | Finale |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Engine | 52.1 | 64.4 | 39.3 | 55.5 | 43.8 | 42.3 | 65.0 | 54.2 |
| Tires | 45.2 | 35.3 | 43.9 | 46.3 | 39.6 | 71.4 | 35.7 | 44.3 |
| Aerodynamics | 48.6 | 38.6 | 62.6 | 40.9 | 60.3 | 44.1 | 44.6 | 48.8 |
| Pit crew | 45.1 | 45.1 | 45.1 | 45.1 | 45.1 | 45.3 | 45.1 | 45.1 |

Pit service alone improved by 41.5 ms in the paired runs. The rest of that improvement comes from the launch. Independent checks of all 32 increments for all four parts on all seven courses confirmed improvements in each of 896 controlled comparisons.

## Timing and graphics

For each lap the simulation computes arrival times at 80 equal-distance sections along the actual curve. Fast straights, tight corners, acceleration, wear, attack or conservation, pit service, weather and lap variation feed those times. Rain begins at 17 simulated seconds at Rainwater. Interpolation supplies the live distance. The same distance drives the standings and canvas positions. A pit stop holds distance fixed for the measured service time. Lateral lane choices separate sprites and never change the timing. This is a racing management model without collision or blocking physics. Cars can overlap briefly in a tight group.

Across the balance scenarios, the time for the full field to finish ranged from 37.03 to 43.37 simulated seconds. Decisions pause the clock. Slow devices can extend wall time. Reduced motion jumps directly to each decision and the finish using the same simulation. The first lap includes the actual grid offset. Positions gained is net grid movement. On-track passes count crossings of rivals, including repeat passes, excluding pit-lane changes. Race report times are rounded for display. Standings use full precision.

The event suite recorded 1,400 races, 6,115 stops, 3,500 player passes, 1,339,984 entries in sampled running orders and 425,741 sampled car coordinates. It cross-checked finish order, lap splits, tire condition, pit timing and reset, passes before and after each crossing, championship totals, track containment, wet versus dry final laps, and the timing-only balance model against the recorded model. An initial pit-exit interpolation issue was corrected before this suite passed.

## Earlier version 1.0 browser tests

Each complete run used the visible game handlers. Playwright touch taps covered setup and settings, the garage, strategy decisions, reports and season navigation. The high-volume keypad checks dispatched button clicks against the actual page. Additional tests tapped a whole division row through the touch controls. The correction runs intentionally missed one checkpoint on each problem. The listed seasons include development checks and release reruns. The first Chromium animated run began before the final pit-exit and course refinements.

| Engine | Size | Practice | Animation | Upgrade points | Race finishes |
| --- | --- | --- | --- | ---: | --- |
| Chromium 158 | 1024 × 768 | mixed | Animated | 84/84 | 6, 2, 6, 1, 4, 3, 2 |
| WebKit 26.5 | 768 × 1024 | mixed | Animated | 63/84 | 1, 3, 6, 6, 4, 5, 2 |
| Chromium 158 | 1024 × 768 | mixed | Reduced | 63/84 | 1, 1, 3, 1, 5, 2, 1 |
| WebKit 26.5 | 1024 × 768 | long | Reduced | 84/84 | 5, 8, 1, 1, 1, 2, 2 |
| WebKit 26.5 | 768 × 1024 | power | Reduced | 84/84 | 4, 8, 4, 3, 2, 1, 5 |
| Chromium 158 | 1024 × 768 | power | Reduced | 63/84 | 4, 3, 2, 4, 1, 3, 3 |
| Chromium 158 | 768 × 1024 | long | Reduced | 63/84 | 2, 4, 5, 5, 3, 3, 2 |
| WebKit 26.5 | 768 × 1024 | mixed | Reduced | 63/84 | 2, 5, 6, 3, 4, 2, 2 |

Browser tests checked visible order, three calls at each race, all strategy buttons, the 21-problem loop, mid-season reloads, the final points table, restart confirmation, session-only operation and JavaScript errors. Animated runs also paused and resumed during a race. A separate responsive sweep tested 390 × 844, 744 × 1133, 768 × 1024, 810 × 1080, 820 × 1180, 1024 × 768, 1080 × 810, 1180 × 820 and 1366 × 1024 in both engines. The sweep included a zero-point garage, a race without upgrades, a corrupt save, and switching orientations. A local Streamlit 1.68.0 server loaded the game at full viewport size in both engines. Starting a season and reloading restored the same problem inside the iframe.

### Remaining checks

A desktop WebKit run cannot certify iPadOS Safari, MDM restrictions, the district network filter, storage retention, or performance of the public Streamlit host. Verify on the target device and network before class. A centrally collected report and cross-device saves are outside this release. Gameplay is silent.

## Repeat the checks

Node.js 24 was used for the first three commands. The optional browser suite used Python 3.12 and Playwright 1.62.0. Browser test dependencies are intentionally separate from the deployment requirements. Replace the Chromium executable path through the optional CHROME_BIN environment variable if needed.

```sh
node tests/box.cjs
node tests/verify.cjs
node tests/measure.cjs 5000
python -m pip install playwright
python -m playwright install chromium webkit
python tests/methods.py
python tests/browser.py --engine chromium --mode long --method box --animated --portrait
python tests/browser.py --engine webkit --mode long --portrait --correct
python tests/browser.py --engine chromium --mode long --method standard --portrait --correct
python tests/browser.py --engine chromium --mode mixed
python tests/browser.py --engine webkit --mode power
```

For the optional wrapper test, launch the included Streamlit app locally and pass its address to `python tests/links.py http://127.0.0.1:8501/`. Use the actual port shown by your local server.

The JSON files in the tests directory contain the observed counts and every configuration, including circuit-level averages. The verified standalone file has SHA-256 digest `4776f7cdef1508337d87cb9e774b9e5ad23b37c67095b58d4691cbeee9874aa9`.
