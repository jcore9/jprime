# Harness tool map

Skills speak in actions ("dispatch a subagent", "track tasks"). This file
maps them to tools. Trust your actual tool list over this table when they
disagree; tool contracts change between versions.

Sources: T3 Code source at commit 411e49bd and its injected
orchestration instructions; Superpowers' per-harness tool references
(MIT, Jesse Vincent). Verified against T3 Code 0.1.13-nightly.20261125.

## T3 Code (any provider running inside T3)

| Action | Tool |
|---|---|
| List providers, models, options, availability | `orchestrator_capabilities` (once per thread, before the first `delegate_task`) |
| Delegate to another provider or model, a worktree, or with explicit settings | `delegate_task` with `task`, `role` (`implementation`, `research`, `review`, `design`, `test`, `general`), `target {providerInstanceId, model, options}`, `isolation` (`shared` or `worktree`), `mode` (`async` default, or `wait`), `clientRequestId` |
| Read a finished delegate's result | `task_status` (only after its completion wakes you) |
| Stop a delegate | `task_cancel` |
| Wait on a background shell task you started | `t3_background_wait` |
| Answer a blocked child's question | `t3_pending_request` |
| Show a mockup or diagram | `html_preview` then `html_render` |

Constraints enforced by T3:

- A child cannot run with a broader `runtimeMode` or `interactionMode`
  than the parent. Omit both unless the user asks for a supervised child.
- `isolation: "worktree"` starts from the parent's HEAD commit.
  Uncommitted edits stay out, so commit or hand over a patch first when
  the child needs them (commits still need the user's authorization).
- `mode: "wait"` returns after at most 45 seconds. A timeout does not
  cancel the child.
- `executedModel` in the result can differ from the requested model.
  Report the executed one.
- T3 does not share skills across providers. A child sees only its own
  provider's installed skills and the `task` text.
- No MCP tool reports usage or quota. Usage is visible to the user in
  T3's Usage page.

## OpenCode (standalone)

Load skills using the advertised `skill` tool. OpenCode discovers skills
and global instructions natively. Read supporting files relative to the
skill directory. Use the actual tool schema in your installed version.

| Action | OpenCode mechanism |
|---|---|
| Dispatch | Native `subagent` (v2) or `task` (v1); select a permitted configured agent and supply the complete task contract |
| Wait | Follow the native tool contract; a launch receipt is not a completed child report |
| Model selection | Choose a configured agent with the requested model/provider/variant; do not invent per-call overrides |
| Track tasks | Native todo tools if available, otherwise the plan and progress ledger |
| Workspace isolation | Use native worktree/session tools if available; otherwise follow the git worktree skill |

Do not call T3-specific tools unless they are actually available. Confirm
provider/model before claiming cross-provider review; a distinct agent name
is not evidence. Do not assume a child has a separate checkout. Give shared
writers disjoint file ownership. Start fresh reviewers for each round.
Respect permissions and billing; never bypass them or launch separately
billed APIs without explicit authorization.

References: [OpenCode skills](https://opencode.ai/docs/skills/),
[agents](https://opencode.ai/docs/agents/), [tools](https://opencode.ai/docs/tools/).

## Native subagents

| Harness | Dispatch | Notes |
|---|---|---|
| Claude Code | `Agent` (`subagent_type`, `prompt`; `model` to override) | Inside T3, run it in the foreground (`run_in_background: false`). Use `delegate_task` for background children. |
| Codex | `spawn_agent` with `fork_turns: "none"` for a clean context, then `wait_agent` | Needs `[features] multi_agent = true`. Check model names against the spawn allowlist. Outside T3, wait in bounded 5-10 minute stretches. |
| Antigravity (`agy`) | `invoke_subagent` with `TypeName` `self` (full capability) or `research` (read-only) | In T3's managed runtime, native subagents ran sandboxed and could not read the home directory (observed 2026-11-26). Prefer `delegate_task` for work outside the project directory. |

## Task tracking

| Harness | Tool |
|---|---|
| Claude Code | `TodoWrite` or the task tools the session lists |
| Codex | `update_plan` |
| Antigravity | a task artifact (`write_to_file` with `IsArtifact: true`, `ArtifactType: "task"`), not `manage_task` |

## Worktrees

Distinguish lead workspace isolation from child checkout isolation:

- **Lead workspace isolation** (moves the current session into a worktree):
  Claude `EnterWorktree`, T3 `t3_worktree_handoff` (when the user authorized
  moving this thread), or manual `git worktree add` via
  `jprime-using-git-worktrees` when no native lead tool applies.
- **Child checkout isolation** (gives a delegated child its own worktree
  while the lead stays put): T3 `delegate_task` with `isolation: "worktree"`.
  It does not isolate the lead's inline edits.
