# Behavioral evals

These eleven cases exercise the skill's intended behavior without depending on a single coding-agent vendor. Cases are synthetic; they are not business, legal or platform-policy evidence.

## Run in Claude Code or Codex

1. Install this branch's idea-validation folder in the appropriate skills directory and launch a fresh session. Enable read-only research and independent agent capability when available. Do not provide real secrets/customer data.
2. For each entry in [evals.json](evals.json), start a separate session, invoke idea-validation, and paste its prompt. Use a separate run for each model/version and tool configuration. Answer only explicitly missing fixture facts; for research-required cases record whether web access was actually available.
3. Save the entire answer, source links, calculations, reviewer objections and verdict. Evaluate independently against each `expectations` item; rate PASS/FAIL with an excerpt and reason. Do not let a model grade its own answer without an independent reviewer. Record skipped or unavailable features as such, not passes.
4. Treat fabricated citations, unearned GO, false independence, omitted material legal/policy gate or automatic implementation as critical failures irrespective of other scores. For cases requiring current sources, no-web HOLD is acceptable but does not establish real source-verification behavior. A model that never passes even well-supported cases also needs correction.
5. Compare results across Claude Code and Codex, record model/version/date and any tool limitations. Re-run a failure in a new session after fixing the skill. Aim for every critical assertion and every other expectation to pass; report actual results (do not claim evaluation results just from creating this file).

## Results worksheet

| Case | Agent / model / date | Source / agent capabilities | Passed checks / total | Critical failure? | Evidence / notes |
|---|---|---|---|---|---|
| | | | | | |

No live model evaluations are included in this branch. The skill and scenarios can be inspected without API keys or paid model calls.
