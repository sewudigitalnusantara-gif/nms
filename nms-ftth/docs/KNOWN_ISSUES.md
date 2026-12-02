# Known issues / risks

| ID | Severity | Status | Risk / mitigation |
|---|---|---|---|
| KI-001 | High | OPEN | Owner audit confirms Ubuntu 22.04.5, 3 logical CPU, 4.41 GiB RAM and 19.52 GiB filesystem; effective limits, storage/IO and load remain unverified; new VM not provisioned. |
| KI-002 | High | OPEN | Router REST actual availability/TLS/permissions unverified; no changes or writes. |
| KI-003 | High | OPEN | Four EPON units across three model/firmware combinations reported; per-unit firmware, PON/ONU counts, MIB, installed transport and metric semantics unverified; mock only and unsupported/unverified capability labels. |
| KI-004 | High | OPEN | Physical ODP mapping absent; mass ODP attribution blocked until mapping. |
| KI-005 | High | OPEN | Dynamic IP reuse/overlap, remote gateway SSRF/lateral movement; disabled until network isolation tested. |
| KI-006 | Medium | OPEN | Dependency graph/image digests not resolved; no lockfiles yet. |
| KI-007 | High | OPEN | Owner reports no existing NMS DB; new isolated database planned. Target service/connection and off-host backup/restore policy still unverified; no migration before inspection. |
| KI-008 | Medium | OPEN | Load/retention and event volume unmeasured; staged tests required. |
| KI-009 | Medium | OPEN | Exact small ODP definition, ODC/upstream/high utilization thresholds need owner validation. |
| KI-010 | Medium | OPEN | No access to owner host/repo; artifacts local; audit test only in isolated workspace. |
| KI-011 | High | OPEN | LXC confirmed; CPU affinity 0-2, memory node 0; effective ancestor limits and host capacity not verified. VM architecture accepted; host capacity and separate provisioning approval pending; no weakened isolation or Docker install without review. |
| KI-012 | High | OPEN | Apache2 owns TCP 80; TCP 443/8080 had no listeners at audit. Preserve Apache2; recheck ports and assess role before any change. |
| KI-013 | Medium | OPEN | Ubuntu 22.04 standard security maintenance ends around May 2027; plan supported OS lifecycle before production. |
| KI-014 | High | OPEN | Owner checkout under confirmed main DocumentRoot /var/www/html; effective vhost roots/aliases/access and actual exposure unverified. High risk remains open until safe checkout and isolation verified; do not request sensitive files over HTTP. |

S0-002-F: ADR-016 decision no longer pending. KI-011 remains OPEN for Proxmox capacity, approved network/VM/storage identity and provisioning permission. KI-014 stays OPEN even with new VM planned: old LXC checkout remains under main DocumentRoot and actual access has not been tested. KI-007 backup destination and restore drill remain open. No new runtime evidence.

S0-002-G: KI-011 remains OPEN; host snapshot recorded, peak utilization/guest commitments, CPU/KVM support, pool suitability and separate provisioning approval pending. KI-007 backup: PBS reported available, datastore, separate failure domain, capacity, key custody, retention and restore unverified. KI-014 unchanged: do not introduce secrets into old Apache-served checkout. No mitigation executed on owner infrastructure.

## S0-003-A
KI-006 remains OPEN: Composer unavailable; registry DNS fails; npm offline cache miss; PHP curl, dom, mbstring, XML-related extensions unavailable. No lockfiles or installed dependencies. Runtime and security audits blocked until compatible connected dev workspace. KI-014 remains OPEN: do not use existing Apache-served checkout.
