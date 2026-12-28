---
name: idea-prod
description: Takes a product from idea to production in 12 steps (idea, validation, PRD, MVP, UX, UI, prototype, architecture, development, testing, launch, iteration). Use when the user wants to start a new web, iOS or Android product, set up its folders and documents, add an app, document or feature spec to a project made this way, or work on its current step.
---

# Idea to production

Sets up a project with the documents each step needs, then guides the user through the steps.

This skill's folder is the one that contains this file. Commands below write it as `<skill>`; replace it with the real path. They need Python 3.9 or later and nothing else.

- `scripts/scaffold.py` creates the files. Run it; do not create the structure by hand.
- `FOLDER_STRUCTURE.md` is the full tree, with what each file is for. Read it when the user asks what a file is or whether they need it.
- `scripts/capture.mjs` takes the screenshots for a design review of a web app and puts them on contact sheets. It needs Node.js and Playwright in the project. The top of the file explains its options.
- `references/design.md` covers UX research, visual design and design review. Read it for steps 5 to 7 and whenever an interface is built or changed.
- `references/release.md` covers staging, production, launch and the first review. Read it for steps 9 to 12.
- `templates/` holds the content the script copies. Do not edit it while working on a project. Its `AGENTS.md` files are for generated projects, not for you now.

## Choose what to do

- No project yet: follow **Start a project**.
- The project has `docs/README.md` with a "Current step" line: follow **Continue a project**.
- The user wants another app, document or feature in it: follow **Add to a project**.
- An existing codebase without that file: ask whether to add the structure to it. The script skips files that exist, so an existing `README.md`, `AGENTS.md` or `CLAUDE.md` stays as it is. Afterwards, tell the user which of those were skipped, and offer to merge in the template's rules.

## Start a project

1. Ask these together, leaving out what the user has already said, and wait for the answers before you create anything. Do not guess. If their idea strongly implies an answer, state it and ask them to correct it.
   - What is the idea, in a sentence or two?
   - What is the project called, and where should its folder go? The folder name becomes the project name. If they have no preference, suggest a new folder inside the current one.
   - Which comes first: web, iOS, Android, or the API without an app?
   - Does it need a backend (a server, for example to keep data the same on several devices), or does data stay on the device? Will it store data?
   - Will people sign in? Will it take payments or hold personal data?
   - Solo or team? Will the repository be public?

   Apart from the name and folder, "not decided yet" is a fine answer. Leave that part out, because it can be added later.

2. Turn the answers into options:

   | Answer | Option |
   | --- | --- |
   | Comes first | `--app web`, `--app ios`, `--app android`, or `--app api` for the API alone |
   | Needs a backend | `--app api --with openapi.yaml` |
   | Stores data | `--with DATA_MODEL.md` |
   | Sign-in, payments or personal data, including location | `--with THREAT_MODEL.md` |
   | iOS or Android comes first | `--with STORE_LISTING.md` |
   | Team | `--with .github` |
   | Public repository | `--with SECURITY.md` |
   | First feature already known | `--feature 001-short-name` |

   Each option takes one value, so repeat the option for more, such as `--app web --app api`.

   `--list` shows every optional entry. Use `--all` only if the user asks for everything.

3. Preview, then create:

   ```
   python3 <skill>/scripts/scaffold.py <target> --app web --app api --with openapi.yaml --with DATA_MODEL.md --dry-run
   python3 <skill>/scripts/scaffold.py <target> --app web --app api --with openapi.yaml --with DATA_MODEL.md
   ```

   If the target already has files, show the user the preview and get their agreement before creating.

4. If the folder is not in a git repository, offer to run `git init`. If they are not there to answer, leave it and mention it at the end. Tell the user what was created, then go to **Continue a project**. Use the idea they gave you to begin `docs/01-discovery/PRODUCT_VISION.md`.

## Continue a project

1. Read the project's `AGENTS.md` and follow it. It holds the working rules, including how to build a feature.
2. Read `docs/README.md` for the current step, its documents and the check that ends it.
3. Read the documents for that step. Lines starting with `>` are prompts nobody has answered yet.
4. Ask the user for what only they know, a few questions at a time. Draft the rest from their answers and from research, with sources. Never invent interviews, metrics or test results.
5. Set the finished draft's status to `Draft` in `docs/README.md`, then show how the step does against its check. The user approves documents and moves to the next step, not you.
6. When you stop, tell the user what works and how it was tested, what is untested or missing, and what you need from them.

### When the user wants to move faster

If they ask for several steps at once, approve in advance or waive checks, go ahead and do what they asked. Then:

- Set finished documents to `Approved` with "in advance" and the date, so nobody later thinks they were read. "I approve them as you finish them" is the same thing. Keep a document as `Draft` if it is only started or holds a decision they still have to make, such as accepting a security risk.
- Record each waived check in `docs/README.md` under "Skipped or deferred". If that leaves a document with nothing to hold, set it to `Waived` and write one line in it that says it was not done. VALIDATION_REPORT still records the decision to go on. Do not fill the other sections with substitutes.
- If a check fails that they did not waive, such as the gap in the market, list it there too and put it near the top of your report.
- Still do what needs no users, such as looking up competitors and UX research, and say plainly if you find a reason to stop.
- If they let you go on although known problems are not accepted, go on, and leave the problems open for them.
- List the decisions they still have to make under "Waiting for a person" in `docs/README.md`, and name the most important first in your report.

### When a released product goes back a step

A redesign or a new feature on a product that is already released does not start the 12 steps again.

- Leave the current step where it is, and write beside it which steps are being redone and why.
- Set each document you change back to `Draft` until it is approved again. Leave the others alone.
- Put the change in a new folder in `specs/`, so that its acceptance criteria can be tested. If the design documents already describe it, link to them instead of repeating them.
- Older projects may lack sections that these instructions name. Copy them from the template. The script says which ones the index lacks when you run it again.

### When the API comes first

Steps 5 to 7 are about screens. Write USER_FLOWS as the calls a person's task needs, with their errors. Set UX_RESEARCH, SCREENS, DESIGN_SYSTEM and USABILITY_REPORT to `Deferred` until the first app, unless the user wants them now. Do the same for the choice between native and cross-platform.

### When the user gives an example or figures

Work it through before writing the rules. If something is counted twice, left out or contradicts the text, follow the example, write down what it implies, and ask the user about it.

## Add to a project

Run the script again on the same folder. It never overwrites a file; it only adds status rows to `docs/README.md`.

```
python3 <skill>/scripts/scaffold.py <target> --app android --with STORE_LISTING.md
python3 <skill>/scripts/scaffold.py <target> --feature 002-login
```

For a feature, use the next free number in `specs/`. A re-run also recreates any core file the user has deleted, so preview with `--dry-run` first and point those out.
