import contextlib
import io
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "MD5 Compare.py"
DIGEST = "e2fc714c4727ee9395f324cd2e7f331f"


class FileComparisonTest(unittest.TestCase):
    def compare(self, second):
        with TemporaryDirectory() as tmp:
            left = Path(tmp) / "left.bin"
            right = Path(tmp) / "right.bin"
            left.write_bytes(b"abcd")
            right.write_bytes(second)
            output = io.StringIO()
            with patch("builtins.input", side_effect=[str(left), str(right)]):
                with contextlib.redirect_stdout(output):
                    runpy.run_path(str(SCRIPT), run_name="__main__")
            return output.getvalue().splitlines()[-4:]

    def test_equal_files_keep_legacy_checksum_output(self):
        self.assertEqual(self.compare(b"abcd"), ["Yes", "True", DIGEST, DIGEST])

    def test_duplicate_display_checksum_does_not_decide_equality(self):
        with patch("hashlib.md5") as checksum:
            checksum.return_value.hexdigest.return_value = DIGEST
            self.assertEqual(self.compare(b"abce"), ["No", "False", DIGEST, DIGEST])
