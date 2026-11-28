import copy
from test_engine import DATA
from engine import answer
import unittest

class Repairs(unittest.TestCase):
    def lookup(self,topic,rows=DATA):
        return answer(rows,dict(topic=topic,day='2026-06-10',known='2026-06-08'))
    def test_null_is_missing(self):
        rows=copy.deepcopy(DATA)
        rows[1]['value']=None
        self.assertEqual(self.lookup('north hall',rows)['status'],'insufficient')
    def test_typo(self): self.assertEqual(self.lookup('north hal')['answer'],'11:00')
    def test_synonym(self): self.assertEqual(self.lookup('northern hall')['answer'],'11:00')
