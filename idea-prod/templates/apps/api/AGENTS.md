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
- Keep the contract and the code matching with an automated test, or generate one from the other.
- Do not break released mobile apps, because users update them late. Add fields instead of changing or removing them.
- Check authentication and authorization on every endpoint.
- Change the database only through migrations.
- Send money as an exact value with its currency, never as a floating-point number.
- Never log secrets or personal data.

## Before you finish

- Test success, invalid input, requests without sign-in, and requests for another user's data for each endpoint.
- Confirm that responses match the contract.
