---
name: jprime-independent-review
description: Use for a review by a different model than the author - spec compliance, code quality, architecture, security, adversarial review, or independent debugging hypotheses - in Full mode, for risky Standard changes, or when the user asks for "a second opinion", "cross-model review", or "council". Covers the bounded review loop and the three-model council.
---

# Independent review

A second model catches what the author's model is blind to. The value is
independence, so the reviewer should come from a different provider than
the author whenever one is available. This skill adapts tstack's
`sol-loop` and `council` (MIT, Theo Browne) to any provider.

## Pick the review

| Review | Use when | Reviewers |
|---|---|---|
| Spec compliance | Full mode, after implementation; any change with a written spec | 1 |
| Code quality | Full mode; large or structural Standard diffs | 1 (rubric: `jprime-code-quality`) |
| Architecture | A design that is costly to reverse, before implementation | 1, or council when consequential |
| Security | Auth, permissions, secrets, input parsing at trust boundaries, crypto, sandboxing, data exposure | 1 on the `security-reviewer` role |
| Adversarial | High-risk changes: "how would this break in production?" | 1 |
| Debugging hypotheses | A bug that survived two fix attempts, or an intermittent failure | 1-2, asked for hypotheses with evidence, not fixes |
| Council | Consequential decisions, difficult problems, high-risk changes, or an explicit request | 3, one per provider |

Never run a council for ordinary implementation work. One independent
reviewer is the default.

## Before review

- Fix known issues and run the covering checks first. Do not send code you
  know is broken. Note missing or failing checks in the brief.
- Scope it: `git status --short`, find the base (`git merge-base HEAD
  origin/<default>`, or the base the user names, or `HEAD` for uncommitted
  changes). Do not stash, discard, or include unrelated changes.
- Resolve the reviewer through `jprime-orchestration` (role `reviewer`,
  `security-reviewer`, `second-opinion`, or `council`). Record the provider,
  model, and effort you requested and the actual executed model when reported. For OpenCode, disclose when
  only the configured model is known.
- If no reviewer from another provider is reachable, use a fresh native
  subagent on your provider, and report that the review was not
  cross-provider. If none at all, self-review against the same brief and
  say so. Never substitute a model the user named.

## The review loop

Write the brief from [references/review-brief.md](references/review-brief.md).
Run each round through the mechanism resolved by `jprime-orchestration`:

- **Cross-provider (default in T3 Code):** start each round as a new
  `delegate_task` (`role: "review"`, `mode: "async"`, new `clientRequestId`).
- **OpenCode:** use a fresh configured native subagent for each round.
  Claim cross-provider review only if the distinct provider is confirmed.
- **Same-provider fallback (only one provider available):**
  dispatch a fresh native subagent for each round and report that the review
  was not cross-provider.
- **No subagent mechanism:** perform a structured self-review against the
  same brief and report that the independent review gate could not run.

Do not edit files the reviewer is reading while it runs. Timeout, error, or
no reply is not approval.

**Budget:** 3 rounds. Extend to 5 only for security, permissions, data
loss, or concurrency findings that stay open with evidence, or when the
user asks. Stop early when a round returns only nits.

**Answer each finding yourself.** The reviewer's severity is advice.

- **Agree:** make the smallest fix. Prefer deleting or narrowing over a new
  lock, cache, helper, or option. Add one focused test that fails without
  the fix when the behavior warrants it.
- **Disagree:** reply with evidence (file:line, a test, real output).
- **Out of scope or nit:** decline in one line and list it as follow-up.

Keep a ledger: id, severity, outcome (`fixed`, `disagree`, `declined`),
evidence. After fixes, re-run the checks and `git diff --shortstat <base>`.
If review grew the diff, cut first. Do not agree just to end the loop.

**Next round** only when budget remains and a blocker or should is open,
or behavior code changed after the last approval. Send the brief, the
ledger, and the change since last round; ask for open ids and changed
code only.

**Stop:** approved on the current diff with nothing open and no concern
of your own, or stuck (an item disputed after two replies), or budget
spent. For a stuck item, show both sides in 2-3 lines each; the user
decides. Budget end is not approval.

## Council

Three delegates, one strong model from each of three providers, at high
effort, from the `council` role (or the members the user names). Launch
all three in the same turn. If you cannot reach three providers, report it
instead of substituting.

- Keep council work read-only.
- Do not wait idle: check each result against the code as it arrives.
- For code review, ask each for a score out of 10. Record `no score` when
  none is given; never invent one.
- Summarize useful findings, disagreements, and recommended next steps.
  Resolve disagreements with evidence: tests, reproduction,
  authoritative documentation, then your own reasoned judgment. A
  majority is not evidence.
- One re-review round after material fixes, at most two in total unless
  the user asks for more. Fight scope creep.

## After review

- Report: review kind, rounds, provider and model per reviewer, findings
  fixed and declined with reasons, diff size before and after, and any
  gate that was not cross-provider or did not run.
- Agreement between models is not authorization. Never commit, push, or
  merge because the reviewers approved; those still need the user.
- If the work lands in a pull request the user authorized, put a short
  review summary (and council scores) in the PR description, not a comment.
