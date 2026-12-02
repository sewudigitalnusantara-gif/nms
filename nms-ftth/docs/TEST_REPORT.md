# Test report — S0-001

Date: 2026-11-29 (Asia/Jakarta); executed in isolated ChatGPT Linux workspace, not ISP Ubuntu server. Python 3.13.5, Git 2.47.3. No installed Composer/Docker executable in workspace. No network target contacted by audit script.

| Test | Expected | Actual |
|---|---|---|
| Required documents | All 19 required/bootstrap docs/config files nonempty | PASS |
| Module reservations | 12 specified paths tracked via .gitkeep | PASS |
| Safe env defaults | Device writes/integration/remote/mock/demo disabled, secrets blank, limit 1 | PASS |
| Ignore patterns | Secret/local exclusions present | PASS |
| Bash syntax | Exit 0 | PASS |
| Audit smoke | Sections and completion; exit 0, no stderr | PASS |
| Listening ports | No addresses in emitted rows | PASS (TCP rows observed; UDP path not observed) |

Actual command `python3 -m unittest discover -s tests -v`: 7 tests, OK (0.625 s on initial run). `bash -n scripts/environment-audit.sh`: exit 0. Additional `git check-ignore .env .env.local .local/environment-audit.txt backups/example.sql`: paths ignored; `.env.example` not ignored (expected exit 1). Standalone audit completed and reported local ports without addresses. Tests are limited to repository/bootstrap behavior; no proof of security against arbitrary hostile local tooling. No errors found in tested scope. Actual production host, REST/TLS/permissions, SNMP/OLT, DB, Redis, Reverb, dependency resolution, UI, runtime, performance and security integration tests NOT RUN; no application scaffold or Docker Compose exists. S0-001 acceptance covers only this bootstrap scope.

Packaging test initially found that a bundle containing only `main` did not automatically check out HEAD with the local Git default branch. Corrected delivery by including HEAD and documenting explicit `--branch main`. Reverify bundle, clone and ZIP after correction; packaging status confirmed in delivery checkpoint. Second pre-commit bootstrap run: 7/7 PASS (0.606 s). No production impact.

## S0-002-A — 2026-11-30

Executed in isolated Linux workspace, using clone of S0-001 bundle. `bash -n scripts/environment-audit.sh`: exit 0. `python3 -m unittest discover -s tests -v`: 9/9 PASS (0.638 s). Seven existing bootstrap checks passed; two additional documentation checks validate exact owner inventory rows with UNVERIFIED runtime status and S0-002-A checkpoint continuity. Required-document check now includes MASTER_PROMPT.md and OLT_INVENTORY.md. `git diff --check`: exit 0. No failures in this run. Checkpoint-specific assertions must be reviewed when advancing the task; they are not device integration tests.

No production target contacted. Ubuntu owner audit, MikroTik REST, SNMP v3 authentication, HIOSO/Fujitomo SNMP availability, vendor MIB/optical readings, SSH, capacity measurement, and application/runtime integration are NOT RUN. The master prompt entry point is an index/addendum rather than an exact original transcript. S0-002 remains IN_PROGRESS; batch A only records evidence.

## S0-002-B — 2026-11-30

Source: clone of delivered S0-002-A Git bundle; tests in isolated Linux workspace, not owner server. Owner audit timestamp 2026-11-29T18:15:59Z recorded as supplied evidence, not developer-executed test. `bash -n scripts/environment-audit.sh`: exit 0. `python3 -m unittest discover -s tests -v`: 11/11 PASS (0.591 s); previous OLT inventory and bootstrap checks retained, checkpoint assertions advanced, two new tests verify owner server evidence and illustrative service budget/optical row calculations. `git diff --check`: exit 0. No failures observed. No new executable runtime code.

Not run: follow-up commands on owner server, virtualization/cgroup verification, port owner, existing DB, MikroTik, OLT/SNMP, Compose/runtime, memory/CPU/IO/load/security testing. Capacity figures are proposals, not measurements of NMS. No packages or production configurations changed.

## S0-002-C (partial) — 2026-11-30

Source: clone of delivered S0-002-B bundle at 118324fc3fd7319b31e1ebf03445bb569296857f. Executed in isolated Linux workspace. `bash -n scripts/environment-audit.sh`: exit 0. `python3 -m unittest discover -s tests -v`: 13/13 PASS (0.600 s). Previous 11 checks retained; two new checks verify owner infrastructure confirmations and physical OLT counts, including distinction between proposed identifiers and actual hostnames. `git diff --check`: exit 0. No failures observed. No runtime code or dependencies added.

Not run: owner host follow-up, effective cgroups, filesystem/port ownership, DB provisioning and backup/restore, CCR2004 REST, per-unit OLT firmware/ONU/PON verification, SNMP, application runtime and load/security tests. Owner statements are inventory inputs, not independent tests. No package installation, resource resize, or production configuration changes. S0-002 remains IN_PROGRESS.

## S0-002-D (partial) — 2026-11-30

