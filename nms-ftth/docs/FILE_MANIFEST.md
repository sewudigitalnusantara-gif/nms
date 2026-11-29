# File manifest — S0-002-C

All paths relative to repository root.

| Path | Purpose |
|---|---|
| MASTER_PROMPT.md | Master V1.0 entry point and operational addendum (not verbatim original) |
| AGENTS.md | Engineering rules |
| README.md | Entry, audit/test instructions |
| .env.example | Inactive draft settings |
| .gitignore | Secret/generated data exclusions |
| docs/PROJECT_SPEC.md | Master V1.0 scope |
| docs/ARCHITECTURE.md | Module/flow design |
| docs/DATABASE.md | Conceptual schema |
| docs/API_CONTRACT.md | Draft contract |
| docs/ROADMAP.md | Sprint sequence |
| docs/PROJECT_STATE.md | Current checkpoint |
| docs/TASKS.md | Task statuses |
| docs/FILE_MANIFEST.md | File inventory |
| docs/CHANGELOG.md | Batch history |
| docs/DECISIONS.md | ADRs and source references |
| docs/HANDOVER.md | New-chat continuation |
| docs/KNOWN_ISSUES.md | Risks/blockers |
| docs/TEST_REPORT.md | Actual tests |
| docs/DEPLOYMENT.md | Deployment gates |
| docs/ENVIRONMENT_AUDIT.md | Safe audit runbook |
| docs/CAPACITY_ASSESSMENT.md | Owner server audit and preliminary resource/retention model |
| docs/OLT_INVENTORY.md | Owner inventory, evidence and compatibility gaps |
| scripts/environment-audit.sh | Read-only local audit |
| tests/test_bootstrap.py | Python unittest bootstrap checks |
| app/Modules/{Customer,PPPoE,MikroTik,OLT,Topology,Monitoring,Outage,RemoteConsole,Notification,Ticketing,NetworkMap,System}/.gitkeep | 12 reserved modules, no implementation |
| docker/.gitkeep | Reserved for Compose configuration |

No composer.json, package.json, lockfiles, migrations, runtime code or Compose files in this batch. Git bundle and ZIP are delivery artifacts outside the tracked tree.
