# jprime

jprime is a portable Agent Skills framework for Claude Code, Codex, Google Antigravity, OpenCode, and T3 Code. It combines the Superpowers development lifecycle, selected pstack writing and engineering skills, and tstack cross-provider review patterns into one skill library with adaptive Quick, Standard, and Full execution modes.

See [docs/architecture.md](docs/architecture.md) for the design rationale, upstream skill matrix, and context footprint comparison. See [NOTICE.md](NOTICE.md) for upstream revisions and licenses.

## Quick start

Validate the repository, preview the changes, and install jprime:

```bash
tools/jprime validate
tools/jprime install opencode --dry-run
tools/jprime install opencode
tools/jprime doctor
```

Restart running agent sessions so each provider scans the new skill symlinks and bootstrap block.

If `t3-pstack` is active, disable it reversibly after installing jprime:

```bash
tools/jprime pstack status
tools/jprime pstack disable --dry-run
tools/jprime pstack disable
```

Choose your tool: `claude`, `codex`, `antigravity`, `opencode`, `t3`, or `all`.
`--tool opencode` and the existing `--providers opencode` also work.
`t3` installs the Claude, Codex and Antigravity integrations. Use a
comma-separated list with `--providers` for multiple tools. Omitting the
selection retains the previous all-tools default. `update` accepts the
same selection; `uninstall` removes all managed JPrime integrations.

## How activation works

`tools/jprime install` writes a 1,004-byte managed block from `rules/bootstrap.md` into each provider's global rules file and symlinks all 22 skills from `skills/` into each provider's global skills directory.

| Provider | Global skills directory | Global rules file |
|---|---|---|
| Claude Code (standalone and T3) | `~/.claude/skills/<name>` | `~/.claude/CLAUDE.md` |
| Codex (standalone and T3) | `~/.agents/skills/<name>` | `~/.codex/AGENTS.md` |
| Antigravity (standalone and T3 managed) | `~/.gemini/config/skills/<name>` | `~/.gemini/GEMINI.md` |
| OpenCode | `~/.config/opencode/skills/<name>` | `~/.config/opencode/AGENTS.md` |

T3 Code links `~/.gemini/config/skills` and `~/.gemini/GEMINI.md` into its managed Antigravity profile at session start when those paths exist. One install covers both standalone `agy` and T3 Code.

The bootstrap stays small and does not load any skill for trivial edits. For Standard or Full tasks, the agent loads `using-jprime`, selects the mode, and loads each downstream skill only when its step arrives.

### OpenCode

The installer uses the native OpenCode configuration directory, respecting
`OPENCODE_CONFIG_DIR` and `XDG_CONFIG_HOME`. It leaves existing JSON/JSONC
settings untouched. If you rely on Claude's global instructions as an
OpenCode fallback, review and migrate those rules before creating a global
OpenCode `AGENTS.md`. The installer never copies personal instructions.
Restart OpenCode after installation, then ask it to load `using-jprime` and
classify a small change without editing files. Confirm that it chooses Quick.

