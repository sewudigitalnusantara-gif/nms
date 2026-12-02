# NMS FTTH — v0.1.0-dev

NMS FTTH untuk operasional ISP: 400 pelanggan awal dan target 5.000 setelah uji kapasitas. Checkpoint S0-003-A (parsial), melanjutkan S0-002-G mencakup fondasi repository, inventaris empat unit OLT, audit server, konfirmasi server dedicated/expandable dan tidak ada database existing untuk NMS, cgroup v2, ext4, Apache2 pada TCP 80 dan tanpa listener TCP 443/8080 saat audit; LXC terkonfirmasi dan checkout berada di bawah main DocumentRoot Apache; VM QEMU/KVM khusus dengan Docker Compose disetujui untuk perencanaan; host Proxmox 9.1.1 (8 logical CPU, RAM 16 GiB, LVM 1 TB, PBS dilaporkan) layak bersyarat untuk sizing awal; provisioning belum diizinkan; scaffold Laravel/Vue tersedia tetapi runtime belum terverifikasi; belum ada Docker Compose, migration atau koneksi perangkat.

## Mulai
- Baca [MASTER_PROMPT.md](MASTER_PROMPT.md), [AGENTS.md](AGENTS.md), [PROJECT_SPEC](docs/PROJECT_SPEC.md), [PROJECT_STATE](docs/PROJECT_STATE.md), [TASKS](docs/TASKS.md), [HANDOVER](docs/HANDOVER.md).
- Gunakan checkout Git bundle jika tersedia (`git clone --branch main nms-ftth-s0-003-a.bundle nms-ftth`, hanya untuk checkout baru dari folder tempat bundle berada). ZIP adalah snapshot source tanpa metadata Git; jangan menimpa repo yang sudah ada. Bundle dan ZIP merupakan alternatif, bukan dua instalasi.
- Di Ubuntu, dari root repository, jalankan `bash scripts/environment-audit.sh` (tanpa sudo). Untuk menyimpan hasil lokal: `umask 077; mkdir -p .local; bash scripts/environment-audit.sh > .local/environment-audit.txt`. Audit tidak melakukan koneksi jaringan, tidak membaca konfigurasi rahasia, tidak memasang paket.
- Jalankan `bash -n scripts/environment-audit.sh` dan `python3 -m unittest discover -s tests -v` (Python 3.9+ dan PHP 8.4 untuk bootstrap/static tests, bukan pengganti runtime aplikasi).
- Periksa dan redaksi output audit sebelum dikirim. Lihat [ENVIRONMENT_AUDIT](docs/ENVIRONMENT_AUDIT.md) untuk audit perangkat manual. Jangan menjalankan command write.

## Development
Source scaffold Laravel/Vue/Inertia dan manifest dependency tersedia. Composer tidak tersedia, DNS registry gagal, ekstensi PHP kurang; lockfiles dan runtime belum terverifikasi. Ikuti [Development](docs/DEVELOPMENT.md) hanya pada checkout terisolasi di luar document root, bukan LXC existing. Tidak ada instalasi atau perubahan produksi yang diizinkan. S0-002 tetap IN_PROGRESS.

## Dokumentasi
[Capacity assessment](docs/CAPACITY_ASSESSMENT.md) · [OLT inventory](docs/OLT_INVENTORY.md) · [Architecture](docs/ARCHITECTURE.md) · [Database](docs/DATABASE.md) · [API](docs/API_CONTRACT.md) · [Roadmap](docs/ROADMAP.md) · [Decisions](docs/DECISIONS.md) · [Deployment](docs/DEPLOYMENT.md) · [VM runbook](docs/VM_DEPLOYMENT_RUNBOOK.md) · [Test report](docs/TEST_REPORT.md) · [Known issues](docs/KNOWN_ISSUES.md) · [File manifest](docs/FILE_MANIFEST.md) · [Changelog](docs/CHANGELOG.md).
