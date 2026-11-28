# jprime architecture

This document explains how jprime organizes skills, routes tasks across execution modes, delegates through T3 Code, and installs across providers from one canonical repository.

## Repository layout

```text
config/
	models.example.md        Role-to-provider/model preference template
docs/
	architecture.md          This document
rules/
	bootstrap.md             1,004-byte global rules block
skills/
	using-jprime/            Adaptive mode and skill router
	jprime-*/                21 domain, lifecycle, orchestration, and writing skills
tests/
	test_installer.py        Isolated-HOME tests for install, update, doctor, validate, restore, pstack
	behavioral/
		scenarios.json       16 routing scenarios (discovery through compaction resume)
		results/             Timestamped evaluation logs
tools/
	jprime                   CLI for validate, install, update, doctor, uninstall, restore, pstack
	eval-routing             Live sandbox runner for behavioral routing checks
```

All skills follow the Agent Skills specification (`skills/<name>/SKILL.md` with lowercase hyphenated `name` matching the directory and `description` up to 1,024 characters). Unique `jprime-` prefixes prevent name collisions with upstream Superpowers, pstack, or built-in provider skills.

## Upstream skill selection matrix

### From Superpowers (`obra/superpowers` at `22f0b463`)

| Upstream skill | Decision | jprime equivalent and adaptations |
|---|---|---|
| `using-superpowers` | Replaced | `rules/bootstrap.md` plus `using-jprime`. Replaces mandatory 1%-chance activation with Quick, Standard, and Full routing. |
| `brainstorming` | Adapted | `jprime-brainstorming`. Required in Full mode and when Standard requirements are unclear; skipped in Quick. Spec path changed to `docs/jprime/specs/`. Visual companion server omitted in favor of T3 Code's native `html_preview` and `html_render` or text sketches. |
| `writing-plans` | Adapted | `jprime-writing-plans`. Adds mode sizing (none in Quick, concise in Standard, saved to `docs/jprime/plans/` in Full) and commit authorization guardrails. |
| `executing-plans` | Adapted | `jprime-executing-plans`. Preserves workspace ledger recovery (`progress.md`) for compaction safety under `.jprime/sdd/`; respects commit authorization. |
| `subagent-driven-development` | Adapted | `jprime-subagent-driven-development`. Preserves task briefs, per-task reviews, bounded fix loop, and final branch review; maps dispatch to `jprime-orchestration` and `.jprime/sdd/`. |
| `dispatching-parallel-agents` | Adapted | `jprime-dispatching-parallel-agents`. Routes same-provider work to native subagents and cross-provider or worktree work to T3 `delegate_task`. |
| `test-driven-development` | Adapted | `jprime-test-driven-development`. Preserves RED-GREEN-REFACTOR discipline and `writing-good-tests.md`. |
| `systematic-debugging` | Adapted | `jprime-systematic-debugging`. Preserves four-phase root-cause investigation and all reference guides (`root-cause-tracing.md`, `defense-in-depth.md`, `condition-based-waiting.md`, `find-polluter.sh`). |
| `requesting-code-review` | Adapted | `jprime-requesting-code-review`. Scales review to risk in Standard mode and links to `jprime-independent-review` for cross-provider gates. |
| `receiving-code-review` | Adapted | `jprime-receiving-code-review`. Preserves evidence-first evaluation of review feedback without performative agreement. |
| `verification-before-completion` | Adapted | `jprime-verification-before-completion`. Mandatory in every mode. |
| `using-git-worktrees` | Adapted | `jprime-using-git-worktrees`. Detects existing isolation, prefers native worktree tools (including T3 `delegate_task` with `isolation: "worktree"`), and enforces commit authorization on `.gitignore` edits. |
| `finishing-a-development-branch` | Adapted | `jprime-finishing-a-development-branch`. Enforces user authorization before commit, push, merge, or PR creation. |
| `writing-skills` | Adapted | `jprime-writing-skills`. Preserves TDD-for-skills workflow and references with updated `jprime-` references. |
| `diagnosing-superpowers` | Omitted | Specific to debugging upstream Superpowers telemetry and session bundles. |

### From pstack (`cursor/plugins/pstack` at `b7b93c36`, `backnotprop/pstack` at `c81f1bf6`, `chhoumann/t3-pstack` at `280a1ef4`)

| Upstream skill(s) | Decision | jprime equivalent and adaptations |
|---|---|---|
| `unslop` | Preserved | `jprime-unslop`. Keeps stable rule IDs verbatim and allows model invocation when writing or rewriting prose. |
| `technical-writing` | Preserved | `jprime-technical-writing`. Keeps Diátaxis, Google developer style, STE, and Global English rules verbatim. |
| `architect` | Preserved | `jprime-architect`. Preserves two-shape architecture sketching; links contested designs to `jprime-independent-review`. |
| 24 `principle-*` skills plus `benchmark-checklist` | Consolidated | `jprime-engineering-principles` with 4 topical reference files (`design.md`, `change.md`, `verification.md`, `working.md`) plus `benchmark-checklist.md`. Eliminates 24 top-level skill entries from the always-loaded catalog while keeping full principle bodies intact on demand. |
| `deslop`, `no-comments`, `thermo-nuclear-code-quality-review` | Consolidated | `jprime-code-quality`. Targets AI code slop, dead code, unnecessary abstractions, placeholders, and meaningless comments while protecting legitimate boundary guards and "why" comments. |
| Documentation maintenance | Added | `jprime-documentation`. Triggers on behavior, API, config, CLI, or installation changes; prefers updating existing docs and applies `jprime-technical-writing` and `jprime-unslop`. |
| `poteto-mode`, `setup-pstack`, `poteto-help`, `thermos`, `thermo-nuclear-review`, `swarm`, `arena`, `tdd`, `recall`, `reflect`, `ketchup*`, `make-bot-ui`, `create/maintain-*verification-skill`, `fix-ci`, `fix-merge-conflicts`, `get-pr-comments`, `make-pr-easy-to-review`, `what-did-i-get-done`, `blast-radius`, `statechart`, `interrogate`, `bro`, `correct`, `figure-it-out`, `how`, `why`, `reframe`, `sharpen`, `show-me-your-work`, `teach`, `typescript-best-practices`, `automate-me`, `in-your-own-words` | Omitted | Replaced by adaptive Superpowers lifecycle (`using-jprime`), T3-native `jprime-orchestration` and `jprime-independent-review`, or dropped to keep the global catalog focused and non-overlapping. |

