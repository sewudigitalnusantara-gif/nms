# Known issues / risks

| ID | Severity | Status | Risk / mitigation |
|---|---|---|---|
| KI-001 | High | OPEN | Owner audit confirms Ubuntu 22.04.5, 3 logical CPU, 4.41 GiB RAM and 19.52 GiB filesystem; effective limits, storage/IO and load remain unverified. |
| KI-002 | High | OPEN | Router REST actual availability/TLS/permissions unverified; no changes or writes. |
| KI-003 | High | OPEN | Four EPON units across three model/firmware combinations reported; per-unit firmware, PON/ONU counts, MIB, installed transport and metric semantics unverified; mock only and unsupported/unverified capability labels. |
| KI-004 | High | OPEN | Physical ODP mapping absent; mass ODP attribution blocked until mapping. |
| KI-005 | High | OPEN | Dynamic IP reuse/overlap, remote gateway SSRF/lateral movement; disabled until network isolation tested. |
| KI-006 | Medium | OPEN | Dependency graph/image digests not resolved; no lockfiles yet. |
| KI-007 | High | OPEN | Owner reports no existing NMS DB; new isolated database planned. Target service/connection and off-host backup/restore policy still unverified; no migration before inspection. |
| KI-008 | Medium | OPEN | Load/retention and event volume unmeasured; staged tests required. |
| KI-009 | Medium | OPEN | Exact small ODP definition, ODC/upstream/high utilization thresholds need owner validation. |
| KI-010 | Medium | OPEN | No access to owner host/repo; artifacts local; audit test only in isolated workspace. |
| KI-011 | High | OPEN | Proxmox kernel suggests LXC; confirm virtualization and cgroups; no weakened isolation or Docker install without review. |
| KI-012 | High | OPEN | TCP 80 already listening; service owner unknown; do not stop or overwrite. |
| KI-013 | Medium | OPEN | Ubuntu 22.04 standard security maintenance ends around May 2027; plan supported OS lifecycle before production. |
