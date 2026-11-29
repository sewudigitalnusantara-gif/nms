# Known issues / risks

| ID | Severity | Status | Risk / mitigation |
|---|---|---|---|
| KI-001 | High | OPEN | Target host capacity, OS, disk/RAM unknown; audit before sizing. |
| KI-002 | High | OPEN | Router REST actual availability/TLS/permissions unverified; no changes or writes. |
| KI-003 | High | OPEN | OLT vendor models/firmware/MIB unknown; mock only and unsupported/unverified capability labels. |
| KI-004 | High | OPEN | Physical ODP mapping absent; mass ODP attribution blocked until mapping. |
| KI-005 | High | OPEN | Dynamic IP reuse/overlap, remote gateway SSRF/lateral movement; disabled until network isolation tested. |
| KI-006 | Medium | OPEN | Dependency graph/image digests not resolved; no lockfiles yet. |
| KI-007 | High | OPEN | Existing DB schema/backup unknown; separate NMS DB, no migration before inspection. |
| KI-008 | Medium | OPEN | Load/retention and event volume unmeasured; staged tests required. |
| KI-009 | Medium | OPEN | Exact small ODP definition, ODC/upstream/high utilization thresholds need owner validation. |
| KI-010 | Medium | OPEN | No access to owner host/repo; artifacts local; audit test only in isolated workspace. |
