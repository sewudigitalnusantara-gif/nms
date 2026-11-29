# Roadmap

| Sprint | Scope | Gate |
|---|---|---|
| 0 | Init, audit, versions, repo/docs, development env, Docker Compose, DB and test environment, mock integration | Reproducible isolated development |
| 1 | Auth, user/RBAC, migrations, dashboard layout, MikroTik REST connector and read-only PPPoE sync, customer management | Auth tests and read-only pilot approval |
| 2 | PPP event/syslog receivers, polling, Redis queues, WebSocket, Telegram, resource and traffic metrics | Event loss/failure/dedup tests |
| 3 | OLT driver architecture, SNMP discovery, HSGQ/HIOSO/Fujitomo, ONU/PON/optical monitoring | Verified capability matrix per model/firmware |
| 4 | ODC/ODP/port mapping, wizard, Excel import, correlation, mass outage/recovery | Mapping and false-outage simulation |
| 5 | Remote gateway/noVNC/isolation/live IP validation, diagnostics, PPPoE writes, security audit | Explicit write approval and isolation tests |
| 6 | Maps, ticketing, analytics, SLA, maintenance, reports | Workflow and load tests |
| 7 | Integration/performance/security, backup restore, failure simulation, documentation, pilot, production | Owner-approved go-live |
| 8 | Optional GenieACS/TR-069, FreeRADIUS, billing, portal, provisioning | Separate scope and approval |

No production readiness claim before Sprint 7 acceptance. One small batch at a time. Status TODO, IN_PROGRESS, BLOCKED, IMPLEMENTED, TESTED, DONE; DONE requires recorded acceptance.
