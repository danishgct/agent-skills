# Agent instructions for {{project}}

Shared instructions for Codex and Claude Code. `CLAUDE.md` imports this file, so change rules here only.
Keep this file under 200 lines and link to `docs/` for detail.

## Start here

1. Read `docs/README.md`. It shows the current step and the status of every document.
2. Read the documents for that step before you change anything.
3. Before you edit anything in `apps/<name>/`, read `apps/<name>/AGENTS.md`. It may not load by itself.

## Rules

- Work from the documents. If a requirement, design or decision is missing or unclear, ask. Do not invent it.
- Do not start a later step until the check for the current step has passed.
- Lines that start with `>` in a document are prompts. Replace each one with the answer. A prompt that is still there means that part is unanswered.
- State each fact in one document and link to it from the others.
- When you finish a draft, set its status to `Draft` in `docs/README.md`. Only a person sets `Approved`, passes a step, or changes the current step.
- If an optional document's condition becomes true, say so and suggest creating it.
- Record each significant technical choice as a new file in `docs/04-engineering/adr/`.
- Never commit secrets. Never deploy to production, delete data or publish a release without a person's approval.

## Build a feature

Work on one feature at a time, in this order:

1. Create `specs/NNN-feature-name/` with the next free number, using the same headings as the existing specs. Write `spec.md`: requirements and acceptance criteria. Ask a person to approve it.
2. Write `plan.md`: the technical approach. Then write `tasks.md`: the steps for each platform.
3. Implement the tasks and tick them off in `tasks.md`.
4. Write automated tests that cover every acceptance criterion.
5. Review the code and its security. Fix what you find.
6. Compare the result with `docs/03-design/SCREENS.md` and `docs/03-design/DESIGN_SYSTEM.md`.
7. Update affected documents and `CHANGELOG.md`. Ask a person to review, then merge and deploy to staging.

A feature is finished when its acceptance criteria pass, not when the code is written.

## Code

- Follow the patterns already in the codebase before adding new ones.
- Keep business logic separate from the interface so that it can be tested alone.
- Keep the backend a single application unless an ADR says otherwise.
- Validate input at every boundary and use secure defaults.
- Put unit tests beside the code. Put tests that span several apps in `tests/e2e/`.
- Run the checks below before you call a task done, and report failures as they are.

## Commands

> Replace this line with the commands that work from the root. List only the ones that are not obvious.

| Task | Command |
| --- | --- |
| Install | |
| Run | |
| Test | |
| Lint and type check | |
| Build | |
