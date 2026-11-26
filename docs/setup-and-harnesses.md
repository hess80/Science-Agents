# Setup and agent harnesses

A harness is the combination of client, instructions, skills, tools, permissions, and context used for a task. It does not by itself guarantee isolation, tool restrictions, or human approval.

## Local setup

Clone this repository, read [`AGENTS.md`](../AGENTS.md), and run the [quick start](../README.md#quick-start). The agent files live in `agents/`; the local [skill index](../skills/INDEX.md) is currently empty. The agents bind to skills in a separate, pinned Skills-Repo revision. Follow the quick start to obtain that revision and copy each needed skill directory, including its references, into the client-specific skill directory.

For a project, install selected `agents/*.agent.md` files in `.github/agents/` for GitHub Copilot or `.claude/agents/` for Claude Code. Put the shared rules in the project's `AGENTS.md`; for Claude Code also provide a `CLAUDE.md` pointing to them. Review and merge with existing instructions rather than overwriting them. Configure tool access in the client and project environment: the role boundaries and skill bindings are instructions, not enforced permissions or automatic skill loading. If a client cannot discover a role or skill, provide its file as explicit context.

## Skills and roles

Use the same skill directory in any compatible harness; keep its general procedure, references, and applicability limits together. Install or provide it independently of the role, and record its source revision. Bindings in agent files identify intended skills, not a guarantee that a client will load them. Consult the client's documentation for invocation and discovery.

Invoke a role when its focused context, responsibilities, or review perspective is useful:

| Agent | Typical task |
| --- | --- |
| `scientific-architect-lead` | Scope, architecture, tracer bullets, and routing |
| `chem-exposure-biophysics-specialist` | Chemical, exposure, spatial-temporal, and biophysical analysis |
| `knowledge-and-evidence-synthesizer` | Source-traceable evidence and knowledge structures |
| `data-and-pipeline-engineer` | Cohort stewardship and reproducible data pipelines |
| `workbench-and-ui-builder` | Research interfaces and scientific presentation |
| `adversarial-qa-and-provenance-auditor` | Independent challenge of deliverables, provenance, and checks |

For example, ask the architect for a bounded task and handoff, provide that record to the pipeline engineer, then give the resulting artifacts and handoff to the auditor. Select the corresponding role in your client or explicitly provide its definition; do not assume one role automatically calls another. Use a separate review session or context when available, and do not have the builder audit its own work. If the harness cannot isolate contexts, disclose that limitation and arrange independent human review where needed. Neither a separate context nor an agent audit replaces a required human decision. Use the [handoff checklist](../agents/HANDOFF.md) to record routing, findings, and gates.

## Team and research project conventions

Keep reusable methods in skills. Put project-specific paths, thresholds, permissions, and source rules in versioned project instructions or a referenced project context document. Pass that document and only the authorized inputs needed for the task to each role. For example, a project can maintain the following in its root `AGENTS.md` or a linked `docs/agent-context.md`:

```markdown
# Project agent context
- Issues and decisions: [team-defined issue location]; [decision-record path]
- Documentation and outputs: [documentation path]; [approved artifact location]
- HITL: [named reviewer or role]; [project-specific triggers/thresholds];
  [where decisions are recorded]
- Provenance: [required source identifiers, versions, dates, methods, and
  transformation records]; [manifest location]
- Data governance: [authorized environments and recipients]; [quarantine location];
  [consent and retention rules]
```

Replace the bracketed fields before use; they are prompts for project owners, not defaults. A team should agree on these conventions, keep them current, and review changes to shared agent and skill versions. Do not copy sensitive records or credentials into instructions. A project may add stricter gates, but must not weaken the shared requirements for consequential claims, sensitive data releases, or deployment. If a threshold, authorization, provenance, or reviewer is unknown, stop or quarantine the affected work and escalate rather than inventing a value. Record uncertainty bounds and their method when supported, or explain why unavailable.

Pass project conventions as context or explicit inputs; do not hardcode a project's issue paths, thresholds, datasets, or endpoints into a shared skill. Record the instructions and skill versions used alongside the artifact, and preserve the evidence, deterministic computations, caveats, and review decisions in the handoff.

## Validate before pushing

From the root of this repository, run:

```sh
python3 scripts/validate.py
```

Fix reported errors and rerun before pushing. The script checks required frontmatter and sections in agent and skill definitions; it does not validate scientific claims, enforce permissions, or verify external skill installation. The pull-request workflow also runs this check and the validator's tests.
