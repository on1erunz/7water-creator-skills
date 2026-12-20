import tempfile
import unittest
from pathlib import Path
from check_order import compare, load


class OrderTests(unittest.TestCase):
    def test_duplicates(self):
        result = compare(["甲", "乙", "甲"], ["甲", "甲", "乙"])
        self.assertTrue(result["ok"])
        self.assertEqual(result["original_order_in_result"], [1, 3, 2])

    def test_changes(self):
        for result in [["乙"], ["乙", "甲", "甲"], ["甲 ", "乙"], ["甲。", "乙"]]:
            self.assertFalse(compare(["甲", "乙"], result)["ok"])

    def test_inputs(self):
        with tempfile.TemporaryDirectory() as folder:
            a = Path(folder) / "a.txt"
            b = Path(folder) / "b.json"
            a.write_bytes("甲\r\n乙\r\n\r\n丙\n".encode("utf-8-sig"))
            b.write_text('["丙","甲\\n乙"]', encoding="utf-8")
            self.assertTrue(compare(load(a), load(b))["ok"])
            for invalid in ("[]", "{}", "[1]", "bad"):
                b.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load(b)


if __name__ == "__main__":
    unittest.main()
