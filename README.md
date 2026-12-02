# qforge-lab-bh4-catalog

Exact, dependency-light verification of **complex Hadamard matrices with entries in {1, i, -1, -i}** (Butson type BH(n,4)),
for every order n = 2m with m odd and m <= 51 (26 orders: 2, 6, 10, ..., 102).

* 1 base case (n = 2)
* 16 Paley-type matrices, BH(q+1,4) for odd prime powers q = 5, 9, ..., 101, **rebuilt here from scratch** (conference matrix over GF(q); `C + iI` for q = 1 mod 4)
* 9 non-Paley witnesses (orders 22, 34, 46, 58, 66, 70, 78, 86, 94) given as four +-1 sequences (A,B,C,D), expanded with a 2-symmetric Kharaghani-Seberry style block layout

Every matrix is checked with **exact integer arithmetic** (all entries unit, `H H* = n I` computed on the real/imaginary integer parts). No floating point, no bare `assert`.

```
pip install numpy
python3 verify_catalog.py        # exit 0 iff all 26 orders verify
python3 -m unittest discover -s tests
```

`tests/` includes planted-error checks (an entry corrupted, a non-unit entry, single sign flips in a witness sequence, a non-+-1 sequence): the checker rejects them.
(For orders 70 and 78 one single flip of A is an equivalent matrix and is accepted -- the test allows at most 2 accepted flips; this is not a checker hole.)

## Status and credit -- please read

* **This is a verification/reproduction repo, not a new-record claim.**
* A complex Hadamard matrix of order 94 was first published by F. Szollosi, *A complex Hadamard matrix of order 94*, arXiv:2603.09572 (March 2026). The BH(94,4) witness here uses *different* sequences than the paper's Example 1 (we compared up to shift / reversal / negation; decimation equivalence not checked), so it looks like an independent rediscovery of the same result -- but it is **not** a first.
* Order 70 goes back to Dokovic (good matrices for p = 35, 1993). The KSS 2-symmetric layout is due to Kharaghani-Seberry, modified by Szollosi.
* The next order not covered by the known constructions in this family is 118 (p = 59); it is **not** covered here.
* The witnesses were found by an automated research lane (Williamson / KSS meet-in-the-middle search) and independently re-verified by the checker in this repo.
* No quantum, cryptographic or Clay-problem claim of any kind.

## Files
* `bhcheck.py` -- exact checker, KSS block builder, Paley (GF(p^e)) builder
* `verify_catalog.py` -- verifies all 26 orders
* `data/nonpaley_witnesses.json` -- the 9 non-Paley witnesses
* `tests/test_bhcheck.py`

MIT licensed.
