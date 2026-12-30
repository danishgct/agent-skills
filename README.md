# Agent Skills

A collection of reusable skills for **Claude Code and Codex**, designed to guide AI-assisted product development and software engineering across web, mobile, backend, and other software projects.

The goal is to turn repeatable engineering practices into practical agent workflows: from validating an idea and designing a product to implementation, testing, release, and continuous improvement. Skills define clear instructions, reusable artifacts, and checkpoints so agents can work consistently while people retain control of important decisions.

## Available skills

| Skill | Category | What it does |
|---|---|---|
| [idea-validation](idea-validation/SKILL.md) | Product discovery | Independently challenges an unvalidated idea with market research, financial stress tests, legal/regulatory and platform-policy checks. Three evidence-backed gates, adversarial review and human checkpoints produce GO, HOLD, PIVOT or NO-GO. |
| [idea-prod](idea-prod/SKILL.md) | Product development | Guides a product from idea to production in 12 steps: ideation, validation, PRD, MVP, UX, UI, prototype, architecture, development, testing, launch, and iteration. Scaffolds documents and folders for web, iOS, Android, or API-first projects, with approval gates. |
| [elegant-rebuild](elegant-rebuild/SKILL.md) | Software engineering | Rebuilds a working but clumsy implementation with a simpler design, preserving behavior with tests and saving the original implementation on a local branch. Not tied to a specific platform or language. |

## Getting started

Clone the repository:

```bash
git clone https://github.com/danishgct/agent-skills.git
cd agent-skills
```

Copy the skill you want to the location where your coding agent discovers skills. For example:

```bash
# Claude Code
mkdir -p ~/.claude/skills && cp -R idea-prod ~/.claude/skills/

# Codex
mkdir -p ~/.agents/skills && cp -R idea-prod ~/.agents/skills/
```

Replace `idea-prod` with the name of another available skill to install it instead. Start your coding agent and ask for the skill in your own words:

- **idea-validation:** "Act as my devil's advocate and validate this product idea before I invest in development." 
- **idea-prod:** "Use idea-prod to start a new product."
- **elegant-rebuild:** "Knowing everything you know now, scrap this and implement the elegant solution."

**idea-validation** and **idea-prod** are independent: use validation to interrogate an uncertain idea, or use idea-prod when you already have a clear direction. Neither requires the other. See [idea-validation evals](idea-validation/evals/README.md) to test the validation workflow in both agents.

## Scope and future skills

The collection is not limited to mobile development. Contributions are welcome for product planning, UX/UI design, architecture, web and backend engineering, mobile and desktop development, testing, release automation, and agent-assisted workflows.

The following platform-specific mobile skills remain planned; they have **not** been published yet.

| Stack | Platforms |
|---|---|
| Swift & SwiftUI | iOS |
| Kotlin & Jetpack Compose | Android |
| Flutter | iOS, Android |
| Expo React Native | iOS, Android |
| Kotlin Multiplatform | iOS, Android |

## Maintain idea-prod

- `idea-prod/templates/`: the wording and prompts in each generated file. Each has the same path as in the generated project. The script fills in `{{project}}`, `{{feature}}`, `{{app}}` and `{{status_table}}`.
- `idea-prod/FOLDER_STRUCTURE.md`: which files exist, and which are core (●) or optional (○). The script reads this tree.
- `idea-prod/references/`: how to research, design and review an interface, and how to release. The agent reads these only for the steps that need them.
- `idea-prod/scripts/capture.mjs`: screenshots of a web app for the design review. It needs Node.js and Playwright in the project.

After a change, run `python3 idea-prod/scripts/test_scaffold.py`.

`idea-prod/evals/` holds test cases for the skill as a whole: one product idea started from web, iOS, Android and the API, plus two that check that it asks before it starts and stops for approval. Each case has a prompt and a list of checks. With Claude Code you can run them from `idea-prod/` with `claude plugin eval . --allow-tools Write,Edit,Bash`, which uses your account and takes a while.

## What is a skill?

A skill is a folder containing a `SKILL.md` file: a name and description that tell the agent when to use it, followed by the instructions to follow. It can also include supporting scripts, templates, evaluations, and reference files.

## Contributing

To propose a skill, copy the template in [PROPOSED_SKILLS.md](PROPOSED_SKILLS.md), fill it in, and open a pull request. Focus on a repeatable problem, clear activation criteria, practical steps, and a way to verify the result.
