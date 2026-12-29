import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class HeaderTests(unittest.TestCase):
    def run_file(self, body, code, *flags):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "中文 example.csv"
            path.write_bytes(body)
            result = subprocess.run(
                [sys.executable, Path(__file__).with_name("headercheck.py"), path, *flags],
                capture_output=True, timeout=10)
            self.assertEqual(path.read_bytes(), body)
            self.assertEqual(result.returncode, code, result.stderr)
            if code == 2:
                self.assertIn("error", json.loads(result.stderr))
                self.assertFalse(result.stdout)
                return
            self.assertFalse(result.stderr)
            return json.loads(result.stdout)["duplicates"]

    def test_unique(self):
        self.assertEqual(self.run_file(b"a,A,a \r\n1,1,2", 0), {})

    def test_trim(self):
        self.assertEqual(self.run_file(b"a,A, a \n", 1, "--trim"), {"a": [1, 3]})

    def test_bom_and_groups(self):
        body = "列,姓名,列,列,姓名\r\n1,2,3,4,5".encode("utf-8-sig")
        self.assertEqual(self.run_file(body, 1), {"列": [1, 3, 4], "姓名": [2, 5]})

    def test_quoted(self):
        data = b'"a,b","x\ny","a,b","x\ny"\n'
        self.assertEqual(self.run_file(data, 1), {"a,b": [1, 3], "x\ny": [2, 4]})

    def test_errors(self):
        for body in [b"", b"\n", b'"missing quote', b"\xff,x"]:
            with self.subTest(body=body):
                self.run_file(body, 2)

    def test_repeated_empty(self):
        self.assertEqual(self.run_file(b",a,\n", 1), {"": [1, 3]})
