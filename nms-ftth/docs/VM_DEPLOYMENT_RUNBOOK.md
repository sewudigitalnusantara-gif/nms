# VM deployment runbook — S0-002-G (planning)

Status: PLANNING ONLY. ADR-016 accepted by owner on 2026-11-30. No provisioning, installation, production or host configuration changes authorized. This runbook is not a shell provisioning script. Stop at each approval gate. Existing LXC/Apache and device configurations must remain unchanged.

## 1. Preflight (read-only, authorized Proxmox administrator)

Use Proxmox GUI node Summary, storage Summary and guest inventory; no Save/Apply/Create. Record PVE version, CPU model/count and typical/peak load, total and available RAM, storage backend/type and usable capacity (including thin-pool data/metadata utilization if relevant), existing reservations, backup target capacity and host health. Check capacity over a representative busy period rather than a single snapshot. Confirm virtualization support and approved bridge/VLAN, management subnet, address reservation and non-overlap with PPPoE pools, LAN, other guests and Compose networks. Do not send actual IPs, credentials or full configurations in chat. Do not change bridge, firewall or routes. If capacity is insufficient or uncertain, stop and agree sizing/host choice.

## 2. Proposed VM specification (not allocated)

| Setting | Proposed value |
|---|---|
| VM name | NMS-FTTH-VM |
| VM ID | Unassigned; admin selects unused ID |
| OS | Ubuntu Server 24.04 LTS amd64; official ISO, verify checksum/signature |
| CPU | 4 vCPU, CPU model subject to host/migration policy |
| RAM | 8192 MiB initial fixed allocation; verify host headroom |
| Disk | 80 GiB SSD-backed if available; VirtIO SCSI; verify usable capacity and backup overhead |
| NIC | VirtIO; approved bridge and VLAN only |
| QEMU Guest Agent | Enable on VM and install guest agent only after approval |
| Network identity | Distinct approved IP/DNS; no reuse of LXC identity |
| Project path | /opt/nms-ftth, non-root deployment identity, no web alias to repository |
| Backup | Separate failure domain, encrypted, destination unassigned |

Sizing is a planning target, not benchmark evidence. VM ID, storage pool, network details, ISO version, firmware type and machine type remain administrator decisions. No requirement to change existing LXC privileges or install Docker on hypervisor.

## 3. Staged execution — requires separate approval

1. Record approved VM spec, available host headroom, backup destination, network identity, rollback owner and maintenance/change ticket. Obtain explicit provisioning approval. Create only new VM through authorized Proxmox admin; do not alter existing LXC. Attach verified ISO and install Ubuntu with non-root admin, SSH key authentication and restricted management access. Record actual configuration and package versions privately. Avoid blanket service/firewall changes.
2. Re-audit guest before installing runtime. Expected virtualization kvm or qemu, OS Ubuntu 24.04 LTS, architecture amd64, CPU/RAM/disk consistent with approved sizing; account for OS/filesystem overhead. Verify guest health, unique address, DNS/time synchronization, no unexpected listeners and approved routes. Do not copy LXC IP, secrets or web root.
3. After separate runtime installation approval, use official Docker repository instructions for Ubuntu 24.04, verify signing key/repository and choose compatible exact package versions, record Engine/Compose versions. Docker group/socket is effectively privileged: restrict access, never mount socket in app services. No privileged containers, disabled sandbox, host network, or weakened host isolation by default. Do not disable Docker firewall management or rely solely on UFW for published ports. Validate effective ingress/egress including IPv6 where enabled.
4. S0-003 creates Laravel/Vue scaffold and lockfiles in isolated developer environment; S0-004 implements and tests Compose files, image pins, persistent volumes, health checks and resource limits. This snapshot has no runtime manifests; do not run composer install, npm install, artisan or docker compose up from it. Transfer reviewed source via authenticated channel, verify digest and commit. Do not overwrite existing checkout or include secrets in archives. Deploy to non-served path; Nginx root Laravel public/ only. Existing LXC checkout remains a separate security issue: inspect served roots/aliases and arrange separately approved remediation; no sensitive HTTP requests.
5. First run only isolated development/test with mock integration and no production targets. Verify DB/Redis/Reverb connectivity internally, migrations against new disposable database, build/tests, health, restart persistence and secrets protection. Device integration and remote browser disabled. Enable production device read-only pilot only after separately approved access, certificate trust, request limits and failure tests. No device writes until Sprint 5 gates and explicit authorization.

## 4. Network access plan (not applied)

| Flow | Proposed policy |
|---|---|
| Admin to VM SSH TCP 22 | Approved management source only; no public exposure |
| Nginx development host TCP 8080 | Loopback 127.0.0.1 only; approved SSH tunnel if needed |
| Nginx production TCP 443 | Authorized management/NOC source, valid TLS; approval and verification before publish |
| MariaDB TCP 3306, Redis TCP 6379 | Internal service networks; no host port publish |
| Reverb internal TCP 8081 candidate | Internal; external WebSocket via authenticated TLS reverse proxy |
| VNC/noVNC | Disabled; no direct publish; Sprint 5 isolation tests required |
| VM to CCR2004 REST HTTPS | Disabled until actual endpoint/port, source IP, read-only rights and TLS verified |
| VM to OLT SNMP/SSH | Disabled until approved per-device transport/ports and least privilege verified |
| VM to DNS/NTP/package registries | Approved infrastructure destinations only as needed |
| Backup transport | Approved encrypted off-host destination only |

