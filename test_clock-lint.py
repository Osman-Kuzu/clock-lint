import subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_now(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "test_a.py"
            p.write_text("import datetime\nx = datetime.now()\n", encoding="utf-8")
            r = subprocess.run([sys.executable, "clock-lint.py", str(p)], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("clock-lint: test_a.py:2 datetime.now", r.stdout)

if __name__ == "__main__":
    unittest.main()
