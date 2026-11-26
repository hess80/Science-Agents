# Science Agents

Reusable scientific and engineering practices for Joseph Hess, PhD's work across computational science, scientific informatics, and research technology.

## Architecture

- [`AGENTS.md`](AGENTS.md) defines shared operating rules; [`CLAUDE.md`](CLAUDE.md) points Claude Code to them.
- [`agents/`](agents/) contains six role definitions. They coordinate through the artifact contract in [`agents/HANDOFF.md`](agents/HANDOFF.md); a human remains responsible for consequential decisions.
- [`skills/`](skills/INDEX.md) holds reusable, task-specific procedures that any suitable agent can use. Agents describe roles; skills describe repeatable methods. The index starts empty: the template is not an implemented skill.
- [`GLOSSARY.md`](GLOSSARY.md) standardizes terminology; [`SCOPE.md`](SCOPE.md) distinguishes v1 from later work.
- [`scripts/validate.py`](scripts/validate.py) checks the structure of agent and skill definitions. A pull-request workflow runs the same check.

## Quick start

Clone this repository and read the shared rules. To use definitions in another project, copy the relevant files into that project's working tree and adapt them to its policies:

```sh
git clone https://github.com/hess80/Science-Agents.git
cd Science-Agents
python3 scripts/validate.py
```

For **GitHub Copilot** repository custom agents, copy the desired `agents/*.agent.md` files into the target repository's `.github/agents/` directory. For **Claude Code** project subagents, copy those files into its `.claude/agents/` directory. Copy `AGENTS.md` to the project root for the shared rules; for Claude Code also copy `CLAUDE.md`. Review tool permissions and project instructions before use. Availability and invocation depend on the client and its configuration; copying files alone does not orchestrate agents.

For example, ask the architect to frame a problem and produce a handoff, then pass that handoff to the pipeline engineer and finally to the auditor. In a client without custom-agent support, supply the relevant role definition and `AGENTS.md` as context explicitly. Human review is required at the gates in the handoff contract.

To create a skill, copy [`skills/SKILL.md`](skills/SKILL.md) into `skills/<category>/<skill-name>/SKILL.md`, replace its placeholders, and add it to the index. To install an implemented skill in a target project, copy its whole `<skill-name>/` directory into `.github/skills/` for Copilot or `.claude/skills/` for Claude Code. Consult the client's current documentation for discovery and invocation details. Run `python3 scripts/validate.py` after changes.
