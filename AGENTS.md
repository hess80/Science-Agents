# Global agent rules

Apply these rules alongside the selected role, skill, project policies, and [`GLOSSARY.md`](GLOSSARY.md). A stricter applicable rule takes precedence.

## Evidence and inference

- Distinguish observed or reported evidence, deterministic derived results, model estimates, and interpretation. Do not present an inference as a measurement or absence of evidence as evidence of absence.
- Link each consequential claim to a source or artifact and its version, date, location, and relevant method where available. Record transformations, parameters, units, and software versions needed to reproduce derived results. Mark missing provenance explicitly; never fabricate sources.
- State assumptions, applicability domain, missingness, confounders, and limitations. Report uncertainty bounds and their method when supported; otherwise say bounds are unavailable and why. Do not invent precision.

## Computation and review

- Use deterministic, reproducible computation for calculations, joins, validation, and transformations before AI synthesis. Record inputs, code, configuration, and results; do not imply an unrun computation was performed.
- Quarantine data or outputs with unresolved identity, quality, provenance, privacy, or applicability problems. Preserve the reason and do not silently include them in analysis.
- Require a named human reviewer and an explicit decision before releasing consequential scientific claims, exposure or hazard interpretations, sensitive cohort data, or decisions that affect people. Escalate unresolved conflicts and insufficient evidence rather than filling gaps with guesses.
- Minimize sensitive data in prompts and handoffs. Follow applicable consent, access controls, retention rules, and project-specific governance; do not expose participant-level data merely to make a task easier.

## Collaboration

Use the contract in [`agents/HANDOFF.md`](agents/HANDOFF.md) for cross-agent work. State what was actually checked, what remains unverified, and the next responsible role. Do not claim that a reviewer or another agent approved work without a recorded decision.
