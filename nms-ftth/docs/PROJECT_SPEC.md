# Project specification — Master Prompt V1.0

Tanggal baseline: 2026-11-29 Asia/Jakarta. Versi master prompt berbeda dari versi aplikasi. Dokumen ini merangkum persyaratan pemilik; belum merupakan bukti implementasi. Tim AI meliputi software architect, full stack, network/RouterOS/FTTH engineer, database, DevOps, security, UI/UX, QA dan technical documentation.

## Infrastruktur
400 pelanggan awal; target 5.000 melalui evaluasi bertahap. CCR2004, RouterOS 7.24.3 dilaporkan pemilik; PPP Secret; OLT HSGQ-E04I (HSGQ-E04I_I_V3.2.5C_Rel), HIOSO HA7304V (V1.1.22), Fujitomo E08L3 (V1.03.B16), semuanya EPON menurut pemilik; HSGQ SNMP v3 dilaporkan, versi SNMP lainnya belum diketahui; lihat OLT_INVENTORY.md untuk bukti dan batas verifikasi; modem Huawei asumsi; Ubuntu 22.04.5 LTS x86_64, 3 logical CPU, RAM 4620288 KiB, root filesystem 20466256 KiB berdasarkan audit pemilik (CAPACITY_ASSESSMENT.md); kernel 6.17.2-1-pve, tipe virtualisasi LXC terkonfirmasi, CPU affinity 0-2, memory node 0; main Apache DocumentRoot /var/www/html dan checkout /var/www/html/nms-ftth; akses HTTP aktual belum diuji; audit lanjutan melaporkan cgroup v2 (cpu.max `max 100000`, memory.max dan memory.swap.max `max` pada path yang diperiksa), ext4, Apache2 pada TCP 80, tanpa listener TCP 443/8080 saat audit. Batas efektif dan keamanan Docker belum diverifikasi. Pemilik mengonfirmasi server dedicated NMS, resource dapat ditambah, tidak ada database existing untuk NMS; unit fisik OLT: HSGQ 1, HIOSO 2, Fujitomo 1 (4 total). Firmware per unit dan jumlah ONU/PON aktual belum diperiksa. Server dan router satu LAN; modem diakses IP PPPoE; mapping ODP belum tersedia; jaringan aktif. Jangan mengarang IP/OID/password/CLI atau mengganggu produksi.

## Scope dan fitur
1. **Authentication/RBAC**: login/logout, administrator/NOC/teknisi/customer service, action permission, session management, rate limit, 2FA, audit login/config.
2. **Dashboard NOC**: total customer, PPPoE online/offline/unknown/suspended, unmapped, gangguan individu/massal, MikroTik/OLT/PON/ONU status, optical warning, CPU/RAM/uptime/interface traffic, bandwidth graph, incident, realtime events, ticket; WebSocket tanpa reload.
3. **Customer**: CRUD, Excel/CSV import/export, identitas, alamat/GPS, service plan, username PPPoE, IP/MAC aktif, OLT/PON/ONU/ODC/ODP/port, serial, service state, outage/device history, installation photo, filter/search.
4. **PPPoE**: REST HTTPS `/rest/ppp/secret`, `/rest/ppp/active`, `/rest/ppp/profile`, `/rest/system/resource`, `/rest/interface`, `/rest/queue/simple`, `/rest/log`. Sync secret/active, create/update, enable/disable, disconnect, profile change, isolate/restore, uptime/IP/MAC/session history, auth failure jika tersedia, audit writes. Pisahkan monitoring dan configuration credentials; jangan import password PPPoE. Write ditunda hingga Sprint 5 dan approval.
5. **Monitoring**: PPP on-up/on-down, remote syslog, REST polling, SNMP polling/trap jika didukung. Batch, limit concurrency, timeout, retry/backoff, distributed lock, dedup. State ONLINE/OFFLINE/UNKNOWN/SUSPENDED/MAINTENANCE. Gagal polling tidak berarti semua offline.
6. **OLT**: HsgqDriver, HiosoDriver, FujitomoDriver, GenericSnmpDriver; model/firmware/GPON/EPON-specific capabilities. Standard interface: test connection, system info, PON/ONU discovery, status, serial, MAC, optical RX/TX, last down reason, LOS, Dying Gasp, capabilities. Vendor MIB/discovery asli; unsupported/UNVERIFIED distinguished; mock driver development/test only.
7. **Topology**: OLT → PON → ODC/splitter → ODP → ODP port → ONU → Customer → PPPoE account. CRUD network assets, splitter capacity, port mapping, Excel mapping import, PPPoE-ONU candidate matching, wizard, unmapped list, GPS, ODP photo, move history, prevent duplicate ports. ODP fisik tidak diketahui otomatis oleh OLT; MAC PPPoE tidak selalu sama dengan ONU; kandidat perlu verifikasi.
8. **Outage**: korelasi individual/ODP/ODC/PON/OLT/router/upstream, ONU LOS/Dying Gasp, optical degradation, flapping, authentication failure, collector failure, high CPU/utilization. Hierarki dan insiden utama + impacted customers, dedup/suppression, maintenance, partial/full recovery, suspected vs confirmed cause. Lifecycle DETECTED → CONFIRMED → ACKNOWLEDGED → IN_PROGRESS → RECOVERED → CLOSED. Threshold configurable (lihat bawah).
9. **Remote console**: NMS HTTPS → isolated Chromium/Xvfb/VNC/noVNC → route melalui MikroTik → IP PPPoE modem. Dashboard launch, live binding validation, HTTP/HTTPS sesuai device, temporary token, timeout/termination, fullscreen, audit, concurrent limit awal 1. Target bukan input bebas; enforce IP/port di network level, blok localhost/internal/DB/metadata/other devices; hentikan pada disconnect/reassignment; isolate profile/cookie/storage/credentials; least privilege dan sandbox, jangan expose VNC/modem. Jika tujuan tidak dapat dibatasi, fitur tetap disabled.
10. **Notification**: Telegram/dashboard, DOWN/UP/mass/partial/full recovery, LOS, optical warning, flapping, router/OLT down, collector/backup failure, ticket; severity/template/log, retry/rate limit, anti-spam, tanpa credential.
11. **Diagnostics**: ping, traceroute, port check, PPPoE/ONU check, optical history, IP/MAC lookup, traffic, DNS diagnostics, timeline. Hanya target terdaftar; tanpa arbitrary shell.
12. **Maps**: Leaflet/OSM, customer/OLT/ODC/ODP/fiber paths/status/outage, area/status filter; provider tile sesuai kebijakan production.
13. **Ticketing**: auto/manual ticket, technician assignment, priority/status/SLA, photo/troubleshooting/repair history, MTTR.
14. **Administration**: app/router/OLT settings, intervals/thresholds, Telegram, users/roles, backup/restore, audit, health, workers, retention, diagnostic.
15. **Reporting**: bandwidth, quality, analytics, SLA/MTTR, operational reports. ACS/TR-069, RADIUS, billing, customer portal dan provisioning hanya ekspansi Sprint 8.

