# {{app}} app

Instructions for work inside `apps/{{app}}/`. The rules in the root `AGENTS.md` also apply.

## Technology

> Language, framework and minimum supported versions. Link to the ADR that chose them.

## Commands

> The commands to install, run, test, lint and build, run from this folder.

## Structure

> The main folders and what belongs in each.

## Service rules

- Change `docs/04-engineering/openapi.yaml` before or with the code. It is the contract for every app. If it does not exist yet, ask to create it.
- Do not break released mobile apps, because users update them late. Add fields instead of changing or removing them.
- Check authentication and authorization on every endpoint.
- Change the database only through migrations.
- Never log secrets or personal data.

## Before you finish

- Test success, invalid input and unauthorized requests for each endpoint.
- Confirm that responses match the contract.
