# Maintenance

## Software tests

Keep development dependencies in `dev/.venv`; do not install them into the user's
active environment. Create it with the user's selected Python interpreter (Python
3.10+). The environment is local, ignored by Git, and recreated on each machine.
Do not commit it or copy it between machines.

From the repository root, create the environment once:

```bash
python -m venv dev/.venv
```

Then install or update dependencies and run the tests directly with its interpreter;
activation is unnecessary. Node.js 22+ must also be available.

```bash
dev/.venv/bin/python -m pip install -r dev/requirements.txt
dev/.venv/bin/python -m unittest discover -s dev/tests -v
node --test dev/tests/test_viewer.cjs
```

On Windows, use `dev/.venv/Scripts/python.exe` in place of `dev/.venv/bin/python`.

Run both test commands locally before pushing changes. See
[tests/README.md](tests/README.md) for coverage and verification limits. No browser
is required for these checks.

## Runtime dependencies

Only RDFLib is a runtime dependency (`rdflib>=7.1,<8`). The generated HTML viewer works
offline. Scripts read explicitly supplied local Turtle files and do not dereference
source URLs or imports. Use trusted graph inputs and normal resource limits for very
large files.

## Maintaining all packages

Edit common Python scripts, viewer, runtime requirements, and visualization references
in `shared/`. The root `LICENSE` is the source for package licenses. Synchronize the
installable copies with:

```bash
python dev/build.py
python dev/build.py --check
```

`--check` reports stale, missing, or obsolete copies without changing files.
The `scripts/` and `assets/` directories in each package are fully managed: new
shared files are copied automatically, and obsolete package files are removed when
synchronizing. Only the named visualization references, requirements, and license
are managed outside those directories. The script uses
only the Python standard library and can run from any working directory.
Commit the shared sources and package copies together; installing a skill does not
require running the script. Platform-specific instructions and construction templates are maintained
separately in each package.

## Milestone tags

Use commits for iteration and tags for milestones. When tagging a version, align the
quoted `metadata.version` in each package's `SKILL.md` with the tag and confirm both local test suites
pass for that commit. Installations follow `main`, which can include changes since
the last tag. GitHub releases and ZIP assets are not part of the current workflow.

## Practical exploration

Exploration will proceed through demanding applications that require reasoning across
many interacting concepts and constraints. The [working hypotheses](../docs/working-hypotheses.md)
record the open questions. Software tests check the tools' behavior separately.
