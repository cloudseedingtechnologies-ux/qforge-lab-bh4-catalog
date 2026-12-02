"""Independent exact checker for Butson-type complex Hadamard matrices BH(n,4) (entries in {1,i,-1,-i}, H H* = n I).
Everything is exact integer arithmetic on (re, im) parts. No bare asserts.

build_kss(m,A,B,C,D): the 2-symmetric block layout  H = [[X, Y], [-Y^H, X^H]]  with
   X[r,c] = ((C+D)/2 + i (C-D)/2)[c-r]            (circulant)
   Y[r,c] = ((a+b)/2 + i (a-b)/2),  a = A[c-r], b = B[-c-r]   (A circulant, B back-circulant)
for +-1 sequences A,B,C,D of odd length m.
paley_bh(q): conference-matrix construction, BH(q+1,4) for odd prime powers q (C+iI if q=1 mod 4, C+I if q=3 mod 4).
"""
import numpy as np
def need(c, msg):
    if not c: raise RuntimeError('BHCHECK_FAIL: ' + msg)
def is_butson4(re, im):
    re = np.asarray(re, dtype=np.int64); im = np.asarray(im, dtype=np.int64); n = re.shape[0]
    if re.shape != (n, n) or im.shape != (n, n): return False
    if not np.all(re * re + im * im == 1): return False
    gr = re @ re.T + im @ im.T; gi = im @ re.T - re @ im.T
    return bool(np.array_equal(gr, n * np.eye(n, dtype=np.int64)) and np.all(gi == 0))
def build_kss(m, A, B, C, D):
    need(all(len(s) == m for s in (A, B, C, D)) and all(x in (-1, 1) for s in (A, B, C, D) for x in s), 'sequences must be +-1 of length m')
    n = 2 * m; re = np.zeros((n, n), dtype=np.int64); im = np.zeros((n, n), dtype=np.int64)
    Xr = np.zeros((m, m), dtype=np.int64); Xi = np.zeros((m, m), dtype=np.int64); Yr = Xr.copy(); Yi = Xr.copy()
    for r in range(m):
        for c in range(m):
            cc, dd = C[(c - r) % m], D[(c - r) % m]; Xr[r, c] = (cc + dd) // 2; Xi[r, c] = (cc - dd) // 2
            a, b = A[(c - r) % m], B[(-c - r) % m]; Yr[r, c] = (a + b) // 2; Yi[r, c] = (a - b) // 2
    re[:m, :m] = Xr; im[:m, :m] = Xi; re[:m, m:] = Yr; im[:m, m:] = Yi
    re[m:, :m] = -Yr.T; im[m:, :m] = Yi.T          # -(Y^H) = -(Yr^T - i Yi^T)
    re[m:, m:] = Xr.T; im[m:, m:] = -Xi.T          # X^H
    return re, im
def _gf(q):
    """GF(q), q = p^e, via a primitive polynomial found by search. Returns (elements as coordinate tuples, sub, chi)
    where chi is the quadratic character (+1 on even powers of the primitive element, -1 on odd, 0 at 0)."""
    p = next(d for d in range(2, q + 1) if q % d == 0); e = 0; t = q
    while t % p == 0: t //= p; e += 1
    need(t == 1, 'q must be a prime power')
    import itertools
    def mulx(v, f):   # v * x mod f (monic, coefficients low..high excl. leading)
        top = v[-1]; w = [0] + list(v[:-1])
        return tuple((w[i] - top * f[i]) % p for i in range(e))
    for f in itertools.product(range(p), repeat=e):
        if e == 1:
            gen = (next(g for g in range(1, p) if len({pow(g, k, p) for k in range(p - 1)}) == p - 1 or p == 2),)
            pw = [(pow(gen[0], k, p),) for k in range(q - 1)]; break
        v = tuple([1] + [0] * (e - 1)); pw = [v]
        for k in range(1, q - 1):
            v = mulx(v, f); pw.append(v)
            if v == pw[0]: break
        else:
            if mulx(pw[-1], f) == pw[0] and len(set(pw)) == q - 1: break
    else: raise RuntimeError('BHCHECK_FAIL: no primitive polynomial')
    zero = tuple([0] * e); els = [zero] + pw
    chi = {zero: 0}
    for k, v in enumerate(pw): chi[v] = 1 if k % 2 == 0 else -1
    sub = lambda a, b: tuple((x - y) % p for x, y in zip(a, b))
    return els, sub, chi
def paley_bh(q):
    els, sub, chi = _gf(q); n = q + 1; C = np.zeros((n, n), dtype=np.int64)
    for i, a in enumerate(els):
        for j, b in enumerate(els): C[i + 1, j + 1] = chi[sub(a, b)]
    C[0, 1:] = 1; C[1:, 0] = 1 if q % 4 == 1 else -1
    I = np.eye(n, dtype=np.int64)
    return (C, I) if q % 4 == 1 else (C + I, np.zeros((n, n), dtype=np.int64))
