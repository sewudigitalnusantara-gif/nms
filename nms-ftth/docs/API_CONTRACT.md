# API contract — external draft, scaffold web routes

External application API naming/response format not frozen; no endpoint advertised as available. Inertia is baseline web UI; versioned JSON only where needed. Proposed convention `/api/v1` for approved integration routes; auth/RBAC per action, request validation, pagination, structured errors, rate limits, no secrets in responses/logs, idempotency for event ingestion and mutation retries. Use UTC ISO-8601 and render in Asia/Jakarta. Confirm event authentication, error schema, and route names before implementing.

## External RouterOS endpoints from master spec (HTTPS)
| Path | Planned read purpose |
|---|---|
| /rest/ppp/secret | Account metadata, explicit allowlist excludes password |
| /rest/ppp/active | Session inventory |
| /rest/ppp/profile | Profile metadata |
| /rest/system/resource | Router health |
| /rest/interface | Interface inventory / counters |
| /rest/queue/simple | Queue metadata / counters if available |
| /rest/log | Sanitized log if source and access verified |

Actual properties and permissions must be verified on target. Read-only credentials distinct from write credentials; no write calls before Sprint 5 and explicit approval. Use TLS validation and allowlisted paths/fields; do not persist raw secret payloads. RouterOS docs: https://help.mikrotik.com/docs/spaces/ROS/pages/47579162/REST%2BAPI . OLT adapter capabilities and vendor OIDs/CLI UNVERIFIED until MIB/discovery. No invented OIDs or routes. WebSocket private channel names/event payloads pending Sprint 2. Remote console API requires server-side binding, token expiry and egress enforcement before enablement.

## S0-003-A development web routes
GET `/` renders Inertia Foundation only when environment local/testing (otherwise 404). GET `/up` is Laravel framework liveness only; it does not report DB, queue or device health. These are scaffold source routes, runtime not verified. No new external API contracts.
