# Server capacity assessment — S0-002-B

Evidence: owner-provided output from `scripts/environment-audit.sh`, 2026-11-29T18:15:59Z (2026-11-30 01:15:59 Asia/Jakarta). This is a single snapshot, not a live measurement by the developer. Host access not available. No addresses or credentials retained.

## Observed facts

| Field | Observed |
|---|---|
| OS | Ubuntu 22.04.5 LTS |
| Kernel | 6.17.2-1-pve |
| Architecture | x86_64 |
| Logical CPUs | 3 |
| MemTotal (KiB) | 4620288 |
| MemAvailable (KiB) | 4571717 |
| SwapTotal (KiB) | 4620288 |
| SwapFree (KiB) | 4620252 |
| Root total (KiB) | 20466256 |
| Root used (KiB) | 1031808 |
| Root available (KiB) | 18369488 |
| Root use (df) | 6% |
| Listening TCP | 22, 25, 53, 80 |
| Listening UDP | 53 |
| Python 3 package | 3.10.6-1~22.04.1 |

`/`, `/var`, `/home` report identical capacities; treat as shared storage provisionally, do not sum. About 4.41 GiB RAM, 4.36 GiB available, 4.41 GiB swap; 19.52 GiB filesystem total, 17.52 GiB available (KiB / 1048576). Not observed in checked package list or PATH: PHP, Composer, Node, npm, MariaDB/MySQL, Redis, Nginx, Supervisor, Docker, Git. Compose packages not observed. This does not exclude other services, custom installs, remote databases or other namespaces. Port owner not inferred in this initial snapshot; see batch D evidence below. `-pve` kernel suggests Proxmox/LXC but virtualization, actual cgroup limits, host contention, backing storage and IOPS remain unknown.

## Proposed development/pilot resource envelope

Only a sizing hypothesis, not an enforceable configuration or tested capacity. Reserve headroom for host, page cache, Docker and existing services. Do not count swap as usable RAM. Use prebuilt images and frontend build outside the target where possible. Start 1 queue worker and 1 scheduler; separate bounded collector work later with telemetry; no browser worker in initial pilot. No change to polling baseline without explicit review. Budget is per service total (MiB), not just a cache size:

| Service | Initial budget MiB |
|---|---:|
| MariaDB | 768 |
| PHP-FPM | 512 |
| Queue worker | 384 |
| Redis | 256 |
| Reverb | 192 |
| Nginx | 128 |
| Scheduler | 128 |
| Total | 2368 |

About 2.31 GiB proposed service envelope, leaving about 2.10 GiB of reported total for existing services, OS, container overhead and spikes. Actual cgroup limits, OOM behavior, worker memory, DB buffers, Redis overhead and CPU/IO must be tested. Proposed warning gates: free disk below 20% or 4 GiB (whichever higher), sustained CPU >85% for 5 minutes, memory available below 20% of effective limit for 5 minutes, OOM or sustained swapping, collector backlog exceeding polling period. These are proposed host operating guardrails, not new accepted incident rules. Stop increasing load if breached; no automatic deletes or service changes. Existing port 80 is reserved for Apache2 identified in batch D; proposed development bind 127.0.0.1:8080 after availability recheck; no direct external DB/Redis/Reverb internal/VNC exposure. Remote console disabled until Sprint 5 isolation and separate capacity verification; concurrency limit 1 remains a ceiling, not a guarantee.

## Historical data sizing scenario

Assumption: one combined RX/TX optical sample row per ONU per 300 seconds, all sampled successfully, 30 days, effective data+index footprint 128–256 bytes/row (illustrative, not measured). 86400 / 300 = 288 rows per ONU per day. Excludes all other metrics, event/session history, logs, binary logs, temporary space, images and backups.

| ONU assumption | Rows/day | Rows/30 days | Optical storage GiB |
|---:|---:|---:|---:|
| 400 | 115200 | 3456000 | 0.41–0.82 |
| 5000 | 1440000 | 43200000 | 5.15–10.30 |

