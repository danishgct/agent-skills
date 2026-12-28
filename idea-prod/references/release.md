# Release: steps 9 to 12

Read this when the must-have features are nearly done, or when the user asks for staging, production or launch.

## Before staging

- Finish every must-have in `MVP_SCOPE.md`. If people sign in, that includes password reset and account deletion.
- Build the events in `METRICS.md`. They cannot be added for the days that have already passed.
- Ask where it should be hosted. If there is no host yet, offer a rehearsal: staging and production as separate deployments on this machine, closed to the outside, with a local mail catcher. Call it a rehearsal everywhere, because a real server, domain, certificate and mail provider remain unproven.
- Add a pipeline that runs all checks on every change, once the code has a remote.

## Staging and production

- Build once, and promote the same build. Production refuses what staging has not passed.
- Keep data, secrets and addresses separate. No secret goes in the repository or the build.
- Production uses HTTPS, secure cookies, security headers, a health check, a user without administrator rights, limits on sign-in attempts, and structured logs without personal data.
- Do not leave test people in production.
- Commands that show logs should end by themselves unless asked to follow. One that never ends blocks an agent and a pipeline.
- Write the released version in as few places as you can, such as the changelog and the results in `TEST_PLAN.md`. Link to them from other documents.

## Prove it, do not assume it

Make sure that a check can fail. A front page with an example can show the same figure as the real page, so sign in and compare something that only the real data can give.

Try each of these where a failure is safe, and write down what happened and on which version:

- the end-to-end tests against the deployed build
- roll back and forward again, with data in place
- restore a backup to an empty environment and over damaged data, and compare a known figure
- a broken release, which must not replace the working one
- the app stopped, and an alert that arrives
- each outside service down, such as mail
- expected traffic, with the assumption behind the number
- deletion, checked in the database and the next backup
- a dependency audit, and a search for secrets

Repeat the ones a later change could have broken.

## Launch decision

A person decides. Permission to deploy a rehearsal is not a decision to launch, and does not accept known risks. Put every open risk, account, piece of legal advice and untested browser in "Waiting for a person" in `docs/README.md`, and link to it from other documents instead of repeating it.

## First review

Use real measurements only. If nobody uses the product yet, say that, note what the release itself taught you, and propose the date and the number that will decide what comes next.

## Report

Say what is running and where, what was proven, what was not, and the exact steps to go live.
