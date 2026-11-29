# Architecture decisions

Tanggal: 2026-11-29. ACCEPTED = explicit owner requirement; PROPOSED = implementation choice pending validation, not a change to owner stack.

| ID | Status | Decision / rationale |
|---|---|---|
| ADR-001 | ACCEPTED | Modular monolith Laravel/Vue/Inertia; avoid microservices; small team maintainability. |
| ADR-002 | ACCEPTED | Read-only first, no production writes without approval, separate credentials. |
| ADR-003 | PROPOSED | Laravel 13.x + PHP 8.4.x, Vue 3 + Inertia 3 + Tailwind 4; TS 5.x candidate, use official Vue starter kit version constraints if compatible. Node 24 LTS, Composer 2, npm. |
| ADR-004 | PROPOSED | MariaDB 11.4 LTS (supported series), Redis 8.10.x candidate, Reverb resolved with Laravel, Nginx stable, Supervisor, Compose v2, PHPUnit + Vitest candidates. Review Redis licensing and support; versions of all packages/images resolved/pinned in S0-003/004. |
| ADR-005 | ACCEPTED | Current state and history separate, UTC persistence and Asia/Jakarta display; failed observation != customer offline. |
| ADR-006 | ACCEPTED | Remote console isolated with server-selected active IP, egress enforcement, session revoke and initial concurrency 1. |
| ADR-007 | PROPOSED | Git branch main, app version v0.1.0-dev, draft config safe disabled, no Laravel scaffold until audit. ZIP snapshot + Git bundle for transfer. |
| ADR-008 | PROPOSED | Bootstrap audit/test tools Bash + Python unittest only; not runtime application dependencies. No installation on ISP host in S0-001. |

## Version verification references (2026-11-29)
- Laravel 13 releases (PHP >=8.3): https://laravel.com/framework/docs/13.x/releases
- Laravel Vue starter kit (Vue 3, Inertia 3, TS, Tailwind): https://laravel.com/framework/docs/13.x/starter-kits and https://laravel.com/starter-kits
- PHP support: https://www.php.net/supported-versions.php
- Node 24 LTS: https://nodejs.org/en/about/previous-releases and https://nodejs.org/en/blog/release/v24.11.0
- MariaDB maintained releases: https://mariadb.org/mariadb-server-12-3-11-8-11-4-and-10-11-q4-2026-maintenance-releases/
- Redis releases: https://redis.io/docs/latest/operate/oss_and_stack/stack-with-enterprise/release-notes/redisce/ and https://redis.io/docs/latest/operate/oss_and_stack/install/version-mgmt/
- Reverb: https://laravel.com/framework/docs/13.x/broadcasting
- RouterOS release: https://mikrotik.com/download/changelogs?channelFilter=&versionFilter=7.24 ; REST docs: https://help.mikrotik.com/docs/spaces/ROS/pages/47579162/REST%2BAPI ; permissions: https://help.mikrotik.com/docs/spaces/ROS/pages/8978504/User

These references verify framework/version families and documented capabilities, not target hardware compatibility or a fully resolved dependency graph. No composer.lock/package-lock/image digests yet. No router upgrade recommendation or authorization.

## S0-002-B proposals (2026-11-30)
- ADR-009 PROPOSED: bounded pilot envelope, one worker/scheduler initially, remote console disabled; use CAPACITY_ASSESSMENT.md for assumptions and measured acceptance gates. No stack change.
- ADR-010 PROPOSED: loopback development HTTP 8080 if free; preserve existing port 80. Prefer QEMU VM if virtualization and isolation review warrants it; do not alter container privileges.
- ADR-011 PROPOSED: optical raw 7 days and hourly rollups 30 days for constrained pilot; verify size and recovery needs before implementation. No deletion authorized.

## S0-002-C confirmations (2026-11-30)
- ADR-012 ACCEPTED (owner infrastructure input): dedicated expandable NMS server, no existing NMS database. New isolated schema; no data migration expected. Provisioning and backup/restore still gated. No installation or resize permission implied.
- ADR-013 PROPOSED: use 4 vCPU, 8 GiB RAM, 80 GiB SSD for initial production planning within prior sizing range; no claim of validated minimum. Preserve constrained pilot profile until actual resources change.
- ADR-014 PROPOSED: independent OLT asset identities and shared compatible model/firmware driver profiles. Four physical units reported; suggested identifiers in OLT_INVENTORY.md are not actual hostnames.
