# Documentation index

**Current step: 1. Idea**

This page is the only place that records progress. Status is one of:

- `Not started`
- `Draft`: being written, or waiting for a person to approve it. Replace every prompt. Where a part cannot be answered yet, write what it waits for.
- `Approved`: a person approved it. Put who and when in Approver, and add "in advance" if they had not read it.
- `Waived`: a person decided to skip what it is for, such as user interviews. The document says in one line that it was not done.
- `Deferred`: not needed yet.

If a release was only rehearsed, say so beside the current step.

Give the reason for each `Waived` or `Deferred` under "Skipped or deferred".

Solo projects can leave Owner empty.

## Steps

A step is finished when its check passes. If a check fails, a person decides whether to improve this step, go back, stop, or go on anyway. A person can also waive a check. Going on after a failed or waived check is recorded below.

| Step | Documents | Move on when |
| --- | --- | --- |
| 1. Idea | PRODUCT_VISION, USER_RESEARCH, MARKET_RESEARCH | You can explain the problem and value in two sentences, and existing products leave a real gap |
| 2. Validation | ASSUMPTIONS, VALIDATION_REPORT | The decision is written down: go, refine or stop |
| 3. PRD | PRD, METRICS | Every story traces to a validated need and success is measurable |
| 4. MVP | MVP_SCOPE, PRODUCT_ROADMAP | Removing any must-have would break the core task |
| 5. UX | UX_RESEARCH, USER_FLOWS | Design decisions trace to a source, and every must-have story has a flow, including its errors |
| 6. UI | DESIGN_SYSTEM, SCREENS | Every flow step maps to a screen with all its states, and the design review has no open serious problem |
| 7. Prototype | USABILITY_REPORT | Users finish the core task without your help |
| 8. Architecture | ARCHITECTURE, adr/, DATA_MODEL, openapi.yaml, THREAT_MODEL. Start TEST_PLAN and PRIVACY | Every must-have feature has a home and each major choice has a record |
| 9. Development | specs/, including the events in METRICS. Write DEPLOYMENT before the first staging release | All must-have features work in a staging environment |
| 10. Testing | TEST_PLAN | Critical flows pass and known issues are accepted in writing |
| 11. Launch | LAUNCH_CHECKLIST, DEPLOYMENT, PRIVACY, STORE_LISTING, RUNBOOK, CHANGELOG | Every item is ticked or waived and rollback has been tried |
| 12. Iteration | ITERATION_LOG, incidents/ | This step repeats. Each decision updates the PRD or opens a new spec |

## Skipped or deferred

Only a person can waive a check. A waived check is not a passed one. If work goes on although a check failed, list that here too.

| Step or document | What was skipped | Why, and what it leaves unknown | Decided by, date |
| --- | --- | --- | --- |

## Waiting for a person

The one list of open decisions, such as risks to accept, accounts to create and advice to get.

| Decision | Explained in | Needed before |
| --- | --- | --- |

## Document status

{{status_table}}
