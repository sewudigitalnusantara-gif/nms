"""Repository-level acceptance checks; no device or network access."""
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = "PROJECT_SPEC ARCHITECTURE DATABASE API_CONTRACT ROADMAP PROJECT_STATE TASKS FILE_MANIFEST CHANGELOG DECISIONS HANDOVER KNOWN_ISSUES TEST_REPORT DEPLOYMENT ENVIRONMENT_AUDIT".split()
MODULES = "Customer PPPoE MikroTik OLT Topology Monitoring Outage RemoteConsole Notification Ticketing NetworkMap System".split()


class BootstrapTests(unittest.TestCase):
    def test_required_documents_exist_and_nonempty(self):
        paths = [ROOT / 'docs' / f'{name}.md' for name in DOCS]
        paths += [ROOT / name for name in ('README.md', 'AGENTS.md', '.env.example', '.gitignore')]
        for path in paths:
            with self.subTest(path=path.name):
                self.assertTrue(path.is_file())
                self.assertTrue(path.read_text().strip())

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
