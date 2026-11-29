# Deployment — not ready

S0-001 is a repository snapshot only. Do not install it on live host as a running NMS. Audit with scripts/environment-audit.sh as ordinary user; no sudo. Choose isolated development machine or VM. Do not reuse existing production database or publish device/VNC ports. Future Compose project must isolate DB/Redis, use persistent named volumes, secret injection, TLS, worker health checks, backup storage outside host and restore tests; exact sizing follows audit. Docker Compose and Laravel scaffold are distinct subsequent tasks.

## Gates
1. Confirm environment/audit, disk/RAM/CPU, OS, existing services and available ports, database separation, device access approval.
2. Resolve and pin dependencies, generate lockfiles; test isolated compose, DB connection, queue, web and Reverb. Use mock driver only in development/testing.
3. Device read-only pilot with dedicated account, least permissions, certificate trust, request budget, and log sanitization. Verify model, firmware and API behavior; never enable new services without change approval.
4. Production after Sprint 7 tests and owner approval, with versioned backup, restore drill and rollback plan. Before critical change record previous image/config/schema, backup and recovery procedure. Avoid destructive migrations; rollback app version only if schema compatible; otherwise planned DB restore with downtime/data loss assessment.

S0-001 rollback: no production changes; leave snapshot unused or remove a local copy after preserving desired files. No service restart or DB action required.

S0-002-B: see CAPACITY_ASSESSMENT.md. Do not use existing TCP 80 or install Docker until virtualization, cgroup limits, service ownership, DB separation and owner approval are resolved. Proposed loopback 8080 only if free. Remote browser stays disabled. Plan supported OS lifecycle and off-host backups.

S0-002-C: owner confirms dedicated expandable server and no existing NMS database. Plan fresh isolated `nms_ftth` database; no provisioning yet. Existing service ownership, virtualization/cgroups, storage and backup destination remain gates. Proposed resource resize requires separate approval; preserve current resources until verified.
