# Handover — S0-002-C (partial)

NMS FTTH v0.1.0-dev, Sprint 0, S0-002 IN_PROGRESS, 2026-11-30, main. Current hash via `git rev-parse HEAD`; parent 118324fc3fd7319b31e1ebf03445bb569296857f. OLT_INVENTORY.md and CAPACITY_ASSESSMENT.md hold owner evidence. Dedicated expandable server, no existing NMS DB, HSGQ 1/HIOSO 2/Fujitomo 1. No runtime code or production changes.

## Prompt for new chat
> Lanjutkan NMS FTTH dari repository terbaru. Baca MASTER_PROMPT.md, AGENTS.md, docs/PROJECT_SPEC.md, docs/DECISIONS.md, docs/PROJECT_STATE.md, docs/TASKS.md, docs/HANDOVER.md, docs/TEST_REPORT.md, docs/OLT_INVENTORY.md dan docs/CAPACITY_ASSESSMENT.md. Periksa source code dan dependency aktual. Jangan ulang S0-001, batch A/B atau konfirmasi batch C yang sudah ada. Lanjutkan S0-002-C: virtualisasi/cgroups/filesystem, pemilik port 80 dan ketersediaan 443/8080, audit CCR2004, firmware dan jumlah PON/ONU per unit, backup off-host. Catat pengujian aktual dan batas verifikasi. Jangan install, resize atau mengubah privilege/perangkat tanpa persetujuan. Pertahankan stack, perbarui checkpoint. Komunikasi Indonesia, identifier English.

Use read-only commands in ENVIRONMENT_AUDIT.md. Share aggregate settings only. No credentials, IPs, serials or customer data. Preserve newer owner work; do not overwrite checkout. S0-003 isolated scaffold follows acceptance review; S0-004 Compose after infrastructure gates. No installation authorized.
