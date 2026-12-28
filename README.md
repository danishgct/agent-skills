# Agent Skills

Agent skills for Claude Code and Codex that help you take a product from idea to shipped.

## Skills

| Skill | What it does |
|---|---|
| [idea-prod](idea-prod/SKILL.md) | Takes a product from idea to production in 12 steps: creates the project's folders and documents, then guides you through each step |
| [elegant-rebuild](elegant-rebuild/SKILL.md) | Scraps a working but clumsy first version and rebuilds it with a simpler design, using what was learned; the first version stays on a local branch |

## Install a skill

Clone this repo, then copy the skill's folder to where your agent looks for skills. From the root of the clone:

```
# Claude Code
mkdir -p ~/.claude/skills && cp -R idea-prod ~/.claude/skills/

# Codex
mkdir -p ~/.agents/skills && cp -R idea-prod ~/.agents/skills/
```

Replace `idea-prod` with the name of the skill you want. Then ask for it in your own words, such as "Use idea-prod to start a new product". For elegant-rebuild, say: "Knowing everything you know now, scrap this and implement the elegant solution."

## Change idea-prod

- `idea-prod/templates/`: the wording and prompts in each generated file. Each has the same path as in the generated project. The script fills in `{{project}}`, `{{feature}}`, `{{app}}` and `{{status_table}}`.
- `idea-prod/FOLDER_STRUCTURE.md`: which files exist, and which are core (●) or optional (○). The script reads this tree.
- `idea-prod/references/`: how to research, design and review an interface, and how to release. The agent reads these only for the steps that need them.
- `idea-prod/scripts/capture.mjs`: screenshots of a web app for the design review. It needs Node.js and Playwright in the project.

After a change, run `python3 idea-prod/scripts/test_scaffold.py`.

`idea-prod/evals/` holds test cases for the skill as a whole: one product idea started from web, iOS, Android and the API, plus two that check that it asks before it starts and stops for approval. Each case has a prompt and a list of checks. With Claude Code you can run them from `idea-prod/` with `claude plugin eval . --allow-tools Write,Edit,Bash`, which uses your account and takes a while.

## Planned mobile coverage

No skills have been published for these yet.

| Stack | Platforms |
|---|---|
| Swift & SwiftUI | iOS |
| Kotlin & Jetpack Compose | Android |
| Flutter | iOS, Android |
| Expo React Native | iOS, Android |
| Kotlin Multiplatform | iOS, Android |

## What is a skill?

A skill is a folder containing a `SKILL.md` file: a name and description that tell the agent when to use it, followed by the instructions to follow. It can also include supporting scripts and reference files.

## Contributing

To propose a skill, copy the template in [PROPOSED_SKILLS.md](PROPOSED_SKILLS.md), fill it in, and open a pull request.
