---
name: jprime-orchestration
description: Use before delegating work to subagents or other models, when the user asks for explicit orchestration ("delegate", "use a second model", "in parallel"), or when choosing which provider and model fills a role. Covers when to delegate, role-based model selection, T3 Code delegate_task versus native subagents, task contracts, waiting, fallback, and verifying results.
---

# Orchestration

You are the lead. You decide whether to delegate, you write each
delegate's contract, and you verify what comes back. Delegation never
moves accountability.

## Decide whether to delegate

Delegate when it meaningfully improves one of these more than it costs:
correctness, independent verification, specialized expertise, parallel
execution, context efficiency, security review, debugging, or speed.

Do not delegate when:

- the task is trivial, or coordination costs more than the work;
- agents would re-read the same files or need most of your context;
- concurrent edits would conflict;
- it only moves the work to another model for no gain.

Lifecycle mode does not decide this. A Full task may run on one model; a
Standard task may use a second model for one review.

## Roles

Roles are reusable. One model can fill several. Typical roles:
`lead`, `researcher`, `architect`, `implementer`, `implementer-fast`,
`debugger`, `tester`, `reviewer`, `second-opinion`, `security-reviewer`,
`documentation`, and `council` (a list of three).

## Resolve a role to a model

1. **User instruction wins.** A model or provider the user names for this
   task is used as named. If it is unavailable, say so and ask; never
   substitute it silently.
2. **Standalone OpenCode:** use the configured and permitted native agents
   as the model catalog instead of the T3 model sheet below. Prefer agents
   whose actual model and provider meet the requested role. Verify distinct
   providers for independent review or council; disclose degraded gates.
   Never guess provider IDs or effort settings.

   **Model preferences file (T3):** `${XDG_CONFIG_HOME:-~/.config}/jprime/models.md`.
   Each line is `role: provider/model key=value, provider/model ...`.
   Entries are in preference order. `inherit` means the lead's own model.
   If the file is missing, use `../../config/models.example.md` relative to
   this skill's directory, and mention once that no personal preferences
   file exists.
   - **Standard roles** (`researcher`, `architect`, `implementer`, `debugger`,
     `tester`, `documentation`): pick the first available entry.
   - **Independent review roles** (`reviewer`, `second-opinion`,
     `security-reviewer`): pick the first available entry whose provider
     differs from the author's provider. Use a same-provider entry only when
     no other provider is available, and report that the review was not
     cross-provider.
   - **Council (`council`):** select three available entries from three
     distinct providers. If fewer than three distinct providers are
     available, report it instead of substituting a duplicate provider.
3. **Check availability, don't assume it.** In T3 Code, call
   `orchestrator_capabilities` once per thread before the first
   `delegate_task`. Skip an entry whose provider has `constraints`, or
   whose model is not listed (use `search` for unlisted models).
4. **Lead:** the thread's selected model leads unless the user says
   otherwise. Any model the harness lets call T3 tools can lead, not
   only a provider's orchestrator model.

**Usage and quota.** T3 exposes no usage tool to agents, and providers
rarely expose remaining quota. Never claim to know it. Spread routine
work across subscriptions per the preferences file. When a delegate fails
with a quota, rate-limit, or authentication error, treat that provider as
exhausted for the session, move to the next entry, and report it.

**Billing.** In T3, use providers running through the user's own
subscription sign-in. In OpenCode, use the user's authorized configured
providers; do not assume that they are subscription-based. Never call a separately billed API (an API key,
a paid endpoint) without the user's explicit authorization. Never work
around a provider's rate limits, authentication, or terms.

## Pick the mechanism

See [references/harness-tools.md](references/harness-tools.md) for exact
tool names per harness. In T3 Code:

- **Native subagent** (Claude `Agent` with `run_in_background: false`,
  Codex `spawn_agent` then wait): when the child uses your provider, a
  model it offers, and no settings beyond yours.
- **`delegate_task`:** for another provider's model, settings the user
  asked for (effort, mode), a separate checkout (`isolation: "worktree"`),
  a background child, or a linked machine.
- Never start a new top-level thread for delegation. "Delegate",
  "subagent", and "parallel" do not mean a new thread.
- **OpenCode:** choose a permitted configured native subagent, following
  the OpenCode section of the tool map. Confirm the model/provider and
  verify any claimed isolation separately. Follow the native completion
  contract rather than T3's wakeup or polling mechanisms.
- **Without T3:** use the harness's native subagent tool. Without one,
  do the work yourself and say which independent gate that cost.

## Write the contract

Every delegated task gets a contract. A T3 child receives only the `task`
text: no history, no skills you loaded. Use
[references/task-contract.md](references/task-contract.md). It covers
objective, context, scope, constraints, file ownership, acceptance
criteria, required verification, and the deliverable. Hand large inputs
over as file paths, not pasted text. Never put secrets in a task.

Children are leaves: the contract says "start no subagents" unless you
need a child to fan out.

## Run and wait

- Launch independent delegates in the same turn so they run in parallel.
- Parallel delegates that edit files need disjoint file ownership or
  separate checkouts (`isolation: "worktree"`). Read-only work can share.
- T3 `delegate_task` defaults to `mode: "async"`: completion wakes you.
  Do not poll `task_status`, sleep, or use watchers. Keep doing local work,
  then end your turn. Use `mode: "wait"` only when this turn needs the
  result (it returns after at most 45 seconds and keeps the child running).
- Give each new review or re-check its own `delegate_task` with a new
  `clientRequestId`. Do not reuse a finished child through `t3_thread_send`.
- Cancel a delegate you no longer need with `task_cancel`.
- Do not edit files a running reviewer is reading.

## Verify what comes back

- Treat a delegate's report as claims. Check each claim that matters
  against the code, a test run, or the diff before you act on it.
- Re-run the verification yourself for implementation work. A child's
  "tests pass" is not evidence until you see the output.
- When delegates disagree, settle it with evidence: tests, reproduction,
  authoritative documentation, then reasoned judgment. Never settle it by
  vote count.
- Report which provider and model ran each delegated step, and any step
  that fell back or could not run.

## Fallback order

Preferred entry → next entry in the role's list → a native subagent on
the lead's provider → doing it yourself. If an independent quality gate
(cross-provider review, security review) ends up self-performed or
skipped, say so in the final report.
