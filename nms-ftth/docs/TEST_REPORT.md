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
