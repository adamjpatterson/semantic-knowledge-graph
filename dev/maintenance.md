# Maintenance

Commands run from the repository root. Apply these instructions in any agent client.

## Resume work

Read root `AGENTS.md` and the `KNOWLEDGE.ttl` catalog; select task-relevant modules
and their definition dependencies. Inspect the branch, working tree, and sources.
Preserve existing user and other-agent edits. When graph claims disagree with source
files, verify against the sources. Correct graph claims only during a user-requested
or approved graph update.

Keep user guides focused on installation and usage. Put durable development decisions
in `dev/`; report transient progress in the handoff.

## Environment

Use Python 3.10+ and Node.js 22+. Respect a user-selected compatible Python interpreter.
Keep development dependencies in ignored `dev/.venv`, not the user's active environment.
If absent, create it with the selected interpreter (`python` below is illustrative):

```bash
python -m venv dev/.venv
dev/.venv/bin/python -m pip install -r dev/requirements.txt
```

Invoke that interpreter directly; activation is unnecessary. On Windows, use
`dev/.venv/Scripts/python.exe`. Recreate environments per machine; do not copy them.
Read environment packages only when diagnosing dependencies, not as project sources.

`dev/requirements.txt` includes runtime RDFLib and development PyYAML. Reinstall
requirements when they change or the environment is incompatible. Node tests use
built-in modules; no npm dependencies are needed.

## Authoritative sources

| Content | Edit here |
| --- | --- |
| Shared graph tools, viewer, requirements, and shared references | `shared/` |
| Package license | Root `LICENSE` |
| Agent entry points, construction templates, invocation metadata | Each package under `skills/` |
| Development tooling and tests | `dev/` |

After changing managed sources, synchronize package copies:

```bash
dev/.venv/bin/python dev/build.py
```

`dev/build.py` defines managed content. It discovers files recursively in shared
`scripts/` and `assets/`, removes obsolete managed package files, and ignores Python
caches. Outside those trees, only explicitly listed files are managed. Preserve
platform-specific content; keep its common intent aligned across packages.

`--check` reports differences without writing. The build script uses the standard
library and works independently of the working directory. Installed packages are
self-contained: no development directory or build step is needed to use them.
Commit authoritative sources and synchronized copies together.

## Verification

Run relevant checks while working. Before pushing, run all three:

```bash
dev/.venv/bin/python dev/build.py --check
dev/.venv/bin/python -m unittest discover -s dev/tests -v
node --test dev/tests/test_viewer.cjs
```

Check every result. Python discovery includes all client suites but not JavaScript.
[Tests](tests/README.md) maps behaviors to suites and describes their limits. There
is no CI or automated browser test. Report checks actually performed and failures
or unavailable checks; distinguish structural tests from live client/browser testing.

## Repository graph maintenance

Update `KNOWLEDGE.ttl` and affected modules only when the user requests or approves
it. Do not refresh the graph automatically after repository changes. Suggest an
update at a meaningful milestone or when stale graph information affects the task,
then wait for approval. Once authorized, complete the affected catalog and module
changes together. Keep descriptions concise and source-grounded.

After graph edits, validate the catalog and each module in its `cat:file` entries:

```bash
dev/.venv/bin/python shared/scripts/validate_graph.py KNOWLEDGE.ttl
```

Repeat with each module path. Separately check that catalog file links resolve,
listed subjects occur in their modules, and dependencies identify existing entries.
Source links in modules resolve from `.knowledge/`. Check shared definitions across
modules when vocabulary changes: per-file `--namespace` does not load definitions
from `.knowledge/vocabulary.ttl`. Keep affected catalog and module changes together.

## Commit, version, and handoff

Follow user instructions for committing and pushing. Use commits for iteration and
tags for milestones. Installations follow `main`; no GitHub releases or ZIP assets.

Prompts are implementation. Use a patch for behavioral clarifications/corrections,
and a minor version for new capabilities or substantial behavior changes. Formatting,
typos, and user-facing documentation alone do not need a bump. Group related prompt
changes into milestones rather than versioning every edit. Before tagging, align all
quoted `metadata.version` values with the tag and verify locally.

Report changes, review scope, verification, remaining work, and commit/push status.
The [working hypotheses](../docs/working-hypotheses.md) guide practical exploration;
software correctness checks do not demonstrate reasoning benefits.