Source: clone of S0-002-C at ba336d80827e39482e7a16fd1baa81f92304ce29. Isolated Linux workspace. `bash -n scripts/environment-audit.sh`: exit 0. `python3 -m unittest discover -s tests -v`: 15/15 PASS (0.583 s); previous 13 checks retained, checkpoint advanced, two new checks verify recorded cgroup/filesystem/listener evidence, arithmetic and proposed deployment safeguards in documentation. `git diff --check`: exit 0. No failures observed. These are document/bootstrap checks, not validation of host security or runtime deployment.

Not run: independent host verification, virtualization detection, effective resource limit checks, Apache served-path checks, Docker, application runtime, DB/backup/restore, MikroTik REST, OLT SNMP, load/security tests. No production access or configuration changes.

## S0-002-E (partial) — 2026-11-30

Source: clone of S0-002-D at 0e8f9e8f4badd6dd18a3d0e2936c3b1285481fc0. Isolated workspace. `bash -n scripts/environment-audit.sh`: exit 0. `python3 -m unittest discover -s tests -v`: 17/17 PASS (0.575 s); previous 15 checks retained, checkpoint advanced, two new checks validate recorded LXC/affinity/document-root evidence and proposed VM/security gates. `git diff --check`: exit 0. Initial ad hoc Python edit invocation had an indentation error before file changes; corrected, all checks passed. No runtime code/dependencies added.

Not run: independent guest/host verification, effective host limits, actual HTTP exposure/alias isolation, VM creation, Docker, Laravel, DB/backup/restore, MikroTik REST, OLT SNMP, load/security tests. No production access or changes. S0-002 remains IN_PROGRESS.

## S0-002-F (partial) — 2026-11-30

Source: clone of S0-002-E at 750526c4d8d2ee3d9e03e30192709ff93d871f51. Isolated workspace. `bash -n scripts/environment-audit.sh`: exit 0. `python3 -m unittest discover -s tests -v`: 19/19 PASS (0.585 s); previous 17 checks retained with current checkpoint/ADR assertions updated; two added checks verify planning-only VM runbook and isolation/rollback documentation. `git diff --check`: exit 0 before recording report. No errors observed. No application code, migrations or runtime dependencies added.

Not run: Proxmox capacity/preflight, VM creation, guest audit, Docker, Laravel, DB/backup/restore, HTTP exposure/access isolation, CCR2004 REST, OLT SNMP, load/security tests. Documentation assertions do not prove live security or performance. No production access or configuration changes. S0-002 remains IN_PROGRESS pending remaining audit and separate execution authorization.

## S0-002-G (partial) — 2026-11-30

Source: clone of S0-002-F at fe73e21f38a72fabbe183f09d8c1df232db0c745. Isolated Linux workspace. Owner-reported Proxmox snapshot and PBS availability are inventory evidence, not developer-executed host tests. `bash -n scripts/environment-audit.sh`: exit 0. First bootstrap run: 20/21 passed, one failure because updated PROJECT_STATE.md omitted the OLT_INVENTORY.md reference; restored reference without weakening the test. Re-run `python3 -m unittest discover -s tests -v`: 21/21 PASS (0.909 s). Two additional tests validate exact reported host fields, conditional sizing arithmetic and preflight authorization gates. `git diff --check`: exit 0. No runtime code, migrations or dependencies added.

NOT RUN: independent host capacity/peak/commitment checks, KVM support, storage/media/ISO eligibility, network identity, PBS connectivity/backup/restore, VM creation, Docker, Laravel, DB, Apache exposure/isolation, CCR2004 REST, OLT SNMP, load/security tests. No host or production access or changes. S0-002 remains IN_PROGRESS; no rollback required.

## S0-003-A (partial) — 2026-11-30

Source: clone S0-002-G at b46a5cb05f87e6b3b70ded4ef2277113c0718df3. Owner explicitly approved parallel isolated development. Runtime observed: PHP 8.4.24, Node 22.16.0, npm 10.9.2, Git 2.47.3. Composer and Docker not found. `php -m` lacked curl, dom, mbstring, SimpleXML, XML and XMLWriter among required extensions; PDO present but no PDO driver listed. Registry probes to repo.packagist.org and registry.npmjs.org failed DNS (curl exit 6). Offline npm resolution (`npm install --offline --package-lock-only --ignore-scripts --no-audit --no-fund`) failed ENOTCACHED for @inertiajs/vite. No locks generated or installed dependencies.

- `python3 -m unittest discover -s tests -v`: 26/26 PASS (0.761 s initial full run), retaining all 21 previous checks and adding five static checks. Includes `php -l` for 12 PHP entry/source/test files; all passed. This is static/bootstrap evidence only.
- `php artisan --version`: FAIL (exit 255; missing vendor/autoload.php). No Laravel boot verified.
- `npm run build`: FAIL (exit 127; vite not found). `npm run types:check`: FAIL (exit 127; vue-tsc not found). No browser or compiled frontend verified.
- NOT RUN: Composer validate/resolve/check-platform-reqs/audit, npm audit, four PHPUnit feature tests, route list, HTTP smoke, frontend browser checks, DB/Redis/Reverb/Docker, hardware integration, backup/restore/security/load tests. No host or production access, no migrations.

Next: resolve dependencies in connected isolated development environment, commit real locks, run all acceptance checks per DEVELOPMENT.md. S0-003 remains IN_PROGRESS, S0-003-B blocked here; S0-002 remains IN_PROGRESS. No production rollback required.
