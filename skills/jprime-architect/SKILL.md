---
name: jprime-architect
description: "Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for 'architect this', 'design this', or non-trivial Standard and Full work where jumping to code would lock in the wrong shape."
---

# Architect

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, prototype 2-3 shapes (see `exhaust-the-design-space` in **jprime-engineering-principles**) and get an architecture review or council from **jprime-independent-review** before implementation.
