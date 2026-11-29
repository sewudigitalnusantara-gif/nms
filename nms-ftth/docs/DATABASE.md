# Database — conceptual only

Tidak ada database yang dibuat/migration yang dijalankan. Daftar berikut adalah minimum master spec; nama kolom dan kontrak belum disahkan. Pilih database NMS terpisah, utf8mb4, UTC timestamps, Asia/Jakarta UI; migrations, FK, unique constraints, transactions, pagination, indices. Jangan simpan password PPPoE. Enkripsi integration secrets dan batasi akses.

| Table | Tujuan / relasi konsep |
|---|---|
| users | Identitas operator |
| roles | Role |
| permissions | Action permission; pivot tables ditentukan Sprint 1 |
| customers | Identitas, lokasi, service plan |
| service_plans | Paket layanan |
| routers | Inventory router |
| pppoe_accounts | Customer/router, username; unique router + username |
| pppoe_sessions | Account, session identity, address, timeline |
| olts | Inventory OLT |
| olt_driver_profiles | Model/firmware/capabilities |
| pon_ports | OLT, port identity |
| odcs | Distribution/splitter assets |
| odps | Distribution points, ODC/PON mapping |
| odp_ports | ODP, port number, unique per ODP |
| onus | OLT/PON identity, mapping ONU/customer/port |
| device_states | Current observations, freshness, source |
| network_events | Immutable normalized events, idempotency key |
| optical_metrics | ONU time-series |
| traffic_metrics | Interface/account time-series |
| incidents | Correlated incident and lifecycle |
| incident_customers | Impacted customer links, recovery |
| tickets | Incident/customer, assigned technician |
| ticket_histories | Ticket transitions and evidence |
| notifications | Delivery state, dedup, retry |
| maintenance_windows | Scope/time/suppression |
| remote_sessions | Operator, account/session binding, expiry/revoke |
| integration_credentials | Encrypted device credential reference |
| audit_logs | Actor/action/target/sanitized change/outcome |
| settings | Versioned validated configuration |

Topology supports unmapped entities without fake defaults. Physical splitter hierarchy, assignment history, pivot cardinality, active allocation uniqueness, incident transitions and index/retention details require design approval. Candidate matching must not silently overwrite mapping. Plan unique constraints for device-native identifiers scoped appropriately and timestamps indexed with device/account IDs; current state separate from history. Retention periods not yet selected. Inspect existing DB metadata before any schema work. Backups and tested rollback required before destructive migration; never use migrate:fresh on production.