If per-customer traffic is sampled every 15 seconds (not baseline requirement for each subscriber), 400 entities alone yield 2304000 rows/day; avoid assuming traffic is per subscriber: baseline interface traffic is per monitored interface. Keep PPP active polling (10 seconds) as current-state reconciliation, append history only on changes/session lifecycle, not a full snapshot each poll. Propose optical raw 7 days and hourly rollups 30 days for constrained pilot; final policy after schema and actual `data_length + index_length`, sample counts, log/binlog size and recovery requirements. Aggregate min/max/avg/count with missing samples represented, not zeros. No purge implemented or authorized. Maintain off-host backups; never assume same-disk copy is a recovery backup. Reserve disk for image layers/build cache, OS, DB logs and growth. No full-load validation yet.

## Conditional capacity recommendations

- Existing 3 logical CPU / 4.41 GiB RAM / 19.52 GiB disk: isolated development candidate; limited 400-customer pilot only after testing and storage plan. No sustained throughput claim.
- Proposed 400-customer production starting target: 4 vCPU, 8 GiB RAM, 60–80 GiB SSD, off-host backup; test and adjust. If remote gateway runs here, measure extra browser peak memory/CPU and prefer independent isolation if needed.
- Proposed 5,000-customer planning target: 8 vCPU, 16 GiB RAM, 150–250 GiB SSD and off-host backup, subject to measured retention, actual device/interface counts, DB IOPS, concurrency and load testing. Not a verified minimum; staged 400/1000/2500/5000 tests with synthetic fixtures and approved read-only pilot before any production scale.

## Compatibility and gates

Docker documentation lists Jammy 22.04 amd64 as supported; Ubuntu standard security maintenance ends around May 2027 (plan supported OS lifecycle before production). Proxmox documentation recommends a QEMU VM for orchestration and strong isolation. No upgrade, privileged LXC, nesting change, AppArmor disable, package install or firewall changes authorized. Confirm virtualization, effective resource limits, storage performance and Apache document-root isolation first. Owner confirms no existing database for NMS in batch C; plan a new isolated schema and credentials, still verify target services and connection before provisioning. Revalidate exact package compatibility and lockfiles in S0-003/004.

References checked 2026-11-30: https://docs.docker.com/engine/install/ubuntu/ ; https://ubuntu.com/about/release-cycle ; https://github.com/proxmox/pve-docs/blob/master/pve-faq.adoc ; https://github.com/proxmox/pve-docs/blob/master/pct.adoc .

Remaining: CCR2004 summary, backup ownership, ONU counts, virtual environment and effective cgroup limits, Apache document-root isolation, available management paths. SNMP/REST live validation only with separate permission and appropriate credentials. See ENVIRONMENT_AUDIT.md. S0-002 remains IN_PROGRESS.

## S0-002-C owner confirmation (2026-11-30)

| Field | Owner report |
|---|---|
| Server purpose | Dedicated NMS |
| Resource expandable | Yes |
| Existing NMS database | None |
| Physical OLT units | 4 (HSGQ 1, HIOSO 2, Fujitomo 1) |

Proposed 400-customer production target within previous range: 4 vCPU, 8 GiB RAM, 80 GiB SSD, off-host backup. No allocation changed and no approval to resize inferred. Existing 3 CPU/4.41 GiB/19.52 GiB audit remains latest actual evidence. Dedicated purpose does not eliminate service conflicts; see batch D for identified port owner. New MariaDB 11.4 LTS remains the baseline proposal, isolated `nms_ftth` schema; no database provisioned and no backup policy confirmed.

## S0-002-D host verification (2026-11-30)

Evidence: owner terminal output, exact observation time not supplied. No direct host access.

| Field | Owner report |
|---|---|
| Cgroup filesystem | cgroup2fs |
| cpu.max | max 100000 |
| memory.max | max |
| memory.swap.max | max |
| memory.current (bytes) | 790786048 |
| Root filesystem | ext4 |
| TCP 80 | apache2 listener on wildcard address |
| TCP 443 | No listener observed |
| TCP 8080 | No listener observed |
| Virtualization | Not supplied |

