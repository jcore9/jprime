---
name: jprime-documentation
description: Use after a change to behavior, architecture, a public API, configuration, CLI flags, environment variables, or installation steps, to keep the project's documentation accurate. Also use when asked to write, update, audit, or rewrite docs, a README, a changelog, or API reference.
---

# Documentation maintenance

Docs that disagree with the code are worse than no docs. Keep them true
at the commit that changes the behavior.

## When a change needs a doc update

Check the docs whenever the change alters something a reader relies on:

- user-visible behavior, defaults, or error messages;
- a public API: names, signatures, parameters, return values, errors;
- configuration keys, CLI flags, environment variables, file locations;
- installation, upgrade, or migration steps;
- architecture a contributor needs to know (module boundaries, data flow).

Internal refactors with no visible effect need no doc change.

## Find what to update

1. Search for every place that names what changed: `rg -n '<symbol|flag|key>'`
   across `README*`, `docs/`, `*.md`, doc comments, `--help` text, examples,
   and config templates.
2. Update existing documents. Create a new file only when no existing
   document is the right home and the reader would otherwise miss it.
3. Prefer the project's structure. If the project has none and needs one,
   use Diátaxis: tutorial, how-to guide, reference, explanation.

## Write it

- Load `jprime-technical-writing` for the standard and `jprime-unslop` for a
  final pass on every paragraph you wrote or rewrote.
- Write the real names: paths, flags, commands, and symbols exactly as the
  code spells them.
- Every example must run. Every count, path, or tree claim must be true now.
- For API reference: each parameter, its type, default, and the errors it
  can raise. Generate reference from code when the project already does.
- Changelog entries say what changed for the user, not how.

## Verify

- Run each command and example you documented, or state which you could
  not run and why.
- Check links and anchors you added or touched.
- Re-read the changed docs against the diff: anything the code does that
  the docs now misstate is a bug.
- Report which documents changed, and any doc you found stale but left
  alone because it was out of scope.
