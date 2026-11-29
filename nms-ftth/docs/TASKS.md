# Tasks

| Task | Status | Acceptance criteria / next action |
|---|---|---|
| S0-001 | DONE | Required docs and module reservations created; audit syntax/smoke and 7 bootstrap tests passed; Git checkpoint delivered. No runtime or production validation in scope. |
| S0-002 | IN_PROGRESS | Batch A: three OLT model/firmware combinations recorded. Batch B: Ubuntu audit and preliminary capacity model recorded. Batch C (partial): dedicated expandable server, no existing NMS DB and four physical OLT units recorded. Continue S0-002-C: virtualization/cgroups, filesystem, port owner, CCR2004 audit, per-unit PON/ONU counts and backup summary; live SNMP/REST remains unverified. |
| S0-003 | TODO | Laravel/Vue environment scaffold in isolated workspace, resolve and commit dependency lockfiles; build/test. |
| S0-004 | TODO | Docker Compose and config, pinned images, isolated DB/Redis/Reverb, health checks and connection tests. |
| S0-005 | TODO | Mock device integration, production exclusion, test fixtures and CI/bootstrap validation. |
| S1–S8 | TODO | Decompose each sprint from ROADMAP.md before implementation. |

Status vocabulary: TODO / IN_PROGRESS / BLOCKED / IMPLEMENTED / TESTED / DONE. DONE requires recorded acceptance. No downstream task may assume production verification from S0-001.
