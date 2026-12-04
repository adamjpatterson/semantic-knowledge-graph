# Client observations

Read when investigating client installation or instruction-file loading. These
earlier observations describe particular versions; they do not establish current
compatibility. Check current behavior before changing instructions based on them.

## Claude Code

An earlier check with Claude Code 2.1.287 found that a `CLAUDE.md` containing `@prefix`
loaded normally when no file named `prefix` existed. When a file with that name was
present alongside it, Claude Code imported its contents. This is a potential filename
collision, not evidence that Turtle always fails to load. `@base` and language tags were
not tested.

In a check with Claude Code 2.1.332, an `@KNOWLEDGE.ttl` line in `CLAUDE.md` loaded
nothing, while the same import of a `.txt` copy loaded its contents. That version appears
to import only files with recognized text extensions, excluding `.ttl`; the [Claude Code
memory guide](https://code.claude.com/docs/en/memory) does not document such a
restriction, so other versions may differ. Importing the graph under an extension that
loads would expose its directives to the same parsing, because imported files can
themselves import other files.

## OpenCode

The automated package checks verify metadata, local links, and equality of the
shared tools and viewer. They do not run OpenCode or verify skill invocation or
instruction-file loading. The project-level installation prompt in
[the OpenCode guide](../docs/opencode.md#project-level-installation) was manually
reported to work on November 29, 2026. The user-level prompt follows the same method
with a different destination and has not been separately tested. The OpenCode version
and model were not recorded; skill invocation and graph construction were not verified
as part of this installation check.
