# NMS FTTH — v0.1.0-dev

NMS FTTH untuk operasional ISP: 400 pelanggan awal dan target 5.000 setelah uji kapasitas. Checkpoint S0-002-C (parsial) mencakup fondasi repository, inventaris empat unit OLT, audit server, konfirmasi server dedicated/expandable dan tidak ada database existing untuk NMS; belum ada aplikasi Laravel, Docker Compose, migration atau koneksi perangkat.

## Mulai
- Baca [MASTER_PROMPT.md](MASTER_PROMPT.md), [AGENTS.md](AGENTS.md), [PROJECT_SPEC](docs/PROJECT_SPEC.md), [PROJECT_STATE](docs/PROJECT_STATE.md), [TASKS](docs/TASKS.md), [HANDOVER](docs/HANDOVER.md).
- Gunakan checkout Git bundle jika tersedia (`git clone --branch main nms-ftth-s0-002-c.bundle nms-ftth`, hanya untuk checkout baru dari folder tempat bundle berada). ZIP adalah snapshot source tanpa metadata Git; jangan menimpa repo yang sudah ada. Bundle dan ZIP merupakan alternatif, bukan dua instalasi.
- Di Ubuntu, dari root repository, jalankan `bash scripts/environment-audit.sh` (tanpa sudo). Untuk menyimpan hasil lokal: `umask 077; mkdir -p .local; bash scripts/environment-audit.sh > .local/environment-audit.txt`. Audit tidak melakukan koneksi jaringan, tidak membaca konfigurasi rahasia, tidak memasang paket.
- Jalankan `bash -n scripts/environment-audit.sh` dan `python3 -m unittest discover -s tests -v` (Python 3.9+ hanya untuk test bootstrap, bukan runtime aplikasi).
- Periksa dan redaksi output audit sebelum dikirim. Lihat [ENVIRONMENT_AUDIT](docs/ENVIRONMENT_AUDIT.md) untuk audit perangkat manual. Jangan menjalankan command write.

## Development
Laravel scaffold, Docker Compose dan konfigurasi runtime menyusul. `.env.example` hanya draft nonoperasional. Jangan menjalankan `artisan`, `composer install`, `npm install`, atau `docker compose up` pada snapshot ini karena manifest belum ada. Tidak perlu mengubah server produksi untuk S0-001.

## Dokumentasi
[Capacity assessment](docs/CAPACITY_ASSESSMENT.md) · [OLT inventory](docs/OLT_INVENTORY.md) · [Architecture](docs/ARCHITECTURE.md) · [Database](docs/DATABASE.md) · [API](docs/API_CONTRACT.md) · [Roadmap](docs/ROADMAP.md) · [Decisions](docs/DECISIONS.md) · [Deployment](docs/DEPLOYMENT.md) · [Test report](docs/TEST_REPORT.md) · [Known issues](docs/KNOWN_ISSUES.md) · [File manifest](docs/FILE_MANIFEST.md) · [Changelog](docs/CHANGELOG.md).
