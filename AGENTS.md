# Repository guidance

Read the `KNOWLEDGE.ttl` catalog before substantive repository work. Select and
read the topic graphs relevant to the task, along with their declared definition
dependencies. Do not load every module automatically. Follow their source links
for implementation details and verify claims against the current files.

Development tooling, tests, and maintenance instructions are agent-managed in `dev/`.
For maintenance, read `dev/README.md` and `dev/maintenance.md`. These instructions
apply to any development agent, regardless of the client running it.

Keep maintenance details in `dev/` and the main README focused on users. Use
`dev/.venv` for development dependencies and tests rather than installing into the
user's active environment.
