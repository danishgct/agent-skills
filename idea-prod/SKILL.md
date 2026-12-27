---
name: idea-prod
description: Takes a product from idea to production in 12 steps (idea, validation, PRD, MVP, UX, UI, prototype, architecture, development, testing, launch, iteration). Use when the user wants to start a new web, iOS or Android product, set up its folders and documents, add an app, document or feature spec to a project made this way, or work on its current step.
---

# Idea to production

Sets up a project with the documents each step needs, then guides the user through the steps.

This skill's folder is the one that contains this file. Commands below write it as `<skill>`; replace it with the real path. They need Python 3.9 or later and nothing else.

- `scripts/scaffold.py` creates the files. Run it; do not create the structure by hand.
- `FOLDER_STRUCTURE.md` is the full tree, with what each file is for. Read it when the user asks what a file is or whether they need it.
- `templates/` holds the content the script copies. Do not edit it while working on a project. Its `AGENTS.md` files are for generated projects, not for you now.

## Choose what to do

- No project yet: follow **Start a project**.
- The project has `docs/README.md` with a "Current step" line: follow **Continue a project**.
- The user wants another app, document or feature in it: follow **Add to a project**.
- An existing codebase without that file: ask whether to add the structure to it. The script skips files that exist, so an existing `README.md`, `AGENTS.md` or `CLAUDE.md` stays as it is. Afterwards, tell the user which of those were skipped, and offer to merge in the template's rules.

## Start a project

1. Ask these together, leaving out what the user has already said. Do not guess the answers.
   - What is the idea, in a sentence or two?
   - What is the project called, and where should its folder go? The folder name becomes the project name.
   - Which platform comes first: web, iOS or Android?
   - Does it need a backend? Will it store data?
   - Will it have accounts, payments or personal data?
   - Solo or team? Will the repository be public?

   "Not decided yet" is a fine answer. Leave that part out, because it can be added later.

2. Turn the answers into options:

   | Answer | Option |
   | --- | --- |
   | First platform | `--app web`, `--app ios` or `--app android` |
   | Needs a backend | `--app api --with openapi.yaml` |
   | Stores data | `--with DATA_MODEL.md` |
   | Accounts, payments or personal data | `--with THREAT_MODEL.md` |
   | iOS or Android comes first | `--with STORE_LISTING.md` |
   | Team | `--with .github` |
   | Public repository | `--with SECURITY.md` |

   `--list` shows every optional entry. Use `--all` only if the user asks for everything.

3. Preview, then create:

   ```
   python3 <skill>/scripts/scaffold.py <target> --app web --dry-run
   python3 <skill>/scripts/scaffold.py <target> --app web
   ```

   If the target already has files, show the user the preview and get their agreement before creating.

4. Tell the user what was created, then go to **Continue a project**. Use the idea they gave you to begin `docs/01-discovery/PRODUCT_VISION.md`.

## Continue a project

1. Read the project's `AGENTS.md` and follow it. It holds the working rules, including how to build a feature.
2. Read `docs/README.md` for the current step, its documents and the check that ends it.
3. Read the documents for that step. Lines starting with `>` are prompts nobody has answered yet.
4. Ask the user for what only they know, a few questions at a time. Draft the rest from their answers and from research, with sources. Never invent interviews, metrics or test results.
5. Set the finished draft's status to `Draft` in `docs/README.md`, then show how the step does against its check. The user approves documents and moves to the next step, not you.

## Add to a project

Run the script again on the same folder. It never overwrites a file; it only adds status rows to `docs/README.md`.

```
python3 <skill>/scripts/scaffold.py <target> --app android --with STORE_LISTING.md
python3 <skill>/scripts/scaffold.py <target> --feature 002-login
```

For a feature, use the next free number in `specs/`. A re-run also recreates any core file the user has deleted, so preview with `--dry-run` first and point those out.
