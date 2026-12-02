# File manifest — S0-003-A

All paths relative to repository root.

| Path | Purpose |
|---|---|
| MASTER_PROMPT.md | Master V1.0 entry point and operational addendum (not verbatim original) |
| AGENTS.md | Engineering rules |
| README.md | Entry, audit/test instructions |
| .env.example | Runtime template; local overrides in DEVELOPMENT.md |
| .gitignore | Secret/generated data exclusions |
| docs/PROJECT_SPEC.md | Master V1.0 scope |
| docs/ARCHITECTURE.md | Module/flow design |
| docs/DATABASE.md | Conceptual schema |
| docs/API_CONTRACT.md | Draft external contract; dev routes recorded |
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
| docs/VM_DEPLOYMENT_RUNBOOK.md | Approved VM architecture, preflight, staged execution and rollback plan |
| docs/ENVIRONMENT_AUDIT.md | Safe audit runbook |
| docs/CAPACITY_ASSESSMENT.md | Owner server audit and preliminary resource/retention model |
| docs/OLT_INVENTORY.md | Owner inventory, evidence and compatibility gaps |
| scripts/environment-audit.sh | Read-only local audit |
| tests/test_bootstrap.py, tests/test_scaffold.py | Python unittest bootstrap/static checks |
| app/Modules/{Customer,PPPoE,MikroTik,OLT,Topology,Monitoring,Outage,RemoteConsole,Notification,Ticketing,NetworkMap,System}/.gitkeep | 12 reserved modules; System foundation controller added |
| docker/.gitkeep | Reserved for Compose configuration |

| docs/DEVELOPMENT.md | Isolated setup and runtime acceptance gates |
| composer.json, package.json, .nvmrc | Candidate dependency constraints |
| artisan, public/index.php | Laravel entry points |
| bootstrap/app.php, bootstrap/providers.php | Routing, middleware and providers |
| app/Providers/AppServiceProvider.php | Application provider, no collectors |
| app/Http/Middleware/HandleInertiaRequests.php | Inertia middleware |
| app/Modules/System/Http/Controllers/FoundationController.php | Development-only page |
| routes/web.php | Development route |
| config/app.php, config/nms.php | UTC, application and safe integration flags |
| vite.config.ts, tsconfig.json | Build and typecheck configuration |
| resources/views/app.blade.php | Inertia root document |
| resources/js/app.ts, resources/js/pages/Foundation.vue, resources/css/app.css | Vue page and Tailwind styles |
| phpunit.xml, tests/TestCase.php, tests/Feature/FoundationTest.php | Feature test suite (not run) |
| bootstrap/cache/.gitignore, storage/{app/private,app/public,framework/cache/data,framework/sessions,framework/views,logs}/.gitignore | Writable directory reservations |

No lockfiles, migrations, installed runtime dependencies or Compose files yet. Git bundle and ZIP are delivery artifacts outside tracked tree.
