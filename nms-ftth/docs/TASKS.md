# Tasks

| Task | Status | Acceptance criteria / next action |
|---|---|---|
| S0-001 | DONE | Required docs and module reservations created; audit syntax/smoke and 7 bootstrap tests passed; Git checkpoint delivered. No runtime or production validation in scope. |
| S0-002 | IN_PROGRESS | Batch A: three OLT model/firmware combinations recorded. Batch B: Ubuntu audit and preliminary capacity model recorded. Batch C (partial): dedicated expandable server, no existing NMS DB and four physical OLT units recorded. Batch D (partial): cgroup v2 values, ext4, Apache2 TCP 80 and no listeners TCP 443/8080 recorded. Batch E: LXC, affinity and main Apache DocumentRoot confirmed. Batch F: owner approves new QEMU/KVM VM with Docker Compose for planning only; VM runbook added. Batch G (partial): host headline capacity and PBS existence recorded; conditional sizing assessment. Continue S0-002-G preflight closure: CPU/KVM/peak load/commitments, eligible storage/ISO, approved network identity, PBS datastore/access/capacity, old checkout isolation, CCR2004 audit and per-unit firmware/PON/ONU counts; live SNMP/REST remains unverified. VM creation requires separate approval. |
| S0-003 | IN_PROGRESS | Owner approved parallel isolated development. A: source scaffold implemented; PHP syntax and static checks only. B: BLOCKED pending Composer, PHP extensions and registry access; resolve and commit lockfiles, build, typecheck, PHPUnit and HTTP/browser smoke. |
| S0-004 | TODO | Docker Compose and config, pinned images, isolated DB/Redis/Reverb, health checks and connection tests. |
| S0-005 | TODO | Mock device integration, production exclusion, test fixtures and CI/bootstrap validation. |
| S1–S8 | TODO | Decompose each sprint from ROADMAP.md before implementation. |

Status vocabulary: TODO / IN_PROGRESS / BLOCKED / IMPLEMENTED / TESTED / DONE. DONE requires recorded acceptance. No downstream task may assume production verification from S0-001.
