"""Verify every order 2m (m odd, m<=51) is realised: 1 base + 16 Paley (q+1) + 9 recorded non-Paley witnesses. Exit 0 iff all exact."""
import json, os, sys
from bhcheck import *
here = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(os.path.join(here, 'data', 'nonpaley_witnesses.json')))
res = {}
res['BH(2,4)'] = is_butson4([[1, 1], [1, -1]], [[0, 0], [0, 0]])
for q in (5, 9, 13, 17, 25, 29, 37, 41, 49, 53, 61, 73, 81, 89, 97, 101):
    re, im = paley_bh(q); res[f'BH({q+1},4)'] = is_butson4(re, im)
for k, e in W.items():
    re, im = build_kss(e['m'], e['A'], e['B'], e['C'], e['D']); res[k] = is_butson4(re, im)
need(len(res) == 26, 'expected 26 orders'); orders = sorted(int(k[3:-3]) for k in res)
need(orders == [2 * m for m in range(1, 52, 2)], 'order set mismatch')
bad = [k for k, v in res.items() if not v]; print(json.dumps(res, indent=0)); print('FAILED:', bad)
sys.exit(1 if bad else 0)
