# Launch checklist

The go or no-go list. Copy the checks for each release. Used in step 11. Tick what happened on the real servers. If something only passed in a rehearsal, write "rehearsed" and leave it open.

## Quality

- [ ] Critical flows pass on every platform in this release
- [ ] Known issues are accepted in TEST_PLAN
- [ ] Accessibility and performance checks pass
- [ ] The design review in SCREENS has no open serious problem

## Beta

- [ ] Internal test finished
- [ ] Closed beta finished and serious feedback resolved
- [ ] Google Play: the 12 testers for 14 days rule is met, if it applies to the account

## Operations

- [ ] Monitoring and alerts work
- [ ] Backups can be restored
- [ ] Expected traffic has been tested
- [ ] The product copes when an outside service fails
- [ ] Rollback has been tried

## Security and privacy

- [ ] Every open threat has a response
- [ ] PRIVACY is current and the privacy policy is published
- [ ] Users can delete their account, if accounts exist

## Release

- [ ] CHANGELOG is updated
- [ ] Store listings are ready, if this release includes iOS or Android
- [ ] The release goes to a small share of users first, where possible
- [ ] METRICS events arrive correctly

## Decision

> Go or no-go, who decided, and the date.

## Done when

- [ ] Every item is ticked, or waived with a reason
- [ ] A person has recorded the decision
