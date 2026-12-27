"""Existence certificate for the 21-reaction network. Python standard library only.
usage: python verify3.py degree2-21.json
On the ellipse f is a trigonometric polynomial of degree 2, so f = 0 there exactly when it vanishes at 5 points.
That gives 25 equations. 6 of the 31 numbers are fixed, the other 25 are the unknowns.
The Krawczyk test, with rational interval bounds, shows that an exact solution lies within 1e-24 of the given numbers."""
import json,sys
from fractions import Fraction as F
d=json.load(open(sys.argv[1]));ED=[(tuple(a),tuple(b)) for a,b in d['reactions']];z=[F(t) for t in d['centre']];piv=d['pivots'];rad=F(1,10**24);m=len(ED)
Q=10**45
def dn(x): return F((x*Q).__floor__(),Q)
def up(x): return -dn(-x)
class I:
    def __init__(s,a,b=None): s.a=a;s.b=a if b is None else b
    def __add__(s,o): return I(s.a+o.a,s.b+o.b)
    def __mul__(s,o): p=[s.a*o.a,s.a*o.b,s.b*o.a,s.b*o.b];return I(dn(min(p)),up(max(p)))
def ang(t): return I((1-t*t)/(1+t*t)),I(2*t/(1+t*t))
PT=[ang(F(t)) for t in ('0','1','-1','3','-3')]
def FJ(z,jac=True):
    f=[];J=[]
    for c,s in PT:
        x=[I(F(1))+z[m+2*i]*c+z[m+2*i+1]*s for i in range(5)]
        for sp in range(5):
            tot=I(F(0));row=[I(F(0)) for _ in z]
            for e,(a,b) in enumerate(ED):
                q=b[sp]-a[sp]
                if not q: continue
                L=[i for i in range(5) for _ in range(a[i])];M=I(F(1))
                for i in L: M=M*x[i]
                qq=I(F(q));tot=tot+z[e]*M*qq;row[e]=row[e]+M*qq
                for u,i in enumerate(L):
                    r=z[e]*qq
                    for v,l in enumerate(L):
                        if v!=u: r=r*x[l]
                    row[m+2*i]=row[m+2*i]+r*c;row[m+2*i+1]=row[m+2*i+1]+r*s
            f.append(tot);J.append(row)
    return f,J
f,J=FJ([I(t) for t in z]);n=25
A=[[J[i][j].a for j in piv]+[F(int(i==k)) for k in range(n)] for i in range(n)]
for c in range(n):   # approximate inverse, rounded to 1e-60
    p=max(range(c,n),key=lambda i:abs(A[i][c]));A[c],A[p]=A[p],A[c];w=1/A[c][c];A[c]=[round(t*w*10**60)*F(1,10**60) for t in A[c]]
    for i in range(n):
        if i!=c and A[i][c]: g=A[i][c];A[i]=[round((s-g*t)*10**60)*F(1,10**60) for s,t in zip(A[i],A[c])]
R=[r[n:] for r in A];box=[I(t-rad,t+rad) if j in piv else I(t) for j,t in enumerate(z)];_,JB=FJ(box);ok=True
for i in range(n):
    v=I(F(0))
    for t in range(n): v=v+I(-R[i][t])*f[t]
    for c,j in enumerate(piv):
        q=I(F(int(c==i)))
        for t in range(n): q=q+I(-R[i][t])*JB[t][j]
        v=v+q*I(-rad,rad)
    ok&=v.a>-rad and v.b<rad
pos=all(b.a>0 for b in box[:m]) and all(max(box[m+2*i].a**2,box[m+2*i].b**2)+max(box[m+2*i+1].a**2,box[m+2*i+1].b**2)<1 for i in range(5))
g=set(ED);N={x for e in ED for x in e}
for q in N:
    for a in N:
        for b in N:
            if (a,q) in g and (q,b) in g: g.add((a,b))
import itertools
def rank(M):
    M=[[F(x) for x in r] for r in M];r=0
    for c in range(5):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(r+1,len(M)): h=M[i][c]/M[r][c];M[i]=[x-h*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
wr=all((b,a) in g for a,b in ED);rk=rank([[y-x for x,y in zip(a,b)] for a,b in ED]);deg=max(sum(x) for x in N);dist=len(set(ED))==m
print(f"{m} reactions, {len(N)} complexes, degree {deg}, distinct reactions: {dist}, weakly reversible: {wr}, dim S = {rk}")
print("exact solution inside the box:",ok,"| all rate constants and coordinates positive in the box:",pos)
assert ok and pos and wr and rk==5 and deg==2 and dist
print("certified: a network with these reactions has a full ellipse of positive steady states")
