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
