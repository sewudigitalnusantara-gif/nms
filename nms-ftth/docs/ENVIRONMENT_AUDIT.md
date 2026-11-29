# Environment audit (S0-002 input)

## Known / pending
Known by owner: dedicated expandable Ubuntu 22.04.5 host, same LAN with CCR2004, 400 initial customers, PPP Secret, OLT units HSGQ 1/HIOSO 2/Fujitomo 1, no existing NMS database. Batch B audit records 3 CPU, RAM/disk, runtime inventory and listening ports; see CAPACITY_ASSESSMENT.md. Huawei modem remains assumption. Pending: virtualization, effective cgroups, filesystem type, service owners/port availability, target DB provisioning and backup policy, management routing/firewall/VLAN, router actual version/health/REST HTTPS status and cert trust, OLT per-unit port counts, MIB/SNMP/SSH live validation (model/firmware/PON identified by owner; see OLT_INVENTORY.md), ONU models/count, PPPoE IP pools and overlap, ODP mapping availability, syslog/event capabilities, Telegram and domain/TLS requirements. Do not send IPs/credentials/customer identifiers in chat.

## Local Ubuntu audit
Run `bash scripts/environment-audit.sh` as a non-root user. Script uses local system information, does not open a network connection, inspect environment variables, dump processes or configuration, or change system state. It reports port/protocol/state without addresses; output still review before sharing. Missing tools are reported as unavailable; an unsuccessful command is not a failed server. No package install or sudo needed. Optional administrator inspection of DB metadata and network routes is a separate approved local task; share summarized results only, never credentials or full config.

## MikroTik read-only manual checks
In existing authorized RouterOS terminal, run individually (no new login account/service changes):
```routeros
/system resource print
/system routerboard print
/ip service print where name=www-ssl
/ppp active print count-only
/ppp secret print count-only
```
Review locally and share only OS version, board model, CPU/memory/storage summaries, HTTPS service enabled/disabled and port if relevant, and counts. Routerboard output may contain serial; service output may contain management addresses/certificate names; redact. No `export`, `/ppp secret print` without count-only, credential data or full log dumps. If a command is unsupported stop that command and record it; do not change device. REST requires running HTTPS service and trusted certificate; do not enable it here. No direct REST call until an approved dedicated read-only account and allowed source IP, TLS and endpoint fields are verified. Built-in read group may include rights beyond intended; design custom least-privilege policy in later task.

## OLT / modem
See OLT_INVENTORY.md for reported models, firmware and EPON technology. Inventory remaining per-unit firmware and port counts, management protocols, vendor MIB source, ONU/ONT model, device count, existing management path via local labels or already authorized GUI. No SNMP walk/SSH command guessed. No scan, reset or reprovision. Record unknown as UNVERIFIED. ODP mapping is a field inventory task.

## S0-002-B follow-up (local read-only)
Run on the Ubuntu guest, not the Proxmox host. No sudo necessary for most commands; current authorized root may inspect process names without sharing IDs or addresses. No file is changed.
```bash
systemd-detect-virt || true
stat -fc %T /sys/fs/cgroup
for f in cpu.max memory.max memory.swap.max memory.current; do
  if [ -r "/sys/fs/cgroup/$f" ]; then printf '%s: ' "$f"; cat "/sys/fs/cgroup/$f"; fi
done
for f in /sys/fs/cgroup/cpu/cpu.cfs_quota_us /sys/fs/cgroup/cpu/cpu.cfs_period_us /sys/fs/cgroup/memory/memory.limit_in_bytes; do
  if [ -r "$f" ]; then printf '%s: ' "${f##*/}"; cat "$f"; fi
done
findmnt -n -o FSTYPE --target /
for port in 80 443 8080; do
  printf '\nTCP port %s (process names only):\n' "$port"
  ss -H -ltnp "sport = :$port" | grep -oE '"[^"]+"' | sort -u || true
done
```
Empty process-name output is not proof of free port (permissions/process metadata may be missing). Check locally with `ss -ltnp` if needed, share only port and process name, no addresses/PIDs. A missing cgroup path means unavailable, not unlimited; report `max` if explicitly returned. Owner confirmed dedicated server, expandable resources, no existing NMS database in batch C. Do not ask again unless configuration changes. Confirm backup destination and per-unit ONU counts separately. No installation or service restart.
