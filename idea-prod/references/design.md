# Design: steps 5 to 7

Read this before you research, design or restyle an interface. The aim is a product that people would trust and pay for, not a working form with default styling.

## Research what already exists

Do this even when user interviews are waived. It needs no users.

1. Use the tools you have: web search, page reads, a browser for public pages and demos, and a design tool if one is connected. Do not sign up for services or enter the user's data. Do not change files in the user's design tool unless they asked for that.
2. Look at five or more comparable products: product pages, help articles, store screenshots and reviews. Reviews are the closest thing to user complaints you can get without interviews.
3. Look up published guidance for the exact tasks in this product, for example number entry, charts, empty states or sign-up.
4. If the browser cannot reach those sites, use search results, help pages, reviews and stored copies. Reading about a screen is not seeing it, so say which it was.
5. Note what comparable products charge and for what. If this product is meant to earn money and has no price yet, list that under "Waiting for a person".
6. Write what you found in `UX_RESEARCH.md`, and turn it into numbered decisions. If you could not open a source, do not cite it.

## Choose a direction

1. Write down who uses it, where, how often, and the one question each screen answers. The answer to that question gets the most weight on the screen.
2. Sketch two or three clearly different directions for the main screen, as HTML with realistic data, and compare screenshots of them side by side. Choose one and record why. Skip this only if the user has a design already.
3. Give it an identity: a wordmark or simple mark, a colour palette with a purpose for each colour, and a type choice with a real scale. Avoid looks that say nothing, such as grey cards in a grid with one blue. Do not copy another product's branding.
4. Put colours, type, spacing, radius, elevation and motion in tokens in the code. Fonts and icons must be licensed for this use and served by the app itself. Try the font with the characters the product needs before you choose it: every currency sign, a true minus, accented names, and digits that line up in columns.
5. Go back to the idea and check that the main screen shows each thing it asks for. A comparison that is the reason for the product, such as two currencies, needs its own place.

## What a finished interface has

- **A way in.** Someone who is signed out can see what the product does, for whom, and why to trust it. Page titles, icon and sharing text are set. A sharing image can wait until there is a public address.
- **A first use that leads somewhere.** The empty product shows the next step and how many are left, and gives a result as early as possible. It never fills in made-up data as if it were theirs.
- **Structure.** Navigation shows where you are and works with a thumb on a phone. Wide screens use their width without large holes. Rarely used account actions stay out of the way.
- **Hierarchy.** One main thing on each screen. Detail opens when it is wanted. Explanations sit where the question comes up, not in a block of grey text.
- **Charts where a picture answers faster than a number.** Each has a title that says what it shows, direct labels, and the same facts as text or a table. No chart for a single value or for history that does not exist.
- **Forms that help.** The right keyboard and format for each field, currency shown inside it, errors at the field in plain words, and nothing lost after an error. A value that is probably wrong, such as one with the sign of another currency, stops the save. A warning alone is easy to miss.
- **Every state.** Loading in the shape of what is coming, empty, partial, error with a way on, saved, and undo after deleting. The message with undo stays until it is used or dismissed. Only what really cannot be undone needs a confirmation that says so.
- **Feedback.** People see that an action worked and what changed. Motion is short, has a purpose, and stops when the device asks for less motion.
- **Access.** WCAG 2.2 AA, keyboard, visible focus, 44-pixel targets for touch, 200% text, and no meaning carried by colour alone.
- **Speed.** Set a limit for the first load and measure it, for example 150 kB compressed and the main content within 2.5 seconds on a slow phone.
- **Figures from one place.** If the server does the calculations, a new chart or sentence gets its values from there too. Small additions to the API are part of a redesign. Existing figures must not change.

## Review it as a picture

Code that looks right often is not. Take screenshots and open them.

1. Walk through each flow in the running product and read the form code before you take pictures. Paste the wrong thing into every field: another currency's sign, letters, a negative, a very long text. These faults do not show in a screenshot.
2. Capture every screen. For a web app, `scripts/capture.mjs` does this and makes contact sheets, so that you can open a few sheets instead of a hundred files. For a native app, use the simulator or emulator. If time is short, these combinations find the most:
   - typical data on a phone (390 wide), a tablet (820) and a desktop (1440), in light and dark
   - difficult data at 320 and 1440: long names, very large numbers, negative totals, twenty rows
   - 200% text on a phone, and no data at all
   - open forms, errors and messages, which a page capture does not show
3. Look at each one as a critical designer who did not build it. Ask:
   - Can you tell within five seconds what this is and what to do?
   - Does anything look default, crowded, empty, misaligned, cut off or repeated?
   - Is anything there only for the developer?
   - Would it look at home next to the best product in `UX_RESEARCH.md`?
4. Compare each flow with the ten usability heuristics by Jakob Nielsen.
5. List the problems in the design review table in `SCREENS.md` (copy the table from the template if the project is older), fix them, and capture again. Repeat until no serious problem is open. Expect at least two rounds. Run all tests again after the last fix, because a visual fix can break something that is not visible, such as text that people copy.

A review by you is not a test with users. Say so in `USABILITY_REPORT.md` and in your report.
