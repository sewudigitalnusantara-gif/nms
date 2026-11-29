"""Repository-level acceptance checks; no device or network access."""
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = "PROJECT_SPEC ARCHITECTURE DATABASE API_CONTRACT ROADMAP PROJECT_STATE TASKS FILE_MANIFEST CHANGELOG DECISIONS HANDOVER KNOWN_ISSUES TEST_REPORT DEPLOYMENT ENVIRONMENT_AUDIT OLT_INVENTORY CAPACITY_ASSESSMENT".split()
MODULES = "Customer PPPoE MikroTik OLT Topology Monitoring Outage RemoteConsole Notification Ticketing NetworkMap System".split()


class BootstrapTests(unittest.TestCase):
    def test_required_documents_exist_and_nonempty(self):
        paths = [ROOT / 'docs' / f'{name}.md' for name in DOCS]
        paths += [ROOT / name for name in ('README.md', 'MASTER_PROMPT.md', 'AGENTS.md', '.env.example', '.gitignore')]
        for path in paths:
            with self.subTest(path=path.name):
                self.assertTrue(path.is_file())
                self.assertTrue(path.read_text().strip())

    def test_olt_inventory_preserves_owner_reports(self):
        inventory = (ROOT / 'docs' / 'OLT_INVENTORY.md').read_text()
        for row in (
            '| HSGQ | HSGQ-E04I | HSGQ-E04I_I_V3.2.5C_Rel | EPON | v3 | UNVERIFIED |',
            '| HIOSO | HA7304V | V1.1.22 | EPON | Unknown | UNVERIFIED |',
            '| Fujitomo | E08L3 | V1.03.B16 | EPON | Unknown | UNVERIFIED |',
        ):
            self.assertIn(row, inventory)
        self.assertIn('No OIDs', inventory)

    def test_capacity_checkpoint_stays_in_progress(self):
        tasks = (ROOT / 'docs' / 'TASKS.md').read_text()
        self.assertIn('| S0-002 | IN_PROGRESS |', tasks)
        for name in ('PROJECT_STATE', 'HANDOVER'):
            text = (ROOT / 'docs' / f'{name}.md').read_text()
            self.assertIn('S0-002-C', text)
            self.assertIn('CAPACITY_ASSESSMENT.md', text)
            self.assertIn('OLT_INVENTORY.md', text)

    def test_owner_server_audit_preserved(self):
        evidence = (ROOT / 'docs' / 'CAPACITY_ASSESSMENT.md').read_text()
        for row in (
            '| OS | Ubuntu 22.04.5 LTS |',
            '| Kernel | 6.17.2-1-pve |',
            '| Logical CPUs | 3 |',
            '| MemTotal (KiB) | 4620288 |',
            '| MemAvailable (KiB) | 4571717 |',
            '| Root total (KiB) | 20466256 |',
            '| Root available (KiB) | 18369488 |',
            '| Listening TCP | 22, 25, 53, 80 |',
            '| Listening UDP | 53 |',
        ):
            self.assertIn(row, evidence)
        self.assertIn('No upgrade, privileged LXC', evidence)
        self.assertIn('S0-002 remains IN_PROGRESS', evidence)

    def test_capacity_model_arithmetic(self):
        evidence = (ROOT / 'docs' / 'CAPACITY_ASSESSMENT.md').read_text()
        budgets = [768, 512, 384, 256, 192, 128, 128]
        self.assertIn(f'| Total | {sum(budgets)} |', evidence)
        for count in (400, 5000):
            daily = count * (86400 // 300)
            monthly = daily * 30
            low, high = (monthly * size / (1024 ** 3) for size in (128, 256))
            self.assertIn(f'| {count} | {daily} | {monthly} | {low:.2f}–{high:.2f} |', evidence)

    def test_owner_infrastructure_confirmation_preserved(self):
        capacity = (ROOT / 'docs' / 'CAPACITY_ASSESSMENT.md').read_text()
        for row in ('| Server purpose | Dedicated NMS |', '| Resource expandable | Yes |',
                    '| Existing NMS database | None |',
                    '| Physical OLT units | 4 (HSGQ 1, HIOSO 2, Fujitomo 1) |'):
            self.assertIn(row, capacity)
        self.assertIn('No allocation changed', capacity)

    def test_physical_olt_unit_counts(self):
        inventory = (ROOT / 'docs' / 'OLT_INVENTORY.md').read_text()
        counts = {'HSGQ': ('HSGQ-E04I', 1), 'HIOSO': ('HA7304V', 2),
                  'Fujitomo': ('E08L3', 1)}
        for vendor, (model, count) in counts.items():
            self.assertIn(f'| {vendor} | {model} | {count} |', inventory)
        self.assertIn(f'| Total | 3 models | {sum(c for _, c in counts.values())} |', inventory)
        self.assertIn('not actual hostnames', inventory)

    def test_module_reservations(self):
        actual = {p.name for p in (ROOT / 'app' / 'Modules').iterdir() if p.is_dir()}
        self.assertEqual(actual, set(MODULES))
        for name in MODULES:
            self.assertTrue((ROOT / 'app' / 'Modules' / name / '.gitkeep').is_file())

    def test_safe_environment_defaults(self):
        config = dict(line.split('=', 1) for line in (ROOT / '.env.example').read_text().splitlines() if line and not line.startswith('#'))
        for key in ('APP_DEBUG', 'NMS_DEVICE_INTEGRATION_ENABLED', 'NMS_DEVICE_WRITE_ENABLED', 'NMS_REMOTE_CONSOLE_ENABLED', 'NMS_DEMO_MODE', 'NMS_MOCK_DRIVER_ENABLED'):
            self.assertEqual(config[key], 'false', key)
        for key in ('APP_KEY', 'DB_PASSWORD', 'REDIS_PASSWORD', 'REVERB_APP_SECRET', 'REVERB_APP_KEY', 'TELEGRAM_BOT_TOKEN'):
            self.assertEqual(config[key], '', key)
        self.assertEqual(config['NMS_REMOTE_MAX_SESSIONS'], '1')

    def test_gitignore_secret_patterns(self):
        patterns = set((ROOT / '.gitignore').read_text().splitlines())
        self.assertTrue({'.env', '.env.*', '!.env.example', '/.local/', '/backups/', '*.key'}.issubset(patterns))

    def test_audit_bash_syntax(self):
        subprocess.run(['bash', '-n', str(ROOT / 'scripts' / 'environment-audit.sh')], check=True, timeout=10)

    def test_audit_smoke(self):
        result = subprocess.run(['bash', str(ROOT / 'scripts' / 'environment-audit.sh')], check=True, text=True, capture_output=True, timeout=30)
        for section in ('[Operating system]', '[Filesystem capacity (no device or mount names)]', '[Listening ports (no addresses or process details)]', '[End]'):
            self.assertIn(section, result.stdout)
        self.assertIn('No target devices contacted.', result.stdout)
        self.assertEqual(result.stderr, '')

    def test_listening_port_rows_do_not_include_addresses(self):
        result = subprocess.run(['bash', str(ROOT / 'scripts' / 'environment-audit.sh')], check=True, text=True, capture_output=True, timeout=30)
        rows = result.stdout.split('[Listening ports (no addresses or process details)]', 1)[1].split('[End]', 1)[0].strip().splitlines()
        for row in rows:
            if row.startswith('ss: '):
                continue
            protocol, state, port = row.split()
            self.assertIn(protocol, ('tcp', 'udp'))
            self.assertTrue(state)
            self.assertTrue(port.isdigit())
            self.assertLessEqual(int(port), 65535)


if __name__ == '__main__':
    unittest.main()
