import unittest
from sysdiag.cli import collect_diagnostics

class TestDiagnosticsCLI(unittest.TestCase):
    def test_report_structure(self):
        report = collect_diagnostics(min_disk_gb=0.0)
        self.assertEqual(report["status"], "OK")
        self.assertIn("python_version", report)
        self.assertIn("disk_space", report)
        self.assertIn("developer_tools", report)
        self.assertIn("environment_variables", report)

if __name__ == "__main__":
    unittest.main()
  
