---
name: jprime-engineering-principles
description: Use when making a design or implementation judgment call - choosing data structures and boundaries, sizing a change, deciding whether to add an abstraction, sequencing a migration, testing, or trusting a measurement. An index of 24 short engineering principles; read only the group you need.
---

# Engineering principles

Each principle is a short rule with the situation it applies to. Find the
situation below, then read that group's reference file. Principles are
adapted from pstack (MIT, Lauren Tan).

## Design and structure: [references/design.md](references/design.md)

- **foundational-thinking:** before writing logic, get the core types and data structures right.
- **model-the-domain:** stateful logic, heavy branching, or a shape assumption repeated across files.
- **redesign-from-first-principles:** integrating a new requirement into an existing design.
- **exhaust-the-design-space:** a novel interaction or architecture with no precedent; prototype 2-3 options.
- **experience-first:** product and scope tradeoffs; fewer polished features over more rough ones.
- **boundary-discipline:** validation and error handling go at system boundaries; trust internal types.
- **separate-before-serializing-shared-state:** concurrent writers; remove the sharing before adding locks.
- **type-system-discipline:** make illegal states unrepresentable; parse external data at boundaries.
- **minimize-reader-load:** code that is hard to trace; collapse one-caller wrappers, shrink mutable scope.

## Changing code: [references/change.md](references/change.md)

- **subtract-before-you-add:** remove dead code and stubs before building on top.
- **laziness-protocol:** bias toward deletion and the smallest change that solves the problem.
- **migrate-callers-then-delete-legacy-apis:** no compatibility layers for internal APIs.
- **outcome-oriented-execution:** planned rewrites converge on the target, without throwaway shims.
- **sequence-verifiable-units:** small units that each end in a verified state.
- **make-operations-idempotent:** commands and loops converge despite crashes and retries.
- **encode-lessons-in-structure:** a repeated correction becomes a lint, check, or script.
- **build-the-lever:** build the script or tool that does or proves the work.

## Verification and debugging: [references/verification.md](references/verification.md)

- **prove-it-works:** verify against the real artifact, not a proxy.
- **test-behavior-not-implementation:** assert what users of the code observe.
- **explain-the-number:** before trusting a measurement, find what limits it.
- **fix-root-causes:** fix where the system first went wrong; a guard is a fix only for legitimate states.
- **attack-the-premise:** two fixes sharing a premise failed; test the premise directly.

## Working with people and context: [references/working.md](references/working.md)

- **never-block-on-the-human:** do reversible work instead of asking permission for it.
- **guard-the-context-window:** route bulk output to files or subagents; keep summaries in the main thread.

When a principle conflicts with the repository's own conventions or the
user's instructions, those win.
