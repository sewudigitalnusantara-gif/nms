"""Static scaffold checks only; PHPUnit and frontend runtime are separate."""
import json
from pathlib import Path
import subprocess
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

class ScaffoldTests(unittest.TestCase):
    def test_manifest_constraints(self):
        composer = json.loads((ROOT / 'composer.json').read_text())
        package = json.loads((ROOT / 'package.json').read_text())
        self.assertEqual(composer['require']['php'], '~8.4.0')
        self.assertEqual(composer['require']['laravel/framework'], '^13.17')
        self.assertEqual(composer['require']['inertiajs/inertia-laravel'], '^3.0')
        self.assertEqual(package['dependencies']['@inertiajs/vue3'], '^3.0.0')
        self.assertTrue(json.loads((ROOT / 'tsconfig.json').read_text())['compilerOptions']['strict'])
        self.assertEqual((ROOT / '.nvmrc').read_text().strip(), '24')

    def test_php_syntax(self):
        paths = [ROOT / 'artisan']
        for directory in ['app', 'bootstrap', 'config', 'routes', 'public', 'tests']:
            paths.extend((ROOT / directory).rglob('*.php'))
        for path in paths:
            with self.subTest(path=path.name):
                subprocess.run(['php', '-l', str(path)], check=True, capture_output=True, timeout=10)

    def test_scaffold_boundary(self):
        controller = (ROOT / 'app/Modules/System/Http/Controllers/FoundationController.php').read_text()
        self.assertIn("abort_unless(app()->environment('local', 'testing'), 404)", controller)
        self.assertIn("Inertia::render('Foundation'", controller)
        self.assertTrue((ROOT / 'resources/js/pages/Foundation.vue').is_file())
        self.assertIn('DEVELOPMENT ONLY', (ROOT / 'resources/js/pages/Foundation.vue').read_text())
        self.assertFalse((ROOT / 'database/migrations').exists())

    def test_test_profile_is_isolated(self):
        env = {e.attrib['name']: e.attrib['value'] for e in ET.parse(ROOT / 'phpunit.xml').findall('./php/env')}
        for k, v in {'APP_ENV':'testing','SESSION_DRIVER':'array','CACHE_STORE':'array','QUEUE_CONNECTION':'sync','BROADCAST_CONNECTION':'null','INERTIA_SSR_ENABLED':'false','INERTIA_DEVTOOLS_ENABLED':'false'}.items():
            self.assertEqual(env[k], v)
        for k in ['NMS_DEVICE_INTEGRATION_ENABLED','NMS_DEVICE_WRITE_ENABLED','NMS_REMOTE_CONSOLE_ENABLED','NMS_DEMO_MODE','NMS_MOCK_DRIVER_ENABLED']:
            self.assertEqual(env[k], 'false')

    def test_parallel_checkpoint(self):
        tasks = (ROOT / 'docs/TASKS.md').read_text()
        self.assertIn('| S0-002 | IN_PROGRESS |', tasks)
        self.assertIn('| S0-003 | IN_PROGRESS |', tasks)
        self.assertIn('S0-003-B (BLOCKED)', (ROOT / 'docs/PROJECT_STATE.md').read_text())