Memory current = 754.15 MiB in inspected cgroup, not application RSS or effective host capacity. `max` indicates no explicit limit at inspected path, not unlimited resources: ancestor limits, cpuset, virtualization and physical capacity may still apply. ext4 does not establish backing media or IOPS. Continue using previous sizing; no resize approved. Recheck listeners immediately before deployment. Preserve Apache2; candidate Nginx binding 127.0.0.1:8080, future HTTPS TCP 443 pending approval. No public database/Redis/Reverb-internal/VNC port. Repository owner path is under `/var/www/html`; verify Apache effective document roots/aliases and avoid keeping source, .git, .env or backups under served paths. Prefer separate non-web-root checkout before installing secrets. No Apache configuration changes authorized.

References: https://docs.kernel.org/admin-guide/cgroup-v2.html ; https://www.freedesktop.org/software/systemd/man/latest/systemd-detect-virt.html .

## S0-002-E virtualization and Apache evidence (2026-11-30)

Owner terminal output; no independent host access. Historical batch D table remains unchanged.

| Field | Owner report |
|---|---|
| Virtualization | lxc |
| Cpus_allowed_list | 0-2 |
| Mems_allowed_list | 0 |
| Apache main DocumentRoot | /var/www/html |
| Repository path | /var/www/html/nms-ftth |
| Apache user/group | www-data / www-data |
| Apache vhost | TCP 80 |

Three logical CPUs available to inspected process; host quotas, configured guest RAM and available host capacity not independently verified. Main DocumentRoot contains the reported checkout path lexically; actual exposure depends on effective vhost roots, aliases, symlinks and access controls. No HTTP requests made. Internal domain/PIDs omitted. No secrets or runtime files should be added to that checkout. Prefer separate VM for Docker Compose; no guest creation, privilege change or relocation authorized. Prior 4 vCPU / 8 GiB / 80 GiB recommendation is a planning target, not measured requirement.

## S0-002-F decision (2026-11-30)
Owner selected new QEMU/KVM VM with Docker Compose. Planning target remains 4 vCPU / 8 GiB / 80 GiB SSD, Ubuntu Server 24.04 LTS amd64. Actual host spare resources and storage backend not yet known. Existing LXC audit is historical evidence only; no new VM or resource allocation changed. S0-002 remains IN_PROGRESS. See VM_DEPLOYMENT_RUNBOOK.md.

## S0-002-G — Proxmox host preflight (2026-11-30)

Sumber: laporan pemilik, snapshot, bukan pengukuran independen; tidak ada akses host. Satuan RAM diasumsikan GiB berdasarkan formulir; storage diasumsikan GB desimal untuk simulasi, unit aktual dan pool perlu dikonfirmasi.

| Field | Owner report |
|---|---|
| PVE version | 9.1.1 |
| CPU model | Unknown |
| Host logical CPUs | 8 |
| Host CPU utilization (%) | 1 |
| Host RAM total (GiB) | 16 |
| Host RAM used (GiB) | 4 |
| Storage backend reported | LVM |
| Storage total reported | 1 TB |
| Storage available reported | 900 GB |
| Off-host backup reported | Proxmox Backup Server |

Penilaian: layak bersyarat untuk sizing usulan 4 vCPU / 8 GiB / 80 GiB (ADR-013); bukan benchmark. Pertahankan LXC. Proyeksi RAM: 16 - 4 - 8 = 4 GiB sisa teoritis sebelum overhead QEMU, perubahan beban, alokasi/komitmen guest lain. CPU 4 vCPU tidak eksklusif; utilisasi 1% adalah snapshot. Disk 80 GiB = 85.90 GB desimal; sisa teoritis 900 - 85.90 = 814.10 GB sebelum metadata, overhead dan alokasi lain. Jangan gunakan kalkulasi bila unit/pool berbeda. Perlu konfirmasi storage ID aktif yang mendukung images, jenis lvm/lvmthin, backing media/health, ruang usable dan thin data/metadata jika relevan. Host 16 GiB tidak memiliki headroom aman untuk VM 16 GiB target 5.000 pelanggan bersama existing workloads. Backup PBS dilaporkan tersedia, belum teruji atau dipilih datastore. Pastikan domain kegagalan terpisah, kapasitas, akses, retensi, enkripsi/recovery key dan restore. Periksa peak load serta reservasi guest, CPU model dan KVM support, jaringan/IP unik dan approval terpisah sebelum provisioning. Tidak ada alokasi atau perubahan host/device. S0-002 remains IN_PROGRESS.
