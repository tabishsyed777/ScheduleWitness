import unittest
from engine import answer
from pathlib import Path
import json
DATA=json.loads((Path(__file__).resolve().parents[1]/"example.json").read_text())
class ScheduleTests(unittest.TestCase):
    def query(self,known,day="2026-06-10",topic="north hall"):
        return answer(DATA,dict(topic=topic,day=day,known=known))
    def test_before_correction(self): self.assertEqual(self.query("2026-06-01")["answer"],"09:00")
    def test_after_correction(self): self.assertEqual(self.query("2026-06-08")["answer"],"11:00")
    def test_boundary(self): self.assertEqual(self.query("2026-06-15","2026-07-01")["status"],"insufficient")
    def test_unknown(self): self.assertEqual(self.query("2026-06-08",topic="south annex")["status"],"insufficient")
    def test_conflict(self): self.assertEqual(self.query("2026-06-09")["status"],"conflict")
    def test_no_future(self): self.assertEqual(self.query("2026-01-01")["evidence"],[])
    def test_bad_date(self):
        with self.assertRaises(ValueError): self.query("2026-02-30")
