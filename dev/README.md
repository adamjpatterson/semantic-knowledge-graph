# Agent-managed development

All content here is managed by agents/LLMs for agent use, rather than human
consumption. These instructions apply across clients and sessions.

Start with root [AGENTS.md](../AGENTS.md) and the [graph catalog](../KNOWLEDGE.ttl).
Use the catalog to select relevant modules and definition dependencies, then inspect
current source files. Read development material according to the task:

| Task | Read |
| --- | --- |
| Set up or repair the environment | [Environment](maintenance.md#environment) |
| Change skill packages or shared artifacts | [Authoritative sources](maintenance.md#authoritative-sources) |
| Verify changes or prepare to push | [Verification](maintenance.md#verification) |
| Update the repository graph | [Graph maintenance](maintenance.md#repository-graph-maintenance) |
| Commit, tag, or hand off work | [Commit, version, and handoff](maintenance.md#commit-version-and-handoff) |
| Investigate a regression or extend coverage | [Tests](tests/README.md) and relevant test/source files |
| Investigate client installation or context loading | [Client observations](client-observations.md), then current client behavior |

`build.py` and tests provide executable checks. Fixtures are synthetic test inputs.
`.venv` and caches are local execution artifacts, not reading material. Keep this
index as navigation; maintain operational details in the linked files.
