# Skill evaluations

These are shared, synthetic construction cases for the Codex and Claude Code packages.
They complement the software tests in `tests/`; they do not establish that graph
structure improves reasoning. No evaluation runs or grades have been recorded.

The initial workflow follows the [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills).
`evals.json` records prompts, inputs, and human-readable expected outcomes.
Detailed assertions will follow review of the first outputs. These cases are
not an exhaustive definition of a good graph.

## First iteration: construction

Start with one agent and compare the current skill against the original minimal
prompt. Use a fresh session and isolated working directory for every run. Keep
the model, reasoning setting, tool access, and source materials the same. Do not
run inside this repository, where development context or installed skills might
influence the baseline.

For each case, copy its listed input files into `materials/`, keeping their
basenames. Supply only the case prompt, input materials, and relevant skill
instructions to the construction agent. Keep this document and expected outcomes
out of its context.

- **Current skill:** install or supply the selected package, then invoke it with
  the case prompt. Use `$semantic-knowledge-graph-codex` in Codex or
  `/semantic-knowledge-graph-claude-code` in Claude Code.
- **Minimal prompt baseline:** do not make the skill available. Use the original
  prompt below, replacing `[resource]` with the same file or directory used in
  the case. This compares instruction packages; it is not a pure test of graph
  structure.

```text
Construct a single, self-contained, connected semantic knowledge graph of [resource], optimized for AI reasoning, using Turtle format. Save it to KNOWLEDGE.ttl.
```

Save outputs and transcripts in a workspace outside the installable packages,
for example `../semantic-knowledge-graph-eval-workspace/iteration-1/`. Give each
case separate `current-skill/` and `minimal-prompt/` run directories. Record the
repository commit, package, model, reasoning setting, client version, exact
prompt, duration, and token counts when available. Mark unavailable measurements
as unavailable rather than estimating them. Preserve outputs before grading.

After construction, apply the same structural validator to both outputs as a
reviewer-side check. Record parse and resource-connectivity results separately
from semantic review. A baseline need not run validation itself to be assessed
by the same checks. Request visualization only as a separate task.

Review anonymously labelled outputs against each case's expected outcome. Look
for important relationships, qualifications, interpretable descriptions, and
useful source references. Do not require particular predicates, node counts,
or hierarchies. Record specific evidence and omissions; avoid relying only on
an overall score. Discuss results before changing the prompt. Add assertions
for demonstrated, observable needs, then repeat on the other agent.

## Separate follow-up: reasoning

Construction quality and downstream reasoning are different questions. A later
comparison should give fresh sessions identical questions under three conditions:
original materials, a graph, and concise prose expressing the graph's information.
Keep source access and instructions consistent, and record retrieval activity.
Check that the prose preserves the graph's substantive information so omissions
do not masquerade as an effect of representation. Report differences in input
length rather than assuming equal context cost.

Ask questions requiring relationships across concepts and questions requiring
supporting detail. Judge correctness and evidence alongside time and available
token measurements. Keep answer keys out of the answering sessions. This stage's
questions and grading rubric are not defined yet.

These three cases are development cases. Before tuning repeatedly against them,
reserve new, unseen resources for checking generalization. Small initial runs
are exploratory evidence, not statistical proof of a reasoning benefit.
