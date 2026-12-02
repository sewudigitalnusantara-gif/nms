# Deployment — not ready

S0-001 is a repository snapshot only. Do not install it on live host as a running NMS. Audit with scripts/environment-audit.sh as ordinary user; no sudo. Choose isolated development machine or VM. Do not reuse existing production database or publish device/VNC ports. Future Compose project must isolate DB/Redis, use persistent named volumes, secret injection, TLS, worker health checks, backup storage outside host and restore tests; exact sizing follows audit. Docker Compose and Laravel scaffold are distinct subsequent tasks.

## Gates
1. Confirm environment/audit, disk/RAM/CPU, OS, existing services and available ports, database separation, device access approval.
2. Resolve and pin dependencies, generate lockfiles; test isolated compose, DB connection, queue, web and Reverb. Use mock driver only in development/testing.
3. Device read-only pilot with dedicated account, least permissions, certificate trust, request budget, and log sanitization. Verify model, firmware and API behavior; never enable new services without change approval.
4. Production after Sprint 7 tests and owner approval, with versioned backup, restore drill and rollback plan. Before critical change record previous image/config/schema, backup and recovery procedure. Avoid destructive migrations; rollback app version only if schema compatible; otherwise planned DB restore with downtime/data loss assessment.

S0-001 rollback: no production changes; leave snapshot unused or remove a local copy after preserving desired files. No service restart or DB action required.

S0-002-B: see CAPACITY_ASSESSMENT.md. Do not use existing TCP 80 or install Docker until virtualization, effective limits, Apache path isolation, DB separation and owner approval are resolved. Proposed loopback 8080 only if free. Remote browser stays disabled. Plan supported OS lifecycle and off-host backups.

S0-002-C: owner confirms dedicated expandable server and no existing NMS database. Plan fresh isolated `nms_ftth` database; no provisioning yet. Virtualization/effective cgroups, storage and backup destination remain gates; see batch D for listener evidence. Proposed resource resize requires separate approval; preserve current resources until verified.

S0-002-D: preserve Apache2 TCP 80. TCP 443 and 8080 had no listeners at observation; recheck before binding. Proposed Nginx dev loopback 127.0.0.1:8080, optional approved SSH tunnel for access, eventual HTTPS 443 subject to TLS and exposure review. Internal Compose DB/Redis/Reverb/VNC must not be published. Docker feasibility still gated by virtualization and isolation. Owner checkout path `/var/www/html/nms-ftth` may be web-served; inspect Apache roots/aliases locally and prefer a checkout outside served paths before adding credentials or runtime files. Never serve repository root; only Laravel public directory via approved Nginx configuration. No production installation or edits authorized.

## S0-002-E deployment decision gate (historical; superseded by F below)

LXC confirmed. Docker feasibility still gated; prefer dedicated QEMU/KVM VM for Compose (owner approval and Proxmox capacity check pending). Keep existing Apache/LXC running; do not change privilege, nesting, AppArmor, network or IP assignment. No install on Proxmox host. If VM approved, plan 4 vCPU / 8 GiB RAM / 80 GiB SSD, supported Ubuntu LTS, distinct approved network identity, access controls, off-host backup and restore. Re-audit new guest; no IP reuse before planned cutover. Existing LXC not removed. S0-003 scaffold can be prepared in a separate isolated developer environment after task sequencing is agreed; target deployment remains blocked pending gates.

Main Apache DocumentRoot /var/www/html confirmed; owner checkout /var/www/html/nms-ftth lies under it. Do not add secrets or runtime files. Actual HTTP exposure not tested. Candidate checkout /opt/nms-ftth outside served paths, verify no aliases/symlinks and permissions; use non-root deploy identity. Any relocation requires approval, check for local modifications/untracked files and backup in non-served location, verify copy and restrict old checkout after approval. Do not leave a web-readable backup. No relocation command executed. Review and rotate any credentials if exposure is established. Nginx remains baseline, serving only Laravel public; internal services stay unpublished. References in DECISIONS.md.

## S0-002-F — approved architecture, execution blocked
Owner selected dedicated QEMU/KVM VM with Docker Compose. Planning only. Follow [VM deployment runbook](VM_DEPLOYMENT_RUNBOOK.md) for read-only preflight, proposed VM config, staged acceptance, backup and rollback. Do not provision, install packages, move old checkout, alter Apache, firewall, bridge/VLAN, guest privilege or production devices without separate approval. Re-audit VM once separately authorized and created. LXC port snapshots do not establish availability in new VM. All existing services stay untouched. Independent scaffold sequencing remains subject to acceptance of remaining S0-002 audit or explicit approval to parallelize in isolated workspace.

## S0-002-G — preliminary host capacity recorded
PVE headline snapshot is consistent with initial VM sizing subject to host commitments, overhead and peak load. PBS existence reported, backup/restore NOT RUN. Storage LVM subtype, ID/content, usable free capacity and SSD backing remain unverified; do not alter existing pool. Continue VM_DEPLOYMENT_RUNBOOK.md preflight gate; no provisioning, package installation, network or old LXC changes approved. Device audit and security gates remain open.
