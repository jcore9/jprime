# Review briefs

A T3 child gets no history. The brief is everything. Keep it short and
hand big inputs over as paths.

## Code review (round 1)

```
Review only. Do not edit files, commit, push, comment on pull requests,
or start subagents.

Repo: <absolute path>   Base: <sha>   Paths: <paths or "all">
Intent: <1-2 sentences>   Out of scope: <what not to judge>
Spec or plan: <path, or "none">
Checks already run: <command -> result>. Do not re-run them.
See: git diff <base> [-- <paths>]; git status --short (read untracked files).

Read the surrounding code, not only the diff. Find bugs, broken callers,
mismatches with the intent or spec, missing tests for changed behavior,
and code, guards, or tests the intent does not need. Skip style unless it
hides a bug.

<focus line for this review kind, below>

Severity: blocker = the intended case is wrong; should = a real bug
callers will hit, within the intent; nit = everything else.

Reply:
VERDICT: APPROVE or CHANGES
SCORE: <n>/10   (council only)
S1 [blocker|should|nit] <file>:<line> <claim>. Fix: <suggestion>
(stable ids; at most 200 words outside the findings list)
```

## Focus lines by review kind

- **Spec compliance:** "Check every requirement in the spec against the
  code. List each requirement that is missing, partial, or contradicted,
  with file:line. Do not suggest features the spec does not ask for."
- **Code quality:** "Apply the rubric in <path to jprime-code-quality
  SKILL.md>. Flag only what the change introduced or made worse."
- **Architecture:** "Judge the design in <path>: ownership of state,
  boundaries, failure modes, reversibility, and simpler alternatives. Name
  the one change that would most reduce risk."
- **Security:** "Trace untrusted input from each entry point the change
  touches. Check authentication, authorization, secret handling,
  injection, path traversal, deserialization, and data exposure. Name the
  concrete exploit path for each finding."
- **Adversarial:** "Assume this ships today. Describe the three most
  likely ways it fails in production (inputs, timing, scale, partial
  failure), each with the code that causes it."
- **Debugging hypotheses:** "Symptom: <...>. Reproduce: <...>. Ruled out:
  <...>. Give up to three hypotheses ranked by likelihood, each with the
  evidence for it and the cheapest experiment that would confirm or
  refute it. Do not write a fix."

## Later rounds

```
Same rules and repo as round 1. Base: <sha>.
Ledger: S1 fixed: <evidence> | S2 disagree: <evidence> | S3 declined: <reason>
Changed since last round: git diff <last-round-sha> (or the listed paths).
Check open ids and changed code only. Mark each old id `resolved` or
`still open: <reason>`. Same reply format.
```
