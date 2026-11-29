# AGENTS.md — NMS FTTH

## Otoritas dan alur kerja
1. Baca source code dan migration aktual, lalu `MASTER_PROMPT.md`, `docs/PROJECT_SPEC.md`, keputusan yang disetujui di `docs/DECISIONS.md`, `docs/PROJECT_STATE.md`, `docs/HANDOVER.md`, `docs/TASKS.md`, dan `docs/ROADMAP.md`. Riwayat chat hanya tambahan. Identifikasi konflik sebelum perubahan.
2. Gunakan bahasa Indonesia untuk komunikasi/dokumentasi; English untuk identifier, class, function, namespace, database dan API. Gunakan Laravel, Vue 3, Inertia, PHP, TypeScript, Tailwind, MariaDB/MySQL, Redis, Reverb, Nginx, Supervisor/systemd, Docker Compose dan Git. Modular monolith; perubahan stack/kontrak/schema/folder memerlukan alasan dan persetujuan.
3. Satu sprint/task/batch kecil; selesaikan satu file utuh sebelum berikutnya. Berikan path, file lengkap untuk file baru atau patch terhadap versi aktual. Jangan memakai placeholder implementasi, mengulang modul selesai, atau menimpa tanpa inspeksi dependency. Perbaiki akar masalah secara lokal.
4. Pisahkan controller, service, adapter, policy, validation, DTO jika diperlukan; gunakan dependency injection dan transaksi. Business logic bukan di UI/controller. Test critical behavior, failure, authorization, concurrency dan idempotency. Gunakan PSR-12, typed PHP dan TypeScript strict sebagai target; ikuti formatter repo aktual.
5. Verifikasi versi resmi, resolve dependency, commit lockfile dan pin container image sebelum deployment. Jangan mengarang hasil test, commit, OID, IP, firmware, CLI, credential atau capability. Catat asumsi dan status UNVERIFIED/UNSUPPORTED.
6. Gunakan env/secrets, jangan commit password, token, private key, data pelanggan, audit export, atau backup. Jangan import password PPPoE. Validasi TLS, RBAC least privilege, rate limit dan audit. Mock hanya development/test; tidak ada dummy production.
7. Production read-only dahulu. Jangan menjalankan perintah destruktif, mengubah perangkat atau memasang agent tanpa persetujuan eksplisit. Inspeksi DB sebelum migration; gunakan schema NMS terpisah. Backup dan rollback wajib untuk perubahan kritis. Tidak ada pemutusan pelanggan pada fase awal.
8. Polling gagal => UNKNOWN/stale, bukan mass OFFLINE. Jangan tebak ODP dari OLT atau samakan MAC PPPoE/ONU. Remote gateway hanya ke sesi pelanggan valid dengan network egress enforcement.
9. Setiap batch: jalankan test yang tersedia, bedakan actual/expected/not run, perbarui PROJECT_STATE, TASKS, CHANGELOG, HANDOVER, TEST_REPORT, FILE_MANIFEST/DECISIONS/KNOWN_ISSUES jika relevan. DONE hanya jika acceptance criteria terpenuhi. Status: TODO, IN_PROGRESS, BLOCKED, IMPLEMENTED, TESTED, DONE.
10. Checkpoint: nama/versi, sprint/task, tanggal, branch/hash aktual, modul selesai/berjalan, file baru/ubah, migration/dependency, command, hasil test, error, risiko, konfigurasi, next task, langkah dan prompt chat baru. Jangan klaim file tersimpan jika hanya teks. Berhenti pada batas file utuh jika output terbatas.

## Format respons pengembangan
Current state; sprint/task; tujuan; file; implementasi; instalasi/config; testing expected; actual results; risiko/asumsi/blocker; checkpoint; next task.
