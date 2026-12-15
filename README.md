# Decimal Grand Prix 1.2

**Divide. Upgrade. Race.** Manage car 27 through seven four-lap races. Solve three untimed division problems before each race. All eight cars take part through the finale.

## Open the game

Download the folder or extract the ZIP first. Open [index.html](index.html) in a modern browser on a computer. The file contains the game, drawing code, fonts, practice generator, simulation and saving logic. There is no build step. A file preview or the iPad Files app may show the source or a static preview. Use the hosted link in Safari on student iPads.

## Updating a version 1.1 Streamlit app

Replace only `index.html` in the original repository, at the same level as `streamlit_app.py`. The existing wrapper and requirements continue to work. Keep the same app address to preserve the class QR code and students’ browser storage. The footer shows v1.2 after a refresh. A pending answer to the old digit-direction question clears on the new prompt. Completed work and previously earned points stay in place. If “Session only” appears, finish the session before reloading.

## Teaching division by powers of 10

Keep the digits in order and move the decimal point one place left for every factor of ten in the divisor. Each place makes the value of the number one tenth as large. The first two checkpoints mark the starting point without showing which direction to choose. Students see the place-value chart after answering the direction question and the arrows after entering a correct quotient.

For **327 ÷ 100**, the starting point is just after the 7. The point moves **two places left**. The 7, originally in the ones place, is now in the hundredths place. The answer is **3.27**. Check the result by multiplying 3.27 by 100. When a whole number has too few digits, use placeholder zeros, as in 9 ÷ 1,000 = 0.009. Settings can display the divisor as 10³.

## Division layouts

Choose **Decimal ÷ whole number** to use this worksheet every time. **Mixed practice** also includes a decimal-by-whole-number problem before every race. Both layouts use the same exact problems and leave the work for students to enter. Have paper ready.

- **Box Method** opens first on a new browser. Each dividend digit has a box. Write the quotient digit above, put the product under the given digit and subtract to find the remainder. Press **Check box**. A red arrow points from a nonzero remainder to the next box. Enter only the carried digit in **Carry**. When a multi-digit whole part starts with a digit smaller than the divisor, group it with the next whole-number digit to begin.
- **Long Division** stacks the subtraction rows. Write the quotient digit, product and remainder. In **Bring down**, type the whole new number made by grouping the remainder with the next printed digit. Press **Check row**.
- Tap a space on the paper or its matching keypad label. **Next** moves between fields. In Box Method, tap **Facts** to show the divisor’s multiplication list. Tap one fact to circle it. A second tap removes the circle. This optional reference never fills in answers or changes the score.
- Correct fields lock when a complete box or row is submitted. A blank field stops grading. Hints progress after repeated misses. Students must correct all errors. A zero quotient digit still needs to be entered. For instance, 4.08 ÷ 4 gives 1.02. Every problem ends on the last printed dividend digit.

### Model the difference with 91.32 ÷ 6

The first quotient digit is 1. Subtract 6 from 9 to leave 3 tens. Regroup those 3 tens as 30 ones. Together with the printed 1, that makes 31 ones. In Box Method, type **3** beside the 1. In Long Division, type **31** in Bring down. Both continue with a quotient digit of 5, product 30 and remainder 1. The final quotient is 15.22. Page 2 of the teacher guide illustrates the first carry.

### Let students choose or share one method

**Settings → Decimal ÷ whole number** offers Student choice, Box Method and Long Division. In Student choice, switch methods before typing. A browser with working storage remembers the selection. The current problem keeps its layout after entry begins, even if you change Settings. The game can resume in-progress standard work saved by version 1.0 when opened on the same site with the same stored data.

| Add to the end of the game URL | Effect on new division work |
| --- | --- |
| No suffix | Use the setting on that device, initially Student choice |
| `?method=box` | Use Box Method |
| `?method=standard` | Use Long Division |

These suffixes work with the supplied Streamlit wrapper and with a separately hosted copy of index.html. Use `&method=box` or `&method=standard` if there is already a query string. The links select a layout for convenience. Students can change the URL. There is no teacher password, tracking or central account.


## Publish a separate copy through Streamlit

Only these three files need to be in the root of the new repository.

| File | Purpose |
| --- | --- |
| `index.html` | Standalone game |
| `streamlit_app.py` | Loads the local game in an iframe sized for the browser |
| `requirements.txt` | Pins the tested Streamlit release |

