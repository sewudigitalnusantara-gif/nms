# Environment audit (S0-002 input)

## Known / pending
Known by owner: Ubuntu host, same LAN with CCR2004, 400 active customers, PPP Secret, OLT vendors HSGQ/HIOSO/Fujitomo. CPU 4 core and Huawei modem are assumptions. Pending: Ubuntu release, kernel/arch, actual CPU/RAM/disk/filesystem usage, installed runtimes and Compose, listening ports/services, existing DB/version/schema/backup policy, management routing/firewall/VLAN, router actual version/health/REST HTTPS status and cert trust, OLT exact model/firmware/PON type/MIB/SNMP/SSH support, ONU models/count, PPPoE IP pools and overlap, ODP mapping availability, syslog/event capabilities, Telegram and domain/TLS requirements. Do not send IPs/credentials/customer identifiers in chat.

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
Inventory model, firmware, GPON/EPON, management protocols, vendor MIB source, ONU/ONT model, device count, existing management path via local labels or already authorized GUI. No SNMP walk/SSH command guessed. No scan, reset or reprovision. Record unknown as UNVERIFIED. ODP mapping is a field inventory task.