## Interval awal (detik)
| Collector | Interval |
|---|---:|
| PPP active | 10 |
| Router health | 30 |
| Interface traffic | 15 |
| PPP secret sync | 300 |
| OLT health | 30 |
| ONU status | 30–60 |
| Optical power | 300 |
| ONU discovery | 900 |

## Aturan korelasi awal
- Individual down: konfirmasi 15 s. ODP: >=3 pelanggan dan >=50% sebelumnya online terdampak dalam 60 s. ODP kecil: >=2 dan semua pelanggan yang sebelumnya online terdampak; definisi kecil perlu dikunci sebelum implementasi.
- PON: >=2 ODP dan >=50% pelanggan sebelumnya online terdampak atau verified PON alarm. ODC dan upstream belum memiliki threshold spesifik, jangan tebak.
- Flapping: 3 disconnect dalam 10 menit. OLT unreachable: 3 consecutive failures. Bedakan collector failure, reachability failure, dan outage pelanggan.
- Optical warning di bawah -25 dBm sebagai awal, sesuaikan perangkat; degradation turun 3 dB dari baseline. High CPU >85% selama 5 menit. High bandwidth threshold belum ditentukan.

## UI/UX
Enterprise NOC, light/dark, responsive desktop/tablet/mobile, collapsible sidebar, realtime indicator, data table pagination/sort/search/filter, traffic/optical chart, global search, notification center, loading/empty/error, critical confirmation, toast, consistent components. Hijau online, merah offline/critical, kuning degraded, abu unknown, biru info, ungu maintenance. Demo mode terpisah dengan label; produksi tanpa dummy.

## Data, stack dan kualitas
MySQL/MariaDB; UTC storage, Asia/Jakarta display. Current state terpisah dari historical metrics. Migration, FK/index/unique/transaction/pagination/retention; backup/approval sebelum destructive change. Schema NMS terpisah jika mungkin. Tabel minimal di DATABASE.md. Stack baseline di DECISIONS.md: Laravel/Vue/Inertia/PHP/TS/Tailwind/Redis/Reverb/Nginx/Supervisor/Docker Compose/Git; REST HTTPS, SNMP/SSH vendor, Chromium/Xvfb/VNC/noVNC, Telegram, Leaflet/OSM, PHPUnit/Pest dan frontend tests. Lockfile wajib setelah resolve. Modular monolith dengan module path yang ditentukan di ARCHITECTURE.md. Aturan kerja dan checkpoint wajib mengikuti AGENTS.md. Roadmap Sprint 0–8 di ROADMAP.md. Aplikasi production-ready hanya setelah uji dan acceptance Sprint 7.

## Deployment decision (S0-002-F)
Pemilik menyetujui arah arsitektur VM QEMU/KVM baru dengan Docker Compose, bukan perubahan produksi. Audit Ubuntu 22.04 LXC adalah baseline existing, bukan spesifikasi VM yang sudah dibuat. Target perencanaan Ubuntu 24.04 LTS, 4 vCPU, 8 GiB, 80 GiB SSD; validasi host, network, backup, keamanan, serta persetujuan eksekusi terpisah diperlukan. Lihat ADR-016 dan VM_DEPLOYMENT_RUNBOOK.md.

## Host preflight (S0-002-G)
Pemilik melaporkan PVE 9.1.1, 8 logical CPU, snapshot load 1%, RAM total 16 GiB dan terpakai 4 GiB (asumsi satuan formulir), storage LVM 1 TB dengan 900 GB tersedia, Proxmox Backup Server tersedia off-host. CPU model, pool dan jenis LVM aktual, media, peak load, reservasi, network identity dan backup/restore belum diverifikasi. Lihat CAPACITY_ASSESSMENT.md. Sizing usulan tetap 4 vCPU / 8 GiB / 80 GiB; provisioning belum diizinkan.

## Parallel development (S0-003-A)
Owner explicitly approves isolated application scaffold in parallel with S0-002 audit. No production or server changes authorized. Master V1.0 scope remains unchanged.
