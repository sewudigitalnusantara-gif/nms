# Architecture — target design, scaffold source added

```mermaid
flowchart LR
  UI[Vue 3 / Inertia] --> N[Nginx HTTPS]
  N --> A[Laravel modular monolith]
  A --> D[(MariaDB)]
  A --> Q[(Redis)]
  Q --> W[Queue workers / scheduler]
  W --> R[RouterOS REST HTTPS]
  W --> O[OLT adapters SNMP / SSH]
  W --> D
  W --> C[Outage correlation]
  C --> D
  C --> B[Reverb]
  B --> N
  C --> T[Telegram]
  A --> G[Isolated remote gateway]
  G --> M[Registered modem IP via router]
```

## Module boundaries
| Path under app/Modules | Responsibility |
|---|---|
| Customer | Customer, service plan, import/export |
| PPPoE | Account/session state and authorized operations |
| MikroTik | REST transport and read/write adapters |
| OLT | Capabilities, drivers, discovery, telemetry |
| Topology | Network asset relationships, port allocation |
| Monitoring | Collectors, health, event ingestion and current state |
| Outage | Correlation, incidents, suppression, recovery |
| RemoteConsole | Session authorization and isolated gateway |
| Notification | Outbox, dashboard and Telegram delivery |
| Ticketing | Workflow, SLA, histories |
| NetworkMap | GIS views and geometry |
| System | Settings, auth/RBAC coordination, audit, backups |

Directories currently only reservations; no PHP classes. Prefer framework-native auth and policies. Each module may add Contracts, Services, DTOs, Jobs, Models, Http as needed, not empty abstractions. Avoid circular dependencies: adapters emit normalized observations to Monitoring; Outage reads committed events and topology; notifications dispatched after commit through durable outbox proposal. Idempotent event key, source/observed/received timestamps, state freshness; stale or failed collector does not produce false offline. Reconcile events vs polls, guard out-of-order updates. Store observations and events with provenance. Broadcast authorized private channels; reconnect refreshes snapshot.

## Deployment boundaries
One host initially only if audit supports capacity; Nginx, PHP app, scheduler, workers, Reverb, DB, Redis as Compose services; no DB/Redis/VNC public port; reverse proxy HTTPS. Remote gateway separated via network namespace/container, unprivileged, per-session egress allowlist and kill on reassignment. Route enforcement independent of browser. If modem IP overlaps management/internal ranges, deny unless isolation and explicit safe exception validated. Credentials isolated and encrypted; TLS verification on; SNMPv3 preferred when supported. Do not expose raw syslog/events publicly; authenticated/allowlisted ingestion as capabilities allow. Write access disabled initially. Backpressure, distributed locks per device/collector, bounded concurrency, retries with jitter, metrics and stale state. No performance claim until measured. Storage retention and polling impact to be measured at 400 then staged 1k/2.5k/5k customers (proposed test gates).

## S0-003-A implementation boundary
Laravel entry points and Inertia middleware added; System module owns the development-only FoundationController. Vue page renders actual phase/configuration only, no fake monitoring. No collectors or scheduled jobs. Runtime remains unverified; Docker and storage services later.
