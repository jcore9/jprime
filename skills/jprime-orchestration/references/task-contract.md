# Task contract

Fill in every section. Delete a section only when it truly does not
apply. Keep the whole contract short: a child needs its task, the
interfaces it touches, and the constraints, nothing else.

```
You are the <role> for one task. You get no conversation history; this
contract is everything. Do the work yourself and start no subagents.

## Objective
<one or two sentences: the outcome, not the steps>

## Context
<repo path, branch or base SHA, what exists today, why this matters>
<paths to read first: spec, plan, brief, review package>

## Scope
In scope: <files, modules, behaviors>
Out of scope: <what not to touch or redesign>

## File ownership
You may edit: <exact paths or globs> | Read-only: <everything else>
<or: "Read-only. Do not edit, commit, push, or comment.">

## Constraints
<project rules, versions, style, "no new dependencies", "no commits">

## Acceptance criteria
- <observable result 1>
- <observable result 2>

## Required verification
Run: <exact commands>. Report the command and the last lines of output.

## Deliverable
<format: e.g. "VERDICT: APPROVE|CHANGES, then findings as
`S1 [blocker|should|nit] file:line claim. Fix: ...`", or
"status DONE|DONE_WITH_CONCERNS|BLOCKED|NEEDS_CONTEXT, files changed,
test command and result, open concerns">
Write long output to <report path> and return a summary of at most 200 words.
```

## Role add-ons

- **Reviewer:** add "Review only. Do not edit files, commit, push, or
  comment on pull requests." State what was already verified so the
  reviewer does not re-run it. Never tell a reviewer what not to flag.
- **Researcher:** add the exact questions, and "Cite file:line or URL for
  every claim. Mark anything you inferred."
- **Implementer:** add the test-first expectation and the commit rule
  ("do not commit" unless the user authorized commits).
- **Debugger:** add the symptom, how to reproduce it, and what has been
  ruled out. Ask for hypotheses with evidence, not a fix, when you want
  an independent opinion.
