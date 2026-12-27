# {{app}} app

Instructions for work inside `apps/{{app}}/`. The rules in the root `AGENTS.md` also apply.

## Technology

> Language, framework and minimum supported versions. Link to the ADR that chose them.

## Commands

> The commands to install, run, test, lint and build, run from this folder.

## Structure

> The main folders and what belongs in each.

## Platform rules

- Follow Apple's Human Interface Guidelines and use native navigation.
- Support Dynamic Type, VoiceOver, and light and dark appearance.
- Follow the offline and sync rules in `docs/04-engineering/ARCHITECTURE.md`.
- Update `docs/06-release/PRIVACY.md` when the app or a library collects new data.

## Before you finish

- Run the calculation and logic tests. Keep that code apart from the screens, for native apps in a Swift package without UIKit or SwiftUI, so that `swift test` can run it without Xcode.
- Building the app and testing its screens need a Mac with Xcode. Without one, say that they have not been built, and describe the project in a file a generator such as XcodeGen can read, not in a hand-written `.xcodeproj`.
- Test on the devices and versions listed in `docs/05-quality/TEST_PLAN.md`.
- Check the loading, empty, error and success states.