1. Create a **new** repository at [GitHub](https://github.com/new), for example `decimal-grand-prix`. Initializing with a README gives you a branch to upload to. Do not use your Decimal Draft repository.
2. Choose **Add file → Upload files**. Drop in the three extracted files. Commit them to the main branch. Check that the three filenames appear beside each other at the top level. If a browser renamed a download, use the names from the ZIP.
3. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with your GitHub account. Choose **Create app** and the option for an existing app. Select the new repository and branch (usually `main`). Enter `streamlit_app.py` as the main file. Choose an available subdomain and deploy. No secrets are needed.
4. Check the app’s sharing settings. For account-free student access, the Streamlit app must be public. A public app can be opened by anyone, and a public GitHub repository also exposes the source. Confirm the intended audience before making either public. The game asks for no real student names.
5. Open the resulting `streamlit.app` URL in a signed-out browser and test on a student iPad. Share that link with the class. GitHub Pages is unnecessary.

Official guides are available for [uploading files](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository), [Cloud deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy), [app visibility](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app), and [the iframe API](https://docs.streamlit.io/develop/api-reference/text/st.iframe).

### Optional local wrapper check

Use Python 3.12 in a clean virtual environment. From the extracted project directory, run the following commands.

```sh
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

## Classroom use

- Pick a fictional team, driver and color, then choose Mixed practice, Powers of 10 or Decimal ÷ whole number. Settings can display 10¹, 10² and 10³. The mixed schedule includes both skills every round, with 11 decimal-by-whole-number problems and 10 place-value problems.
- A power-of-ten problem scores one point each for the number of places, direction of the decimal point, highlighted digit’s new place and quotient. Both decimal division layouts give one point each for first-try quotient digits, products and remainders across all boxes or rows. The remainder point includes carries and bring-downs. These three points post after the last box or row. The final quotient earns its own point. A correction affects only its checkpoint. Math accuracy uses the first-try points earned on completed problems. Equivalent answers such as .62, 0.62 and 0.620 receive the same credit.
- **Auto tune** spends the remaining points. Undo upgrades before launching a race with the minus buttons or garage Reset. All four parts have a level 12 bonus and a cap of 32. Spend one point per level. A season has 84 possible points and 128 total levels, so students always have choices. A zero-point round can still race.
- Follow the white YOU marker. Set pace after lap 1, decide on tires after lap 2, then choose a final push after lap 3. The crew’s advice is a suggestion. Grip, speed, service speed and cornering affect the actual timing. The standings and animation use the same distance-time data. There is no manual steering, audio requirement, paid upgrade or additional currency.
- Finishes earn 12, 9, 7, 5, 4, 3, 2 and 1 championship points. Ties go to counts of wins, seconds and so on, then cumulative time. In **Championship**, select a completed race for the lap splits. The final dashboard includes a first-try breakdown. Ask students to show this page before a reset.
- Reduced motion follows the device preference until changed in Settings. It advances to still frames at the strategy decisions, retaining the same scoring and simulation. The pause menu also offers still updates.

## Saving and privacy

The browser keeps one current season under `decimal.grandprix.v1` for that browser profile and site when storage is available. Use the same URL and tab for a student. Multiple simultaneous tabs can overwrite each other. A blocked storage message means progress is kept only while the loaded game stays open. Clearing website data, private browsing limits, a changed URL or switching devices can remove access to a save. A new season replaces the old one after confirmation.

The game has no server-side gradebook, login, analytics calls or remote assets. The hosting provider can process normal web requests. Local results are intended for formative practice. Students with access to developer tools can inspect game state. Avoid using these scores for secure testing.

## Before class

Try the student link on school Wi-Fi and rotate a managed iPad. Verify the touch keypad, decimal point, a correction, and a reload on the same problem. Complete a garage visit and race, then reopen the link. Look for a session-only warning. If performance is limited, use reduced motion. Review the [test report](VALIDATION.md) for what has and has not been tested.

## Included materials

The PDF provides a five-page teaching and deployment guide. The optional `tests` directory contains repeatable arithmetic, race, browser and balance tests and raw results. These materials do not need to be deployed.

Inter, Caveat and Barlow Condensed are distributed under the SIL Open Font License 1.1. Copyright notices and the license are embedded in the game. All circuit drawings, car artwork and game logic were created for this project.
