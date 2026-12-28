# Agent instructions for {{project}}

Shared instructions for Codex and Claude Code. `CLAUDE.md` imports this file, so change rules here only.
Keep this file under 200 lines and link to `docs/` for detail.

## Start here

1. Read `docs/README.md`. It shows the current step and the status of every document.
2. Read the documents for that step before you change anything.
3. Before you edit anything in `apps/<name>/`, read `apps/<name>/AGENTS.md`. It may not load by itself.

## Rules

- Work from the documents. If a requirement, design or decision is missing or unclear, ask. Do not invent it.
- Do not start a later step until the check for the current step has passed, or a person has waived it or decided to go on anyway. Record that in `docs/README.md` under "Skipped or deferred", and leave the skipped boxes unticked.
- Lines that start with `>` in a document are prompts. Replace each one with the answer. A prompt that is still there means that part is unanswered.
- State each fact in one document and link to it from the others.
- When you finish a draft, set its status to `Draft` in `docs/README.md`. Only a person approves a document, passes a step or waives a check. When they do, record it with their name, or "owner" if you do not know it, and the date. If they approved in advance, write "in advance". Leave anything they must judge for themselves, such as accepting a security risk, open for them.
- If an optional document's condition becomes true, say so and suggest creating it.
- Record each significant technical choice as a new file in `docs/04-engineering/adr/`.
- Commit when a person asks you to, or has said that you may. Never commit secrets. Never deploy to production, delete data or publish a release without a person's approval.

## Build a feature

Work on one feature at a time, in this order:

1. Create `specs/NNN-feature-name/` with the next free number, using the same headings as the existing specs. Write `spec.md`: requirements and acceptance criteria. Say what the feature depends on, such as sign-in or a way to enter data. If that does not exist yet, include it or make it the feature before this one, so that people can use the result with their own data. Ask a person to approve the spec.
2. Write `plan.md`: the technical approach. Then write `tasks.md`: the steps for each platform.
3. Implement the tasks and tick them off in `tasks.md`.
4. Write automated tests that cover every acceptance criterion, and put its ID in the test's name. If the spec has a worked example, test its exact figures. Then run the built app the way a user would, not only in development mode.
5. Review the code and its security. Fix what you find.
6. Take screenshots of the changed screens, on phone and desktop, light and dark, and look at them. Compare them with `docs/03-design/SCREENS.md` and `docs/03-design/DESIGN_SYSTEM.md`, and fix what looks wrong or unfinished.
7. Update affected documents and `CHANGELOG.md`. Ask a person to review, then merge and deploy to staging. If there is no staging yet, ask where to host it and leave that task open.

A feature is finished when its acceptance criteria pass, not when the code is written.

## Code

- Follow the patterns already in the codebase before adding new ones.
- Keep business logic separate from the interface so that it can be tested alone.
- Keep the backend a single application unless an ADR says otherwise.
- Validate input at every boundary and use secure defaults.
- If you add a code formatter, exclude Markdown. Reformatted tables make the documents hard to edit.
- Put unit tests beside the code, or where the language's tools expect them. Put tests that span several apps in `tests/e2e/`.
- Run the checks below before you call a task done, and report failures as they are.
- If this machine lacks a tool, such as Xcode or the Android SDK, keep the logic in a module that can be tested without it. Leave the untested tasks open and say what a person has to run.

## Commands

> Replace this line with the commands that work from the root. List only the ones that are not obvious.

| Task | Command |
| --- | --- |
| Install | |
| Run | |
| Test | |
| Lint and type check | |
| Build | |
