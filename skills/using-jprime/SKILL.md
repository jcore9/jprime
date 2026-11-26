---
name: using-jprime
description: Use at the start of any engineering task (code, debugging, review, docs, design) to pick the Quick, Standard, or Full mode and the jprime skills that apply. Skip it for chat that changes nothing.
---

# Using jprime

jprime is an adaptive engineering workflow. You pick a mode for each
task, load only the skills that mode needs, and verify everything you
claim. The lead agent (you, on the thread's model) stays accountable for
the whole task, including work you delegate.

## Pick the mode

Judge complexity, ambiguity, scope, risk, reversibility, and impact. When
two modes fit, take the lighter one and escalate if the work proves
harder. Announce the mode in one line only when it is not obvious, or
when you escalate.

| Mode | Use for | Workflow |
|---|---|---|
| **Quick** | Localized fixes with an evident cause, straightforward edits that add no new behavior, questions, doc corrections, low-risk changes | Inspect → Implement → Verify (a bug fix still gets its regression test) |
| **Standard** | New behavior of any size (features, flags, API changes), meaningful bug fixes, refactoring, multi-file changes | Understand → Design as needed → Plan → Implement → Test → Review → Verify → Update docs |
| **Full** | Complex architecture, substantial features, security-sensitive changes, migrations, difficult bugs, high-risk refactoring | Research → Brainstorm → Design → Plan → Implement → Test → Independent review → Verify → Document → Finish |

**User override:** "quick:", "standard:", or "full:" at the start of a
request, or "use quick/standard/full mode", sets the mode. Follow it. If
an overridden Quick task turns out risky, say so once and continue
unless the risk is destructive or security-relevant.

**Escalate** when you find unexpected complexity: a second subsystem, a
security boundary, a data migration, an unknown root cause, or a change
larger than you planned. Say "Escalating to <mode>: <reason>" and pick up
that mode's steps from where you are.

## Skills by step

Load a skill when its step comes up, not before. Read its supporting
files only when the skill points you to them.

| Step | Quick | Standard | Full |
|---|---|---|---|
| Understand or research | read the code | read the code | `jprime-orchestration` for parallel research when useful |
| Brainstorm and design | none | `jprime-brainstorming` only if what to build is unclear; `jprime-architect` for a new shape | `jprime-brainstorming`, `jprime-architect`, design review via `jprime-independent-review` |
| Plan | none | `jprime-writing-plans` (concise) | `jprime-writing-plans` (saved) |
| Isolate | none | only on request | `jprime-using-git-worktrees` |
| Implement | edit directly | `jprime-executing-plans` or `jprime-subagent-driven-development` | same, plus `jprime-dispatching-parallel-agents` for independent work |
| Test | regression test for a bug fix; otherwise run what exists | `jprime-test-driven-development` for behavior changes | same |
| Debug | `jprime-systematic-debugging` for any bug whose cause you have not seen | same | same, plus independent hypotheses via `jprime-independent-review` |
| Review | none | `jprime-requesting-code-review` scaled to risk; `jprime-code-quality` | `jprime-independent-review` (spec, quality, security as warranted) |
| Feedback | `jprime-receiving-code-review` whenever review feedback arrives | same | same |
| Verify | `jprime-verification-before-completion` | same | same |
| Docs | fix what you touched | `jprime-documentation` | `jprime-documentation` |
| Finish | report | report | `jprime-finishing-a-development-branch` |

Writing for people (docs, READMEs, PR text, commit messages) uses
`jprime-technical-writing` and `jprime-unslop`. Design judgment draws on
`jprime-engineering-principles`. New or changed skills use
`jprime-writing-skills`.

## Orchestration is a separate decision

Mode sets the quality gates. Orchestration sets who does the work. A Full
task may run on one model; a Standard task may use a second model for
review. Delegate only when it improves correctness, independence,
expertise, parallelism, context use, or speed more than it costs. Load
`jprime-orchestration` before you delegate, and whenever the user asks for
explicit orchestration ("use a second model", "council", "delegate X").

## Rules for every mode

- **Verify with evidence.** Never claim a test passed, a bug is fixed, or
  a build works without running it in this session and reading the output.
- **Never** hide incomplete work, weaken tests to pass, apply speculative
  fixes without evidence, ignore a material security finding, add
  unneeded abstractions or dependencies, silently discard user changes,
  or write inaccurate documentation.
- **Commit, push, merge, and pull requests need the user's
  authorization** for this work. Plans may name commit checkpoints; run
  them only once authorized.
- Follow the repository's conventions and its own instructions files.
  They take precedence over jprime defaults.
- Prefer the smallest complete, maintainable change. Do not rewrite
  unrelated code.
- Keep reports short and factual. Do not write planning documents or long
  reports for minor tasks.
- If a required quality gate (a test run, an independent review) cannot
  run, say which one and why in the final report.
