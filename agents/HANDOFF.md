# Agent handoff contract

Pass artifacts and references, not assumed shared memory. Use stable paths or identifiers and versions; restrict access to authorized recipients. If information is unavailable, say so.

## Routing and review checklist

- [ ] The `scientific-architect-lead` defines the objective, intended use, acceptance criteria, risk, and human decision owner; routes a bounded task and minimum necessary context to the relevant roles.
- [ ] Route chemical, VOC/exposure, spatial-temporal interpretation, or molecular modeling to `chem-exposure-biophysics-specialist`; evidence maps and knowledge structure to `knowledge-and-evidence-synthesizer`; data, cohort stewardship, and pipelines to `data-and-pipeline-engineer`; and interactive interfaces to `workbench-and-ui-builder`. Use multiple roles when needed.
- [ ] Each specialist returns versioned deliverables and a completed handoff record, including caveats, quarantines, checks, and pending gates.
- [ ] The `adversarial-qa-and-provenance-auditor`, independently of the builder, reviews the returned artifacts and handoff, records findings and checks not run, and returns unresolved issues to the responsible role. Re-review corrected artifacts as needed.
- [ ] The architect confirms acceptance criteria and audit findings are resolved or explicitly escalated. Completion does not imply a human approval: obtain and record the required HITL decisions before the relevant release or use.

## Handoff record

1. **Task and owner:** objective, scope, producing role, receiving role, and date.
2. **Inputs and provenance:** source identifiers, versions, access restrictions, methods, and relevant transformations or links to a reproducible manifest.
3. **Artifacts and checks:** paths or identifiers, versions, commands and results actually run, plus checks not run.
4. **Evidence and interpretation:** observed evidence, deterministic results, model estimates, and inferences separately, each linked to its support.
5. **Limits and risks:** assumptions, applicability, uncertainty bounds and method or why unavailable, missingness, conflicts, quarantined items and reasons.
6. **Decision and next action:** open questions, requested action and responsible role, named human reviewer, gate status (pending, approved, rejected, or not applicable with rationale), and a reference to any recorded decision.

## Review gates

- Before consequential scientific, hazard, exposure, or model claims are released or used for decisions, a qualified human reviews evidence, applicability, uncertainty, and unresolved conflicts.
- Before sensitive cohort data or participant-level artifacts leave their authorized environment, the responsible human confirms consent, access, and disclosure requirements. If authorization is unclear, stop and quarantine.
- Before a workbench or pipeline is deployed for consequential use, a human owner reviews validation, known limitations, and intended use.

An agent may prepare a recommendation but cannot approve its own HITL gate. Pending or rejected gates block the relevant release or use. Record the decision and any conditions; route unresolved issues back to the responsible role.