### From tstack (`t3dotgg/tstack` at `11e37a74`)

| Upstream skill | Decision | jprime equivalent and adaptations |
|---|---|---|
| `sol-loop` | Adapted | `jprime-independent-review`. Generalized from GPT-only to any cross-provider reviewer via `models.md`; keeps bounded rounds (3 default, 5 max for security/concurrency/data loss), fresh `delegate_task` per round, findings ledger, and evidence-based disagreement resolution. |
| `council` | Adapted | `jprime-independent-review` (Council section). Reserves 3-model parallel read-only councils for consequential decisions, difficult problems, high-risk changes, or explicit user requests. Requires evidence over vote count and never treats consensus as merge authorization. |
| `full-send`, `full-stop`, `babysit-pr`, `file-pr`, `leaving-pr-comments`, `modernize`, `takeover` | Omitted | Unsupervised auto-merge conflicts with jprime's explicit authorization rule; PR workflows are handled directly through T3 Code's native PR tools when authorized. |

## Orchestration architecture

In T3 Code, jprime uses its native MCP tools (`orchestrator_capabilities`, `delegate_task`, `task_status`, `task_cancel`, `t3_pending_request`) rather than building a custom orchestration engine:

1. **Discovery first.** The lead calls `orchestrator_capabilities` once per thread before delegating, reading actual available providers, models, and option schemas.
2. **Role preferences without hardcoded skills.** Core skills reference abstract roles (`reviewer`, `security-reviewer`, `researcher`, `council`). Actual provider and model lists live in `~/.config/jprime/models.md` (seeded from `config/models.example.md`).
3. **Mechanism routing.** Same-provider, default-setting subagents use native tools (Claude `Agent` with `run_in_background: false`, Codex `spawn_agent`). Cross-provider delegation, explicit effort/mode settings, background execution, or isolated checkouts (`isolation: "worktree"`) use `delegate_task`. Note that Antigravity's native `invoke_subagent` runs sandboxed without home-directory visibility in T3's managed runtime, so `jprime-orchestration` prefers `delegate_task` when subagents need files outside the workspace.
4. **Independent verification.** Every delegated task carries a concise contract (`references/task-contract.md`). The lead verifies outputs against real diffs and test runs. If cross-provider delegation is unavailable, fallback order is next configured provider, then same-provider native subagent, then self-execution, with any degraded gate reported explicitly.

Standalone OpenCode uses the same lifecycle and task contract with native
subagents. Select a configured agent, verify its provider and model before
claiming cross-provider review, and do not assume child checkout isolation.
No custom lifecycle plugin or T3 model translation is required.

## Context efficiency comparison

Measured directly against the inspected upstream repositories on disk (`skills/*/SKILL.md` frontmatter catalog plus always-injected bootstrap text):

| Framework | Skills in catalog | Always-on bootstrap | Skill catalog index | Total always-on context |
|---|---:|---:|---:|---:|
| **jprime** | 22 | 1,004 B | 5,550 B | **6,554 B** |
| Superpowers (`22f0b463`) | 15 | 3,192 B | 2,632 B | 5,824 B |
| t3-pstack (`280a1ef4`) | 67 | 1,852 B | 14,637 B | 16,489 B |
| Superpowers + t3-pstack + tstack combined | 91 | 5,044 B | 17,913 B | 22,957 B |

Compared to `t3-pstack`, jprime reduces always-on context by 60%. Compared to installing all three upstream frameworks together, jprime reduces always-on context by 71% and shrinks the mandatory bootstrap by 69% relative to Superpowers.

## Installation and migration strategy

`tools/jprime` treats this repository as the single source of truth:

- **Symlinks over copies or plugin caches.** Linking `skills/<name>` into `~/.claude/skills`, `~/.agents/skills`, `~/.gemini/config/skills`, and `~/.config/opencode/skills` avoids duplicate copies, cache invalidation bugs, and Codex hook-trust re-hashing on every edit.
- **Managed bootstrap blocks instead of session hooks.** Writing a delimited `<!-- jprime:begin -->` block into `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`, and `~/.config/opencode/AGENTS.md` uses the same managed-block approach across all four harnesses (including standalone `agy` and T3's managed Antigravity profile) without requiring provider-specific hook scripts or hook-trust approvals, and preserves existing personal rules outside the markers.
- **Reversible backups and migration.** Every file modified by `install`, `uninstall`, or `pstack disable` is backed up first under `~/.local/state/jprime/backups/<timestamp>/`. `tools/jprime pstack disable` flips `t3-pstack@t3-pstack` to `false` in `~/.claude/settings.json` and `~/.codex/config.toml` and sets `session hook: off` in `~/.config/t3-pstack/models.md` without deleting caches, marketplaces, or `[hooks.state]` trust entries. `tools/jprime restore` returns every modified file to its original state.
