---
name: jprime-code-quality
description: Use when reviewing or cleaning up a diff for AI-generated code slop - unnecessary abstractions, duplicate functionality, dead code, unused dependencies, placeholder implementations, excessive boilerplate, meaningless comments, and suppressed type or lint errors. Use in Standard and Full review steps, or when asked to "deslop" or clean up code.
---

# Code quality

Find what the change made worse and fix it with the smallest edit. Adapted
from pstack's `deslop`, `no-comments`, and `thermo-nuclear-code-quality-review`
(MIT, Lauren Tan and Cursor), with guardrails that keep it from rewriting
working code.

## Scope

The diff under review: the caller's files, or the branch against its base
(`git diff $(git merge-base HEAD origin/<default>)` plus untracked files).
Judge code the change added or touched. Note pre-existing problems as
follow-up; do not fix them unasked.

## What to find

| Pattern | Signs |
|---|---|
| Unnecessary abstraction | A wrapper, interface, factory, or helper with one caller that adds a layer without hiding complexity; config or options nobody sets |
| Duplicate functionality | A new helper that repeats an existing utility in the codebase; copy-pasted branches |
| Dead code | Unreachable branches, unused functions, parameters, exports, flags, and commented-out code |
| Unused dependencies | New packages or imports nothing uses; a dependency added for one trivial function |
| Placeholder implementations | `TODO` bodies, stubbed returns, fake data, `pass`, `throw new Error("not implemented")` on a live path, tests that assert nothing |
| Excessive boilerplate | Defensive checks and `try`/`catch` on trusted internal paths, logging that restates the code, redundant type conversions |
| Meaningless comments | Narration of what the next line does, banners, change logs in comments, comments that contradict the code |
| Type and lint escapes | Casts to `any`, `@ts-ignore`, `eslint-disable`, `# type: ignore`, `noqa` used to silence a real error |
| Spaghetti growth | New one-off conditionals in unrelated flows, boolean mode flags, a file pushed past about 1000 lines without a reason |

Ask of each change: is there a simpler shape that deletes this branch,
layer, or helper entirely? Prefer deleting complexity over moving it.

## What to keep

Do not remove something only because it looks verbose. Keep:

- validation, error handling, and guards at system boundaries (user
  input, network, files, external APIs, config);
- comments that explain *why*: a constraint, a vendor or protocol quirk,
  a security or concurrency invariant, a link to an issue or RFC;
- doc comments that define a public API contract, and license headers;
- abstractions with several real callers or a real seam (testing,
  platform, plugin boundary);
- suppressions whose rule is wrong for this line, with the reason stated.

When unsure whether a comment or guard protects something, trace the
symbol or the call before deciding. If it is still unclear, keep it and
report it as a question.

## How to fix

1. List findings first: `file:line pattern - why it is slop - smallest fix`.
2. Fix only accepted findings, keeping behavior unchanged unless the
   finding is a clear bug. Prefer deletion, then inlining, then reuse of
   the existing helper, then the right type, over new structure.
3. A finding that needs a structural change goes through `jprime-architect`
   first and becomes its own task.
4. Run the tests, type checker, and linter after the edits and read the
   results (`jprime-verification-before-completion`).
5. Report in 1-3 sentences: what was removed, what was kept and why, and
   follow-ups outside scope.

As a reviewer for another agent, return findings only, in the
`jprime-independent-review` reply format, and edit nothing.
