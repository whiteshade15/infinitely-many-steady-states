"""Second check by computer algebra (sympy). usage: python verify2.py degree2.json"""
import json, sys, sympy as sp
d = json.load(open(sys.argv[1])); n = d["species"]; X = sp.symbols(f"x1:{n+1}"); t = sp.symbols("t")
f = [0]*n
for a, b, k in d["reactions"]:
    m = sp.Rational(k)*sp.prod(x**e for x, e in zip(X, a))
    for i in range(n): f[i] += (b[i]-a[i])*m
f = [sp.expand(g) for g in f]
Q = {k: [sp.Rational(x) for x in v] for k, v in d["curve"].items()}
sub = {x: c + (u*(1-t**2) + 2*v*t)/(1+t**2) for x, c, u, v in zip(X, Q["c"], Q["u"], Q["v"])}
assert all(sp.numer(sp.together(g.subs(sub, simultaneous=True))).expand() == 0 for g in f)
print("f vanishes identically on the ellipse")
print("degrees of the components:", [sp.Poly(g, *X).total_degree() for g in f], " gcd of the components:", sp.gcd_list(f))
import networkx as nx
G = nx.DiGraph((tuple(a), tuple(b)) for a, b, _ in d["reactions"])
print("every component strongly connected:", all(G.subgraph(c).number_of_nodes() == len(nx.node_connected_component(G.to_undirected(), next(iter(c)))) for c in nx.strongly_connected_components(G)))
J = sp.Matrix(f).jacobian(X).subs({x: s.subs(t, 0) for x, s in sub.items()}); print("rank of the Jacobian at one point:", J.rank())
if len(sys.argv) > 2:
    for g in f: print(sp.factor(g))
