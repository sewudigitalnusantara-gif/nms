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

## S0-002-D evidence and proposal (2026-11-30)
- ADR-010 follow-up: Apache2 is existing TCP 80 listener; preserve it. TCP 8080 and 443 had no listeners at observation; Nginx loopback 8080 remains proposed, HTTPS 443 later after approval. No stack replacement or exposure approved.
- ADR-015 PROPOSED: verify Apache document roots/aliases and use non-web-root source checkout before adding secrets. Laravel public directory only for future approved Nginx serving. No relocation or config change performed. Cgroup v2 evidence is not a Docker readiness test.

## S0-002-E (2026-11-30)
- ADR-016 ACCEPTED (S0-002-F; formerly PROPOSED in E): preserve Docker Compose and choose a dedicated QEMU/KVM VM rather than nested Docker in existing LXC. Keep LXC unchanged; owner selected dedicated VM in F; no privilege escalation, nesting or AppArmor changes. Proxmox staff guidance: https://forum.proxmox.com/threads/docker-integration.175870/ and https://forum.proxmox.com/threads/pve-9-2-lxc-7-0-lts-in-pve-9-2-change-the-recommendation-re-installing-docker-in-lxc-containers.184034/ . If owner must retain LXC, evaluate a separate deployment proposal requiring approval, not a silent stack change.
- ADR-015 follow-up: main Apache DocumentRoot and checkout path confirmed by owner. Actual access untested; use non-served checkout (candidate /opt/nms-ftth) with dedicated non-root deployment identity and public-only Nginx root. No relocation or Apache edits authorized. Reference: https://httpd.apache.org/docs/2.4/urlmapping.html .

## S0-002-F (2026-11-30)
- ADR-016 ACCEPTED: pemilik memilih Opsi A — VM QEMU/KVM baru dengan Docker Compose. Persetujuan perencanaan/dokumentasi saja, bukan provisioning atau perubahan produksi. LXC existing dipertahankan. ADR-013 sizing dan ADR-015 lokasi checkout tetap usulan implementasi; validasi sebelum eksekusi.
- ADR-017 PROPOSED: Ubuntu Server 24.04 LTS amd64, VirtIO SCSI + NIC VirtIO, QEMU Guest Agent, non-root deployment identity. ID VM, bridge, VLAN, IP, storage pool dan backup target dipilih admin setelah audit. Lihat VM_DEPLOYMENT_RUNBOOK.md; tidak ada image/dependency yang sudah dipin.
- Referensi resmi: https://docs.docker.com/engine/install/ubuntu/ ; https://docs.docker.com/engine/network/port-publishing/ ; https://docs.docker.com/engine/network/packet-filtering-firewalls/ . Ubuntu 24.04 didukung; Docker port publishing memerlukan pemeriksaan firewall tersendiri, bukan mengandalkan UFW saja.

## S0-002-G (2026-11-30)
- ADR-013 follow-up: laporan host menunjukkan kapasitas awal layak bersyarat untuk 4 vCPU/8 GiB/80 GiB, bukan minimum teruji; tidak menaikkan sizing atau mengubah alokasi existing. Backing SSD belum terkonfirmasi. Peak load, commitments dan pool masih gate.
- ADR-017 follow-up: PVE 9.1.1 dan PBS dilaporkan pemilik. VM ID, storage ID/backend, bridge/VLAN/IP, ISO dan backup datastore belum dipilih. Arsitektur ADR-016 tetap ACCEPTED; provisioning requires separate approval. Dokumentasi storage/VM/backup: https://pve.proxmox.com/pve-docs/ ; https://pbs.proxmox.com/docs/ .

## S0-003-A
- ADR-018 ACCEPTED (owner): S0-003 may proceed in isolated workspace while S0-002 remains IN_PROGRESS. No provisioning or production authorization.
- ADR-019 PROPOSED: minimal hand-authored Laravel 13/Inertia 3/Vue 3 scaffold, standard Vite 8 (no Vite Plus requirement), SSR and devtools disabled, temporary file/session/cache and sync queue for smoke only. No stack change; MariaDB/Redis/Reverb remain S0-004. Node 22.12+ allowed for isolated dev; target Node 24. Constraints informed by https://github.com/laravel/blank-vue-starter-kit and https://github.com/laravel/laravel/tree/13.x ; graph not resolved.
