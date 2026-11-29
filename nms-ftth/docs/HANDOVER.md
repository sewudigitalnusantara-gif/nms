# Handover — S0-002-B

NMS FTTH v0.1.0-dev, Sprint 0, S0-002 IN_PROGRESS, 2026-11-30, main. Obtain current hash via `git rev-parse HEAD`; parent e3113d64bba6c435ea93c3246938c68a859ce2d8. OLT_INVENTORY.md documents three EPON models; CAPACITY_ASSESSMENT.md documents owner server audit and proposed sizing. No functional modules/runtime scaffold or live verification. No production changes.

## Prompt for new chat
> Lanjutkan NMS FTTH dari repository terbaru. Baca MASTER_PROMPT.md, AGENTS.md, docs/PROJECT_SPEC.md, docs/DECISIONS.md, docs/PROJECT_STATE.md, docs/TASKS.md, docs/HANDOVER.md, docs/TEST_REPORT.md, docs/OLT_INVENTORY.md dan docs/CAPACITY_ASSESSMENT.md. Cocokkan source code dan dependency aktual. Jangan ulang S0-001, S0-002-A atau audit Ubuntu batch B. Lanjutkan S0-002-C: verifikasi tipe virtualisasi dan cgroup, pemilik port 80, database existing/backup, audit CCR2004 dan jumlah fisik OLT/ONU. Catat hasil nyata dan batas verifikasi; pertahankan stack dan no production changes. Jangan install paket atau mengubah privilege LXC tanpa persetujuan. Uji batch dan perbarui checkpoint. Komunikasi Indonesia, identifier English.

Use read-only follow-up commands in ENVIRONMENT_AUDIT.md. Share aggregate settings only, no credentials, addresses, serials or customer data. No need to repeat Ubuntu audit unless resources changed. Preserve latest local repository; do not overwrite newer owner work. S0-003 isolated scaffold follows acceptance review, S0-004 Compose only after virtualization/port gates. No installation commands are authorized by this checkpoint.
