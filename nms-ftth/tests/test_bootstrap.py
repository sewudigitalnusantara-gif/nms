"""Repository-level acceptance checks; no device or network access."""
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = "PROJECT_SPEC ARCHITECTURE DATABASE API_CONTRACT ROADMAP PROJECT_STATE TASKS FILE_MANIFEST CHANGELOG DECISIONS HANDOVER KNOWN_ISSUES TEST_REPORT DEPLOYMENT ENVIRONMENT_AUDIT OLT_INVENTORY CAPACITY_ASSESSMENT VM_DEPLOYMENT_RUNBOOK".split()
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
            self.assertIn('S0-002-G', text)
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

    def test_host_verification_evidence(self):
        capacity = (ROOT / 'docs' / 'CAPACITY_ASSESSMENT.md').read_text()
        for row in ('| Cgroup filesystem | cgroup2fs |', '| cpu.max | max 100000 |',
                    '| memory.max | max |', '| memory.swap.max | max |',
                    '| memory.current (bytes) | 790786048 |', '| Root filesystem | ext4 |',
                    '| TCP 80 | apache2 listener on wildcard address |',
                    '| TCP 443 | No listener observed |', '| TCP 8080 | No listener observed |',
                    '| Virtualization | Not supplied |'):
            self.assertIn(row, capacity)
        self.assertIn(f'{790786048 / 1024**2:.2f} MiB', capacity)
        self.assertIn('ancestor limits', capacity)

    def test_deployment_preserves_existing_services(self):
        deployment = (ROOT / 'docs' / 'DEPLOYMENT.md').read_text()
        for statement in ('preserve Apache2 TCP 80', '127.0.0.1:8080',
                          'must not be published', 'outside served paths',
                          'Docker feasibility still gated'):
            self.assertIn(statement, deployment)
        issues = (ROOT / 'docs' / 'KNOWN_ISSUES.md').read_text()
        self.assertIn('| KI-014 | High | OPEN |', issues)

    def test_virtualization_and_affinity_evidence(self):
        capacity = (ROOT / 'docs' / 'CAPACITY_ASSESSMENT.md').read_text()
        for row in ('| Virtualization | lxc |', '| Cpus_allowed_list | 0-2 |',
                    '| Mems_allowed_list | 0 |', '| Apache main DocumentRoot | /var/www/html |',
                    '| Repository path | /var/www/html/nms-ftth |'):
            self.assertIn(row, capacity)
        self.assertIn('No HTTP requests made', capacity)

    def test_vm_decision_and_exposure_gate(self):
        decisions = (ROOT / 'docs' / 'DECISIONS.md').read_text()
        deployment = (ROOT / 'docs' / 'DEPLOYMENT.md').read_text()
        self.assertIn('ADR-016 ACCEPTED', decisions)
        self.assertIn('QEMU/KVM VM', decisions)
        self.assertIn('Actual HTTP exposure not tested', deployment)
        self.assertIn('No relocation command executed', deployment)
        self.assertIn('owner approval', deployment)

    def test_vm_runbook_planning_only(self):
        runbook = (ROOT / 'docs' / 'VM_DEPLOYMENT_RUNBOOK.md').read_text()
        for text in ('PLANNING ONLY', 'Ubuntu Server 24.04 LTS amd64',
                     '4 vCPU', '8192 MiB', '80 GiB', '/opt/nms-ftth',
                     'requires separate approval', 'NOT RUN', 'Unassigned'):
            self.assertIn(text, runbook)
        self.assertIn('No provisioning, installation, production or host configuration changes authorized', runbook)

    def test_vm_runbook_isolation_and_rollback(self):
        runbook = (ROOT / 'docs' / 'VM_DEPLOYMENT_RUNBOOK.md').read_text()
        for text in ('Loopback 127.0.0.1 only', 'no host port publish',
                     'Disabled until actual endpoint', 'No arbitrary diagnostic/remote targets',
                     'VM snapshots alone are not independent backups',
                     'Do not delete VM/disks or volumes automatically',
                     'No rollback currently required'):
            self.assertIn(text, runbook)
        self.assertIn('S0-002-G', (ROOT / 'docs' / 'TASKS.md').read_text())

    def test_proxmox_owner_report_and_sizing(self):
        capacity = (ROOT / 'docs' / 'CAPACITY_ASSESSMENT.md').read_text()
        for row in ('| PVE version | 9.1.1 |', '| CPU model | Unknown |',
                    '| Host logical CPUs | 8 |', '| Host CPU utilization (%) | 1 |',
                    '| Host RAM total (GiB) | 16 |', '| Host RAM used (GiB) | 4 |',
                    '| Storage backend reported | LVM |', '| Storage total reported | 1 TB |',
                    '| Storage available reported | 900 GB |',
                    '| Off-host backup reported | Proxmox Backup Server |'):
            self.assertIn(row, capacity)
        self.assertIn(f'16 - 4 - 8 = {16-4-8} GiB', capacity)
        disk = 80 * 1024**3 / 10**9
        self.assertIn(f'80 GiB = {disk:.2f} GB', capacity)
        self.assertIn(f'= {900-disk:.2f} GB', capacity)
        self.assertIn('layak bersyarat', capacity)

    def test_proxmox_preflight_and_authorization_gate(self):
        runbook = (ROOT / 'docs' / 'VM_DEPLOYMENT_RUNBOOK.md').read_text()
        for text in ('CONDITIONAL, not PASS', 'lvm versus lvmthin',
                     'representative busy-period utilization', 'PBS reachable',
                     'Actual backup and isolated restore remain NOT RUN',
                     'explicit permission for new VM provisioning', 'No LXC changes'):
            self.assertIn(text, runbook)
        self.assertIn('ADR-016 ACCEPTED', (ROOT / 'docs' / 'DECISIONS.md').read_text())
        self.assertIn('S0-002 IN_PROGRESS', (ROOT / 'docs' / 'HANDOVER.md').read_text())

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
