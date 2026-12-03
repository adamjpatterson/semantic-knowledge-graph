# Repository guidance

Read `KNOWLEDGE.ttl` before substantive repository work. Use its source links to consult the relevant files for implementation details and verification.

Development tooling, tests, and maintenance instructions are agent-managed in `dev/`.
Read `dev/maintenance.md` when maintaining the project. Keep maintenance details
there; keep the main README focused on users. Use `dev/.venv` for development
dependencies and tests rather than installing into the user’s active environment.
