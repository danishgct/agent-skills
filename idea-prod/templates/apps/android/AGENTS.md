# {{app}} app

Instructions for work inside `apps/{{app}}/`. The rules in the root `AGENTS.md` also apply.

## Technology

> Language, framework and minimum supported versions. Link to the ADR that chose them.

## Commands

> The commands to install, run, test, lint and build, run from this folder.

## Structure

> The main folders and what belongs in each.

## Platform rules

- Follow Material Design and adapt layouts to different screen sizes.
- Support TalkBack, font scaling, and light and dark themes.
- Follow the offline and sync rules in `docs/04-engineering/ARCHITECTURE.md`.
- Update `docs/06-release/PRIVACY.md` when the app or a library collects new data.

## Before you finish

- Run the calculation and logic tests. Keep that code apart from the screens, for native apps in a plain Kotlin module, so that Gradle can test it without the Android SDK.
- Building the app and testing its screens need the Android SDK. Without it, say that they have not been built, and include the app module in the Gradle build only when an SDK is found, so that the other tests still run.
- Test on the devices and versions listed in `docs/05-quality/TEST_PLAN.md`.
- Check the loading, empty, error and success states.