OpenCode also discovers compatible Claude and Agents skill directories;
installing one target does not prevent another harness from discovering
shared skills. For delegation, use configured native subagents, with
confirmed models and providers for independent review. The existing model
sheet uses T3-specific identifiers and must not be interpreted as OpenCode
configuration. See the [harness tool map](skills/jprime-orchestration/references/harness-tools.md)
and [OpenCode skills](https://opencode.ai/docs/skills/).

## Execution modes

The lead agent picks a mode based on complexity, ambiguity, scope, risk, reversibility, and impact. It escalates if hidden complexity appears.

- **Quick.** Localized fixes with an obvious cause, small edits that add no new behavior, questions, and documentation typos. Workflow: inspect, implement, verify. No plan files, brainstorming, worktrees, or routine delegation. Bug fixes still get a regression test.
- **Standard.** New behavior of any size, meaningful bug fixes, refactoring, and multi-file edits. Workflow: understand, design as needed, plan, implement, test, review, verify, update docs.
- **Full.** Complex architecture, substantial features, security-sensitive changes, migrations, difficult bugs, and high-risk refactoring. Workflow: research, brainstorm, design, plan, implement, test, independent review, verify, document, finish.

### Overriding the mode

Start a request with `quick:`, `standard:`, or `full:`, or say "use quick/standard/full mode".

```text
quick: rename the timeout variable in app/durations.py
full: add API token rotation to app/server.py
```

### Requesting orchestration

Lifecycle mode and orchestration are separate choices. A Full task may run on one model, and a Standard task may use a second model for review. Ask directly when you want explicit orchestration:

```text
Get an independent review from a different provider before I merge.
Run a 3-model council on this storage migration design.
Implement csv.py, xml.py, and yaml.py in parallel using delegated agents.
```

In T3, the lead reads `~/.config/jprime/models.md`, checks live provider availability with `orchestrator_capabilities`, uses native subagents for same-provider work, and uses `delegate_task` for cross-provider work, explicit effort settings, or isolated worktrees.

### Invoking individual skills

Name the skill in your request (or use your harness's skill trigger):

- Lifecycle: `using-jprime`, `jprime-brainstorming`, `jprime-writing-plans`, `jprime-executing-plans`, `jprime-subagent-driven-development`, `jprime-dispatching-parallel-agents`, `jprime-test-driven-development`, `jprime-systematic-debugging`, `jprime-requesting-code-review`, `jprime-receiving-code-review`, `jprime-verification-before-completion`, `jprime-using-git-worktrees`, `jprime-finishing-a-development-branch`, `jprime-writing-skills`
- Orchestration and review: `jprime-orchestration`, `jprime-independent-review`
- Engineering quality and writing: `jprime-architect`, `jprime-engineering-principles`, `jprime-code-quality`, `jprime-documentation`, `jprime-technical-writing`, `jprime-unslop`

## Model preferences

`tools/jprime install` copies `config/models.example.md` to `~/.config/jprime/models.md` if that file does not exist. Later installs and updates never overwrite your personal file.

For T3, each line maps a role to an ordered list of `provider/model key=value` entries using T3 Code's provider ids (`claudeAgent`, `codex`, `antigravity`). The first available entry wins. `inherit` uses the thread's current model.

```text
lead: inherit
reviewer: codex/gpt-6.2-sol reasoningEffort=high, antigravity/gemini-4-neon thought_level=high, claudeAgent/claude-opus-5-5 effort=high
```

## Maintenance commands

| Command | Effect |
|---|---|
| `tools/jprime validate` | Check skill frontmatter, internal links, skill references, executable scripts, bootstrap size, and `config/models.example.md` |
| `tools/jprime install [tool] [--providers list] [--dry-run] [--no-bootstrap]` | Symlink skills, write managed bootstrap blocks, and create `~/.config/jprime/models.md` if absent |
| `tools/jprime update [tool] [--providers list] [--no-pull]` | Fast-forward pull if a git remote exists, then refresh links and bootstrap blocks |
| `tools/jprime doctor` | Verify symlinks, bootstrap blocks, T3 Antigravity profile linking, model sheet syntax, and conflicting pstack or Superpowers installs |
| `tools/jprime uninstall` | Remove jprime skill symlinks and bootstrap blocks while preserving personal rules, `~/.config/jprime/models.md`, and backups |
| `tools/jprime restore [--list] [--backup id]` | Remove jprime symlinks and restore every modified file to its pre-jprime backup |
| `tools/jprime pstack status\|disable\|enable [--dry-run]` | Inspect, reversibly disable, or re-enable `t3-pstack` in Claude Code, Codex, and `~/.config/t3-pstack/models.md` |

Backups are stored under `~/.local/state/jprime/backups/<timestamp>/` before any file is modified.

### Restoring pstack

To return to `t3-pstack` and remove jprime:

```bash
tools/jprime restore
```

Or keep jprime installed and re-enable `t3-pstack` directly:

```bash
tools/jprime pstack enable
```

## Testing

Run static validation and installer tests:

```bash
tools/jprime validate
python3 -m unittest discover -s tests -v
```

Run live routing evaluations across all 16 scenarios in `tests/behavioral/scenarios.json` inside a throwaway git sandbox:

```bash
tools/eval-routing --provider codex --model gpt-6.2-sol --effort low --jobs 5
tools/eval-routing --provider claude --model claude-sonnet-5-5 --effort medium --jobs 5
tools/eval-routing --provider antigravity --model gemini-3.8-flash-low --jobs 3
```
