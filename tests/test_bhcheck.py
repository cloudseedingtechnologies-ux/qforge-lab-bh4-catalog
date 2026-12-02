import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import numpy as np
from bhcheck import *
W = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'nonpaley_witnesses.json')))
class T(unittest.TestCase):
    def test_nonpaley_all_valid(self):
        for k, e in W.items(): self.assertTrue(is_butson4(*build_kss(e['m'], e['A'], e['B'], e['C'], e['D'])), k)
    def test_paley_samples_valid(self):
        for q in (5, 9, 13, 25, 101): self.assertTrue(is_butson4(*paley_bh(q)), q)
    def test_planted_entry_error_rejected(self):
        re, im = paley_bh(13); re = re.copy(); re[3, 4] += 1; self.assertFalse(is_butson4(re, im))
    def test_planted_nonunit_rejected(self):
        self.assertFalse(is_butson4([[1, 1], [1, -1]], [[0, 0], [0, 1]]))
    def test_planted_witness_flips_mostly_rejected(self):
        for k, e in W.items():
            acc = 0
            for i in range(e['m']):
                A = list(e['A']); A[i] = -A[i]; acc += is_butson4(*build_kss(e['m'], A, e['B'], e['C'], e['D']))
            self.assertLess(acc, e['m'], k)       # not every flip may pass; a few equivalent flips exist for antisymmetric A
            self.assertLessEqual(acc, 2, k)
    def test_planted_non_pm1_sequence_rejected(self):
        e = W['BH(22,4)']
        with self.assertRaises(RuntimeError): build_kss(e['m'], [0] + e['A'][1:], e['B'], e['C'], e['D'])
if __name__ == '__main__': unittest.main()
