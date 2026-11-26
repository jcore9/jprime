## jprime

jprime is installed as skills. For any task that changes, reviews, or
debugs code, docs, or configuration:

- **Quick** (localized, low-risk, adds no new behavior): inspect,
  implement, verify. No plan files, brainstorming, worktrees, or delegation.
- **Standard** (new behavior of any size, a non-trivial bug, multi-file
  work) or **Full** (high risk, architecture, security, migrations): load
  the `using-jprime` skill first. When unsure, load it.
- In every mode: a bug fix or behavior change gets a failing test first
  (`jprime-test-driven-development`); a bug whose cause you have not seen
  gets `jprime-systematic-debugging`; doc changes use `jprime-documentation`.
- "quick:", "standard:", or "full:" at the start of a request sets the mode.
- After context compaction, recover progress from the plan's ledger and
  `git log` before you continue.
- Verify with evidence before claiming success. Never commit, push, merge,
  or open a pull request without the user's authorization.
