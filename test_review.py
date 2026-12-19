import json
from pathlib import Path
import unittest

import workers
from review import check

CASES = json.loads(Path(__file__).with_name("contract.json").read_text())


class ReviewTests(unittest.TestCase):
    def test_detects_precise_failure(self):
        self.assertEqual(check(workers.first, CASES),
                         ["No final newline: expected ['01', '02'], got ['01']"])

    def test_revision_passes(self):
        self.assertEqual(check(workers.revised, CASES), [])

    def test_duplicate_ids_fail_even_if_count_matches(self):
        self.assertTrue(check(lambda text: ["01", "01"], CASES[:1]))

    def test_no_vacuous_success(self):
        with self.assertRaises(ValueError):
            check(workers.revised, [])
