# OLT inventory — S0-002-A

Updated: 2026-11-30. Source: owner-provided inventory in conversation. Three model/firmware combinations reported; physical unit counts now reported in S0-002-C; connectivity and installed firmware per unit have not been independently checked. No device connection or configuration change was made.

| Vendor | Model | Firmware (owner report) | PON | SNMP (owner report) | SNMP runtime validation |
|---|---|---|---|---|---|
| HSGQ | HSGQ-E04I | HSGQ-E04I_I_V3.2.5C_Rel | EPON | v3 | UNVERIFIED |
| HIOSO | HA7304V | V1.1.22 | EPON | Unknown | UNVERIFIED |
| Fujitomo | E08L3 | V1.03.B16 | EPON | Unknown | UNVERIFIED |

## Physical inventory — S0-002-C (owner report, 2026-11-30)

| Vendor | Model | Units |
|---|---|---:|
| HSGQ | HSGQ-E04I | 1 |
| HIOSO | HA7304V | 2 |
| Fujitomo | E08L3 | 1 |
| Total | 3 models | 4 |

Proposed internal identifiers, not actual hostnames or verified asset identities: `OLT-HSGQ-01`, `OLT-HIOSO-01`, `OLT-HIOSO-02`, `OLT-FUJITOMO-01`. Separate asset IDs and connection configuration per physical unit, share driver family only where compatible. Verify firmware and capabilities per unit, especially both HIOSO. Do not infer total PON count or ONU distribution from model names, nominal capacity or subscriber count. No devices registered in database yet.

## External evidence and limitations
- HIOSO HA7304V official product page: https://en.hioso.com/Products_detail_1/61.html — documents four EPON ports, nominal 256 ONU capacity and SNMP/web/CLI management. SNMP version and installed firmware behavior remain unverified. Capacity is not actual occupancy or usable bandwidth.
- HIOSO official firmware listing: https://en.hioso.com/Download_detail/4.html — identifies HA7304V family; V1.1.32 listing is not evidence that V1.1.22 has the same behavior. No firmware update recommended or authorized.
- HSGQ official catalog: https://www.hsgq.com/download.html — no exact model/firmware MIB established in this review. Secondary distributor listing https://aratech.co.id/produk?search=HSGQ describes E04I as four-port EPON; verify physical ports locally. Do not substitute E04ID/E04R/E04L firmware or OID mappings.
- Fujitomo E08L3: no sufficiently reliable model-specific technical reference found in this review. PON port count, SNMP/SSH, MIB and limits remain unknown. Do not infer from model name or another OEM.

## Candidate adapter profiles (planning only)
| Driver | Model | Firmware | Technology | Candidate transport | Status |
|---|---|---|---|---|---|
| HsgqDriver | HSGQ-E04I | HSGQ-E04I_I_V3.2.5C_Rel | EPON | SNMP v3 | UNVERIFIED |
| HiosoDriver | HA7304V | V1.1.22 | EPON | SNMP, version pending | UNVERIFIED |
| FujitomoDriver | E08L3 | V1.03.B16 | EPON | Discovery pending | UNVERIFIED |

All driver capabilities (test connection, system info, PON/ONU discovery, ONU state, serial/MAC, optical RX/TX, LOS, Dying Gasp, last down reason, traps and SSH) are UNVERIFIED for all three installed firmware combinations. GenericSnmpDriver does not imply vendor-specific metric support. UNSUPPORTED requires evidence. No OIDs, mappings, driver code, credentials or device IPs added. Proposed pilot order HSGQ, HIOSO, Fujitomo; retain GPON extensibility.

## Safe follow-up
Use existing authorized management GUI, without Save/Apply/Enable/Upgrade. For each physical unit record model/firmware, PON count and active ports, aggregate ONU counts per PON, SNMP enabled state/version/port, access read-only status and source restriction, vendor MIB availability, and optical/status/alarm screens. For SNMP v3 record security level and auth/privacy algorithm names only, not username, keys or passwords. Prefer authPriv where supported; no automatic downgrade to v2c. If SNMP is disabled or privileges are unclear, stop and request explicit approval before changes. Do not enable Telnet or scan the network. Redact IP addresses, MAC/SN, credentials and subscriber details. Keep raw evidence locally in ignored .local/; share sanitized counts/settings only.

A later approved pilot should query one device using its existing authorized read-only credentials, verified standard/vendor MIB definitions, bounded requests, low concurrency, timeouts and backoff. Compare identity, port indexing, ONU identifiers, units/scaling, sentinel values and alarm semantics against the local GUI. Stop on abnormal device load or errors; failed collection yields UNKNOWN, not mass OFFLINE. No live polling in this batch.

## Remaining S0-002 acceptance
Ubuntu audit recorded in batch B; physical counts and absence of an existing NMS DB reported in batch C. CCR2004 sanitized resource/REST service summary, ONU distribution, per-unit firmware and management path remain pending. Actual driver integration/testing is Sprint 3, not S0-002. Capacity assessment incomplete; do not mark task DONE yet.
