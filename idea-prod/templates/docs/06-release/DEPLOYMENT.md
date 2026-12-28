# Deployment

How code reaches users, and how to undo it. Written before the first staging release.

## Environments

| Environment | Purpose | Address | Who can deploy |
| --- | --- | --- | --- |
| Development | | | |
| Staging | | | |
| Production | | | |

## Automated build

> What runs on each change, and what must pass before merging.

## Deploy

> The exact steps for each app.

## Go live for the first time

> What a person has to provide and do, in order: accounts, domain, server or host, mail records, secrets, backups in a second place, an outside uptime check. Give exact commands and settings.

## Roll back

> The exact steps for each app. A mobile release cannot be recalled, so say how to stop a rollout or switch a feature off. Say what happens to the data: a database change must still work with the version before it.

## Secrets

> Where they are stored and who has access. Never write the values here.

## Done when

- [ ] Someone else could deploy using only this page
- [ ] The build that was tested in staging is the one that goes to production
- [ ] Rollback has been tried
