"""Exact check with the Python standard library. usage: python verify1.py degree2.json"""
import json, sys
from fractions import Fraction as F
d = json.load(open(sys.argv[1])); n = d["species"]
R = [(tuple(a), tuple(b), F(k)) for a, b, k in d["reactions"]]
assert all(k > 0 and a != b and min(a+b) >= 0 and len(a) == len(b) == n for a, b, k in R)
C = {c for a, b, _ in R for c in (a, b)}; deg = max(map(sum, C))
out = {}
for a, b, _ in R: out.setdefault(a, set()).add(b)
def reach(s):
    seen = {s}; st = [s]
    while st:
        for w in out.get(st.pop(), ()):
            if w not in seen: seen.add(w); st.append(w)
    return seen
assert all(a in reach(b) for a, b, _ in R)
classes = {frozenset(reach(c)) for c in C}
M = [[F(q-p) for p, q in zip(a, b)] for a, b, _ in R]; r = 0
for c in range(n):
    p = next((i for i in range(r, len(M)) if M[i][c]), None)
    if p is None: continue
    M[r], M[p] = M[p], M[r]
    for i in range(len(M)):
        if i != r and M[i][c]:
            q = M[i][c]/M[r][c]; M[i] = [x - q*y for x, y in zip(M[i], M[r])]
    r += 1
print(f"weakly reversible, {len(C)} complexes, {len(R)} reactions, max degree {deg}, {len(classes)} linkage class(es), dim S = {r} of {n}, deficiency {len(C)-len(classes)-r}")
assert r == n      # one compatibility class: the whole positive orthant
cu = {k: [F(x) for x in v] for k, v in d["curve"].items()}
# each coordinate stays positive: c > sqrt(u^2+v^2)
assert all(c > 0 and c*c > u*u+v*v for c, u, v in zip(cu["c"], cu["u"], cu["v"]))
# f on the curve is a trigonometric polynomial of degree <= deg: 2*deg+1 distinct angles suffice
pts = 0
for j in range(-15, 16):
    t = F(j, 6); C_, S_ = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    x = [c+u*C_+v*S_ for c, u, v in zip(cu["c"], cu["u"], cu["v"])]
    f = [F(0)]*n
    for a, b, k in R:
        m = k
        for xi, e in zip(x, a): m *= xi**e
        f = [g + m*(q-p) for g, p, q in zip(f, a, b)]
    assert not any(f); pts += 1
assert pts >= 2*deg+1
print("steady state at", pts, "points of the ellipse,", 2*deg+1, "are enough: ALL points of the ellipse are positive steady states")
