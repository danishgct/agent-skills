# Documentation index

**Current step: 1. Idea**

This page is the only place that records progress. Status is `Not started`, `Draft` or `Approved`. Solo projects can leave Owner and Approver empty.

## Steps

A step is finished when its check passes. If a check fails, go back a step.

| Step | Documents | Move on when |
| --- | --- | --- |
| 1. Idea | PRODUCT_VISION, USER_RESEARCH, MARKET_RESEARCH | You can explain the problem and value in two sentences, and existing products leave a real gap |
| 2. Validation | ASSUMPTIONS, VALIDATION_REPORT | The decision is written down: go, refine or stop |
| 3. PRD | PRD, METRICS | Every story traces to a validated need and success is measurable |
| 4. MVP | MVP_SCOPE, PRODUCT_ROADMAP | Removing any must-have would break the core task |
| 5. UX | USER_FLOWS | Every must-have story has a flow, including its errors |
| 6. UI | DESIGN_SYSTEM, SCREENS | Every flow step maps to a screen with all its states |
| 7. Prototype | USABILITY_REPORT | Users finish the core task without your help |
| 8. Architecture | ARCHITECTURE, adr/, DATA_MODEL, openapi.yaml, THREAT_MODEL | Every must-have feature has a home and each major choice has a record |
| 9. Development | specs/ | All must-have features work in a staging environment |
| 10. Testing | TEST_PLAN | Critical flows pass and known issues are accepted in writing |
| 11. Launch | LAUNCH_CHECKLIST, DEPLOYMENT, PRIVACY, STORE_LISTING, RUNBOOK, CHANGELOG | Every item is ticked or waived and rollback has been tried |
| 12. Iteration | ITERATION_LOG, incidents/ | This step repeats. Each decision updates the PRD or opens a new spec |

## Document status

{{status_table}}
