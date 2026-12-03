# Maintenance

## Software tests

The full test suite requires Python 3.10+ and Node.js 22+. From the repository root, use
your chosen Python environment and run:

```bash
python -m pip install -r dev/requirements.txt
python -m unittest discover -s dev/tests -v
node --test dev/tests/test_viewer.cjs
```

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