No arbitrary diagnostic/remote targets. No IP or vendor port inferred. New VM listener availability must be checked independently. Test unauthorized access from an approved test client; validate policy at Proxmox/guest/Docker layers without changing production routing. Docker bridge subnets must not overlap management or customer pools. Remote gateway egress controls are separate Sprint 5 work.

## 5. Acceptance gates (all NOT RUN on target)

| Gate | Expected evidence | State |
|---|---|---|
| Host preflight | Spare capacity, verified storage, approved network identity and backup target | PENDING |
| Authorization | Explicit approval for VM provisioning and later install/deployment stages | PENDING |
| Guest baseline | Audit identifies new VM, OS, resources, disk, listeners, time, network | NOT RUN |
| Runtime | Exact Docker/Compose versions, isolation and resource checks | NOT RUN |
| Application | Lockfiles/image pins, build, tests, DB migrations only to new schema, queue/Reverb health | NOT RUN |
| Security | Non-served source, no secrets exposure, unauthorized ports blocked, least privilege | NOT RUN |
| Backup/restore | Successful encrypted off-host backup and isolated restore; recorded RPO/RTO | NOT RUN |
| Pilot | 400-customer read-only monitoring, measured resource/latency and failure behavior | NOT RUN |

Guest verification commands after separately approved provisioning (read-only; run inside new VM, not old LXC or host):

```bash
systemd-detect-virt
cat /etc/os-release
uname -m
nproc
free -h
df -h /
ss -ltn
timedatectl status
```

After separately approved runtime installation, `docker version` and `docker compose version` may be run by an authorized administrator. No packages installed by this runbook. Share sanitized summaries only. Existing audit script remains available after copying repository to safe path.

## 6. Backup and rollback plan

Before changes: record approved config, source commit, image digests (when available), storage/volume mapping and backup plan; ensure independent off-host destination, encryption and recovery-key custody. For application deployment, retain DB-consistent backup (not a live file copy), persistent uploads, config and application key/required secrets through secure channels. VM snapshots alone are not independent backups. Define RPO/RTO with owner before production; test isolated restore of VM/application/database, compare counts and critical integrity, verify access and record measured recovery time. Do not assume guest agent guarantees application-level consistency.

If preflight fails, stop without changes. If new VM fails after approved creation, isolate or stop **only the new VM** after administrator approval, preserve logs/data and leave existing LXC and network unchanged. Do not delete VM/disks or volumes automatically. If future application rollout fails, disable integration, stop affected NMS services, revert to prior pinned app/config only if schema compatible; otherwise use tested restore plan with explicit downtime/data-loss approval. No destructive migrations or `docker compose down -v` as routine rollback. Verify existing service availability and document outcome. No rollback currently required because no production action occurred.

## References
- https://pve.proxmox.com/pve-docs/ (use installed version's VM and backup guidance)
- https://docs.docker.com/engine/install/ubuntu/
- https://docs.docker.com/engine/network/port-publishing/
- https://docs.docker.com/engine/network/packet-filtering-firewalls/

## S0-002-G preflight addendum (owner report)
Host snapshot recorded in CAPACITY_ASSESSMENT.md: PVE 9.1.1, 8 logical CPU, 1% load, 16 GiB total/4 GiB used, reported LVM 1 TB/900 GB available and off-host PBS. Preliminary capacity gate: CONDITIONAL, not PASS. Existing workloads remain online. No sizing change and no VM allocation. The host preflight row above stays PENDING until the following are verified locally by authorized administrator:

- CPU model and KVM support, representative busy-period utilization, RAM/CPU commitments of guests and safe host reserve (4 GiB is theoretical before overhead).
- Active target storage ID supporting VM disk images; confirm lvm versus lvmthin, usable capacity, media health and thin pool data/metadata if applicable. No conversion/resize needed or authorized by this report. Select separate ISO-capable storage and verified Ubuntu 24.04 LTS ISO.
- Unused VM ID, approved bridge/VLAN and distinct IP/DNS with no overlap; verify routes/access policy, no network changes by this checklist.
- PBS reachable from approved host with a selected datastore, adequate capacity, scoped account, encryption/key custody and retention plan. Actual backup and isolated restore remain NOT RUN. Confirm PBS is a separate failure domain. VM backup does not replace database-consistent backup.
- Obtain explicit permission for new VM provisioning (separate from accepted architecture). No creation or package installation now. No LXC changes. Old checkout exposure still unresolved.

After these checks, document exact settings privately in the admin change record and request approval; share only sanitized summaries. CCR2004 and four OLT per-unit inventory remain separate read-only audit tasks. They are not technical prerequisites for offline scaffold work; starting S0-003 in isolated workspace before S0-002 closure needs separate sequencing approval per F checkpoint.
