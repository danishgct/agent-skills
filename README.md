# Agent Skills

Agent skills for Claude Code and Codex that help you take a product from idea to shipped.

## Skills

| Skill | What it does |
|---|---|
| [idea-prod](idea-prod/SKILL.md) | Takes a product from idea to production in 12 steps: creates the project's folders and documents, then guides you through each step |

## Install a skill

Clone this repo, then copy the skill's folder to where your agent looks for skills. From the root of the clone:

```
# Claude Code
mkdir -p ~/.claude/skills && cp -R idea-prod ~/.claude/skills/

# Codex
mkdir -p ~/.agents/skills && cp -R idea-prod ~/.agents/skills/
```

Then ask for it in your own words, such as "Use idea-prod to start a new product".

## Change idea-prod

- `idea-prod/templates/`: the wording and prompts in each generated file. Each has the same path as in the generated project. The script fills in `{{project}}`, `{{feature}}`, `{{app}}` and `{{status_table}}`.
- `idea-prod/FOLDER_STRUCTURE.md`: which files exist, and which are core (●) or optional (○). The script reads this tree.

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
