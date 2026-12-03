# Maintenance

Run the commands below from the repository root. Keep maintenance tooling and notes
in `dev/`; keep user documentation focused on installing and using the skills.

## Starting or resuming work

Inspect the current branch, working tree, and relevant source files before editing.
Preserve existing user and other-agent changes. The repository graph catalog is a navigation map: select relevant modules and
their definition dependencies. Source files determine current behavior when the
graph and implementation disagree.

Update affected documentation when moving files or changing behavior. Update
`KNOWLEDGE.ttl` and affected modules when changes alter the concepts, relationships,
or navigation they describe. Keep descriptions concise and verify them against
current sources. Routine wording, formatting, and commit-history changes do not
require graph updates.

Keep durable maintenance decisions here so a later agent can resume without the
original conversation.

## Environment

Use Python 3.10+ and Node.js 22+. Python development dependencies belong in the
Git-ignored `dev/.venv`, not the user's active environment.

Check the available interpreter and Node versions. Honor the user's selected Python
interpreter when one is specified; otherwise use an available compatible interpreter.
If the environment is absent, create it with that interpreter (`python` below is an
example command name):

```bash
python -m venv dev/.venv
```

Install dependencies when creating the environment or changing requirements:

```bash
dev/.venv/bin/python -m pip install -r dev/requirements.txt
```

Invoke this interpreter directly; activation is unnecessary. On Windows, substitute
`dev/.venv/Scripts/python.exe`. Recreate the environment on each machine rather than
copying or committing it.

`dev/requirements.txt` includes the shared runtime requirements plus PyYAML for metadata
tests. RDFLib is the only direct Python runtime dependency. Node runs the viewer tests
using built-in modules; there are no npm dependencies.

## Verification

Before pushing, run all three checks:

```bash
dev/.venv/bin/python dev/build.py --check
dev/.venv/bin/python -m unittest discover -s dev/tests -v
node --test dev/tests/test_viewer.cjs
```

Check each command’s result and report failures or checks that could not run.
Python discovery includes all three platform suites but does not run the JavaScript
tests. See [test coverage and limits](tests/README.md).
There is no CI workflow or automated browser test.

When changing repository knowledge, validate the catalog and run the same command
on each module listed in its `cat:file` entries:

```bash
dev/.venv/bin/python shared/scripts/validate_graph.py KNOWLEDGE.ttl
```

Check that catalog file links resolve, declared subjects are described in their
modules, and dependency entries identify existing catalog entries. Source links in
modules resolve from `knowledge/`. Definitions live in `knowledge/vocabulary.ttl`;
`--namespace` checks on an individual module do not load those definitions. Keep
the catalog and affected modules together in commits.

## Package sources

| Content | Authoritative location |
| --- | --- |
| Common Python tools, viewer, runtime requirements, modular and visualization references | `shared/` |
| Package licenses | Root `LICENSE` |
| Agent-specific instructions, construction templates, invocation metadata | Each package under `skills/` |
| Build tooling, development requirements, tests | `dev/` |

After editing shared content, synchronize the installable copies:

```bash
dev/.venv/bin/python dev/build.py
```

The build script discovers files under shared `scripts/` and `assets/`. Their package
counterparts are fully managed: new files are copied and obsolete files removed.
Outside those trees, only the license, requirements, and shared references
listed in `dev/build.py` are managed. Platform-specific content elsewhere is preserved.
`--check` reports differences without writing. The script uses only the standard
library and resolves repository paths independently of the working directory.

Commit shared sources and generated package copies together. Installed packages are
self-contained and do not require `dev/` or a build step. Edit platform-specific
instructions separately and keep their common intent aligned.

## Commit and handoff

Follow the user’s instructions for committing and pushing. Report the resulting
changes, verification performed, remaining work, and commit/push status. Keep
transient progress in the handoff rather than accumulating status files in `dev/`.

## Milestones

Use commits for iteration and tags for milestones. Before tagging, align each
package's quoted `metadata.version` with the tag and verify the commit locally.
Installations follow `main`; GitHub releases and ZIP assets are not maintained.

Treat prompts as part of the implementation. Use a patch version for behavioral
clarifications or corrections, and a minor version for new capabilities or substantial
behavior changes. Formatting, typos, and user-facing documentation edits alone do not
need a version bump. Group related prompt changes into meaningful tagged milestones
rather than versioning every edit.

The [working hypotheses](../docs/working-hypotheses.md) guide practical exploration.
Software verification and investigation of reasoning benefits are separate activities.
