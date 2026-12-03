# Maintenance

Run the commands below from the repository root. Keep maintenance tooling and notes
in `dev/`; keep user documentation focused on installing and using the skills.

## Environment

Use Python 3.10+ and Node.js 22+. Python development dependencies belong in the
Git-ignored `dev/.venv`, not the user's active environment.

If the environment is absent, create it with the user's selected Python interpreter:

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

All commands must succeed. Python discovery includes all three platform suites but
does not run the JavaScript tests. See [test coverage and limits](tests/README.md).
There is no CI workflow or automated browser test.

When changing the repository graph, also validate it:

```bash
dev/.venv/bin/python shared/scripts/validate_graph.py KNOWLEDGE.ttl
```

## Package sources

| Content | Authoritative location |
| --- | --- |
| Common Python tools, viewer, runtime requirements, visualization references | `shared/` |
| Package licenses | Root `LICENSE` |
| Agent-specific instructions, construction templates, invocation metadata | Each package under `skills/` |
| Build tooling, development requirements, tests | `dev/` |

After editing shared content, synchronize the installable copies:

```bash
dev/.venv/bin/python dev/build.py
```

The build script discovers files under shared `scripts/` and `assets/`. Their package
counterparts are fully managed: new files are copied and obsolete files removed.
Outside those trees, only the license, requirements, and two visualization references
listed in `build.py` are managed. Platform-specific content elsewhere is preserved.
`--check` reports differences without writing. The script uses only the standard
library and resolves repository paths independently of the working directory.

Commit shared sources and generated package copies together. Installed packages are
self-contained and do not require `dev/` or a build step. Edit platform-specific
instructions separately and keep their common intent aligned.

## Milestones

Use commits for iteration and tags for milestones. Before tagging, align each
package's quoted `metadata.version` with the tag and verify the commit locally.
Installations follow `main`; GitHub releases and ZIP assets are not maintained.

The [working hypotheses](../docs/working-hypotheses.md) guide practical exploration.
Software verification and investigation of reasoning benefits are separate activities.
