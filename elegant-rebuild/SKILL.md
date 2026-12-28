---
name: elegant-rebuild
description: Throws away a working but clumsy first implementation and rebuilds it properly, using what was learned while writing it. Use when the user says "knowing everything you know now, scrap this and implement the elegant solution", or asks to scrap, redo or start over on code that was just written because it feels hacky, patched or overcomplicated. Not for tidying code that should keep its design, or for fixing a single bug.
---

# Elegant rebuild

The first version taught you what the problem really is. Keep those lessons and the behaviour, and replace the design.

Elegant means that the code has fewer ideas in it: the right data shape makes special cases disappear, each rule lives in one place, and a new reader can predict where things are. It does not mean clever, more abstract or merely shorter.

## 1. Settle what "this" is

Take it to be the work just done in this conversation, or else the current branch's changes against its base. If neither points to one piece of work, ask. Leave everything else alone, including the user's own edits in the same files.

The request to scrap it is the go-ahead. Do not ask again, except in the cases under **Stop and ask**.

## 2. Write down what you know now

Before designing, list these in a few lines each, with evidence from the conversation, the code, its history or its tests:

- **The real problem**, in one sentence that does not mention the current code.
- **Must stay true**: behaviour, public interfaces, stored data, performance and platform limits that others rely on.
- **Surprises**: edge cases, failed attempts, library or platform quirks, and corrections the user made.
- **Where it hurts**: each patch, flag, duplicate or workaround, and the wrong early assumption that caused it.

If you did not write the first version or no longer have that conversation, get this from the diff, commit messages and tests, and say which points are inferred.

## 3. Save the first version

Run the tests and note the result, including failures that already exist. Then save everything, committed or not, on a local branch. This leaves the working files, the staged changes and the current branch as they are:

```
root=$(git rev-parse --show-toplevel)
index=$(mktemp -d)/index
GIT_INDEX_FILE=$index git -C "$root" read-tree HEAD
GIT_INDEX_FILE=$index git -C "$root" add -A
tree=$(GIT_INDEX_FILE=$index git -C "$root" write-tree)
commit=$(git -C "$root" commit-tree "$tree" -p HEAD -m "First version of <topic>, before the rebuild")
git -C "$root" branch first-version/<topic> "$commit"
git -C "$root" show --stat first-version/<topic>
```

Do not go on until the last command shows the branch. It holds every file git does not ignore, so do not push it. If the project has no git repository or no commits, copy its folder to a place outside it instead.

## 4. Pin the behaviour

The tests are what lets you delete the code safely. Where something under "Must stay true" or "Surprises" has no test, add one now that goes through the public interface, and see it pass on the first version. A test that only checks internals of the old design can go with it; say so in the report.

If something cannot be tested here, write down how you will check it by hand.

## 5. Design from the problem

Start from the one-sentence problem and the lessons, not from the old files.

1. Sketch at least two designs that differ in their central idea, such as the data shape or who owns the state. One must be the simplest thing that could work, including using what the codebase, platform or an existing dependency already offers.
2. Walk every surprise through each design. Prefer the one where most of them need no code of their own.
3. Follow the conventions of the codebase. Add no dependency, option or extension point that today's problem does not need.

Tell the user the choice in a few lines: the central idea, what disappears because of it, and what it costs. Then carry on.

If no design is clearly better, say so and stop. Name the small fixes that would help instead. A rewrite that only moves the mess is worse than none.

## 6. Scrap and rebuild

- Remove the first version's implementation, then write the new one from the design. Do not edit the old code into shape or paste blocks from it, because its assumptions come along.
- Edit out only what belongs to the first version. Do not use `git reset --hard`, `git clean` or `git checkout` on whole paths, which also delete the user's other work.
- Keep tests, data, and migrations that have already run anywhere. Change a stored format with a new migration.
- If you find yourself adding a special case or a flag, stop. Either the design is missing something, so fix the design, or the case is a real exception, so say why in a comment.

## 7. Prove it

1. Run the tests, type checks and linters the project has. Do not weaken a test to make it pass.
2. Read the first version once more, with `git diff first-version/<topic>`, only to look for behaviour you lost. New files that git does not track yet are missing from that diff, or shown as deleted, so read those directly. Each check in it that has no counterpart is either unnecessary for a reason you can state, or a bug in the new version.
3. Go through the list from step 2 item by item.
4. Search for leftovers: unused helpers, options, imports, dependencies, comments and documentation of the old design.
5. Compare honestly. If the new version is not simpler to explain, say so and offer to bring the first one back.

## 8. Report

Keep it short, in this order:

- The new central idea, and what it made unnecessary.
- What changed for callers or users. This should be nothing, unless they agreed to it.
- What you ran and its result, and what is untested.
- Where the first version is, and the commands to compare with it (`git diff first-version/<topic>`) and to delete it (`git branch -D first-version/<topic>`).

Commit, push or open a pull request only if the user asked for that.

## Stop and ask

Ask before going on, with your recommendation, when the better design would:

- change behaviour, a public interface or a stored format that others rely on
- delete or convert real data
- rewrite commits that are already shared
- reach well past the code the user meant
- settle a question about the product that the first version had guessed at

While you wait, do the parts that do not depend on the answer.
