# Changelog

## v0.1.0-dev — 2026-11-30 — S0-002-G (partial)
- Record owner Proxmox host headline capacity and PBS existence; conditional resource assessment, no sizing change.
- Update preflight gates, handover, checkpoint and bootstrap validation; provisioning, backup restore and device audit remain pending. No runtime/production changes.

## v0.1.0-dev — 2026-11-30 — S0-002-F (partial)
- Accept ADR-016 per owner choice: dedicated QEMU/KVM VM with Docker Compose, planning only.
- Add VM deployment runbook and staged preflight, access, acceptance, backup and rollback gates.
- Synchronize pending audit and tests; no provisioning, installation, runtime, schema or production changes.

## v0.1.0-dev — 2026-11-30 — S0-002-E (partial)
- Record LXC, CPU/NUMA affinity and main Apache document root; distinguish risk from proven exposure.
- Propose dedicated QEMU/KVM VM preserving Compose, pending owner approval; no guest, service, privilege or network changes.
- Update checkpoint and evidence tests; no runtime, migrations or dependencies.

## v0.1.0-dev — 2026-11-30 — S0-002-D (partial)
- Record cgroup v2 snapshot, ext4 and Apache2 port ownership; retain existing sizing and propose loopback Nginx coexistence.
- Identify possible web-root source exposure; add read-only verification and preserve all production services.
- Update checkpoint and documentation tests; no runtime, dependencies, migrations or server changes.

## v0.1.0-dev — 2026-11-30 — S0-002-C (partial)
- Record owner dedicated/expandable host, fresh database plan, four physical OLT units; distinguish proposed identifiers from verified device identities.
- Narrow remaining infrastructure gates; retain current resource audit and no production changes.
- Synchronize checkpoint and documentation tests; no runtime files or dependencies added.

## v0.1.0-dev — 2026-11-30 — S0-002-B
- Record owner Ubuntu audit; correct CPU assumption, document RAM/storage and port conflict.
- Propose bounded pilot sizing and historical retention; add read-only follow-up commands and unresolved gates.
- Update checkpoint/tests without runtime, schema, device or deployment changes.

## v0.1.0-dev — 2026-11-30 — S0-002-A
- Record three owner-reported EPON OLT model/firmware combinations and distinguish external documentation from runtime evidence.
- Add MASTER_PROMPT.md as repository entry point (not original verbatim), synchronize project docs and acceptance checks.
- No driver, migration, dependency or production changes; environment/capacity assessment remains in progress.

## v0.1.0-dev — 2026-11-29 — S0-001
- Initialize repository structure, master specification, engineering rules, architecture, conceptual data model, draft API contract and roadmap.
- Add draft environment template, secret exclusions, safe local environment audit and bootstrap tests.
- Record baseline dependency decisions, known risks, test report and handover. No app runtime, migrations, package installs or production changes.
- Correct bundle checkout portability: include HEAD and specify main in clone instructions after detecting initial checkout error.

## S0-003-A — 2026-11-30
Owner approved parallel isolated development; scaffold and candidate dependency manifests added, S0-002-G remains open. No lockfiles, migrations, runtime dependencies or production changes. Runtime blocked; see TEST_REPORT.md and DEVELOPMENT.md.
