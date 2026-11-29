#!/usr/bin/env bash
# Read-only local audit. No network calls, secrets, addresses or writes.
set -u
export LC_ALL=C
section() { printf '\n[%s]\n' "$1"; }
has() { command -v "$1" >/dev/null 2>&1; }
run() {
    local label=$1; shift
    printf '%s: ' "$label"
    if ! has "$1"; then printf 'UNAVAILABLE\n'; return 0; fi
    if ! "$@" 2>/dev/null; then printf 'UNAVAILABLE_OR_FAILED\n'; fi
}
section 'NMS FTTH environment audit'
printf 'mode: local read-only\n'
run 'UTC time' date -u '+%Y-%m-%dT%H:%M:%SZ'
section 'Operating system'
if [[ -r /etc/os-release ]]; then
    # Only public distribution identifiers; do not source arbitrary shell text.
    grep -E '^(ID|VERSION_ID|PRETTY_NAME)=' /etc/os-release || true
else printf 'os-release: UNAVAILABLE\n'; fi
run 'Kernel' uname -r
run 'Architecture' uname -m
run 'Available logical CPUs' nproc
if [[ -r /proc/meminfo ]]; then
    awk '/^(MemTotal|MemAvailable|SwapTotal|SwapFree):/ {print}' /proc/meminfo
else printf 'memory: UNAVAILABLE\n'; fi
section 'Filesystem capacity (no device or mount names)'
if has df; then
    for path in / /var /home; do
        if [[ -d "$path" ]]; then
            printf '%s: ' "$path"
            if ! (set -o pipefail; df -Pk -- "$path" 2>/dev/null | awk 'NR==2 {printf "total_kib=%s used_kib=%s available_kib=%s used_pct=%s\n",$2,$3,$4,$5}'); then
                printf 'UNAVAILABLE_OR_FAILED\n'
            fi
        fi
    done
else printf 'df: UNAVAILABLE\n'; fi
section 'Installed tooling (local package metadata only)'
# Avoid executing project package managers or contacting Docker daemon.
if has dpkg-query; then
    for package in php php-cli php8.4-cli composer nodejs npm mariadb-server mysql-server redis-server nginx supervisor docker.io docker-ce docker-compose docker-compose-v2 docker-compose-plugin git python3; do
        if version=$(dpkg-query -W -f='${db:Status-Status} ${Version}' "$package" 2>/dev/null) && [[ "$version" == installed\ * ]]; then
            printf '%s: %s\n' "$package" "${version#installed }"
        else printf '%s: NOT_IN_DPKG_INSTALLED_LIST\n' "$package"; fi
    done
else printf 'dpkg-query: UNAVAILABLE\n'; fi
for tool in php composer node npm mariadb mysql redis-server nginx supervisord docker git python3; do
    if has "$tool"; then printf '%s executable: FOUND\n' "$tool"; else printf '%s executable: NOT_FOUND\n' "$tool"; fi
done
section 'Listening ports (no addresses or process details)'
if has ss; then
    if ! (set -o pipefail; ss -H -lntu 2>/dev/null | awk '{port=$5; sub(/^.*:/,"",port); if (port ~ /^[0-9]+$/) print $1, $2, port}' | sort -u); then
        printf 'ss: UNAVAILABLE_OR_FAILED\n'
    fi
else printf 'ss: UNAVAILABLE\n'; fi
section 'End'
printf 'Review output locally; redact sensitive details before sharing. No target devices contacted.\n'
