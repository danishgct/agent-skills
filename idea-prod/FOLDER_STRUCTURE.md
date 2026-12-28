# Recommended folder structure

A reusable template for taking a product from idea to iteration on web, iOS and Android.

- ● core: every project gets it
- ○ optional: create it only when the condition beside it applies

```
project/
├── README.md                    ● what this is, how to run it
├── AGENTS.md                    ● shared instructions, read by Codex
├── CLAUDE.md                    ● for Claude Code, one line: @AGENTS.md
├── .gitignore                   ● build output, local data and secrets to keep out of git
├── CHANGELOG.md                 ● what changed in each release
├── SECURITY.md                  ○ public repo: how to report a vulnerability
├── .github/                     ○ team: code owners, pull request template
│
├── docs/
│   ├── README.md                ● index: current step, status of each document
│   ├── 01-discovery/
│   │   ├── PRODUCT_VISION.md    ● problem, audience, intended outcome
│   │   ├── USER_RESEARCH.md     ● interview findings and personas
│   │   ├── MARKET_RESEARCH.md   ● market and competitors
│   │   ├── ASSUMPTIONS.md       ● ranked assumptions and test for each
│   │   └── VALIDATION_REPORT.md ● results; go, refine or stop
│   ├── 02-product/
│   │   ├── PRD.md               ● goals, user stories, out of scope
│   │   ├── MVP_SCOPE.md         ● first release, and which platform leads
│   │   ├── METRICS.md           ● success measures and events to track
│   │   └── PRODUCT_ROADMAP.md   ● order of web, iOS and Android releases
│   ├── 03-design/
│   │   ├── UX_RESEARCH.md       ● how others solve it, guidance, design decisions
│   │   ├── USER_FLOWS.md        ● sitemap and steps for each key task
│   │   ├── SCREENS.md           ● screens, states, platform differences
│   │   ├── DESIGN_SYSTEM.md     ● colours, type, components, rules
│   │   └── USABILITY_REPORT.md  ● prototype link, test tasks, findings
│   ├── 04-engineering/
│   │   ├── ARCHITECTURE.md      ● components, data flow, deployment
│   │   ├── adr/                 ● one file per significant decision
│   │   ├── DATA_MODEL.md        ○ product stores data
│   │   ├── openapi.yaml         ○ has a backend: one contract for all apps
│   │   └── THREAT_MODEL.md      ○ accounts, payments or personal data
│   ├── 05-quality/
│   │   └── TEST_PLAN.md         ● what is tested, per level and platform
│   ├── 06-release/
│   │   ├── DEPLOYMENT.md        ● environments, deploy, roll back
│   │   ├── LAUNCH_CHECKLIST.md  ● QA sign-off, beta stages, go/no-go
│   │   ├── PRIVACY.md           ● data collected, why, how to delete it
│   │   ├── STORE_LISTING.md     ○ iOS or Android: store text and assets
│   │   └── RUNBOOK.md           ○ someone must respond to outages
│   └── 07-iteration/
│       ├── ITERATION_LOG.md     ● feedback, metrics, decisions
│       └── incidents/           ○ one file per serious incident
│
├── specs/                       ● one folder per feature
│   └── 001-feature-name/
│       ├── spec.md              what it does and acceptance criteria
│       ├── plan.md              technical approach
│       └── tasks.md             ordered build steps
│
├── apps/                        start with one, add the rest later
│   ├── web/
│   ├── ios/
│   ├── android/
│   └── api/                     the backend (each app has its own AGENTS.md and CLAUDE.md); can come first, before any app
├── packages/                    ○ code shared between apps
├── infrastructure/              ○ how it is deployed: containers, settings, scripts
└── tests/
    └── e2e/                     tests that span several apps
```
