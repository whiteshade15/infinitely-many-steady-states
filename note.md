# Weakly reversible networks of degree 3 and 2 with infinitely many positive steady states

Cyrus White (whiteshade15). 25 December 2026, revised 27 December 2026. Preprint, not peer reviewed. The search, the programs and this text were produced with Claude, an AI system by Anthropic, under my direction.

## Result

Boros, Craciun and Yu [1] showed that a weakly reversible mass-action system can have a continuum of positive steady states inside one stoichiometric compatibility class. Their published two-species example has degree 4. In Section 5 of their paper they list open questions. Two of them are treated here:

1. What is the minimal degree of the polynomials on the right-hand side?
2. Can a weakly reversible mass-action system have infinitely many positive steady states without a common factor on the right-hand side? All the examples in [1] have such a factor.

The two examples below have degree 3 and 2, and neither has a common factor. If they are correct, they answer the second question with yes and lower the known degree from 4 to 2.

**Example A (degree 3).** 3 species, 10 complexes, 20 reactions, integer rate constants from 4 to 504.

**Example B (degree 2).** 5 species, 15 complexes, 24 reactions, integer rate constants from 80 to 124,741. It replaces the example of the first version, which had 25 reactions and rate constants up to 3,831,448,200. Two variants with 23 and 21 reactions, and one with 12 complexes, are given after it.

In both cases the network is weakly reversible with a single linkage class, and the stoichiometric subspace is the whole space. So the positive orthant is one compatibility class. It contains a full ellipse of positive steady states. The components of the vector field have no common polynomial factor, so the steady states do not come from the construction used in [1].

**Degree 2 is the smallest possible.** Here the degree of a network is the largest total number of molecules in a complex.

*Step 1: the right-hand side has the same degree as the network.* Let the network be weakly reversible of degree D ≥ 1. Among the complexes of degree D, choose an extreme point y of their convex hull. Then y is also an extreme point of the convex hull of all complexes. By weak reversibility, y is the source of at least one reaction y → y′. The coefficient of the monomial x^y on the right-hand side is the sum of k(y → y′)(y′ − y) over these reactions. If it were zero, y would be a weighted average of other complexes with positive weights, which is impossible for an extreme point. Distinct complexes give distinct monomials, so this term of degree D remains. Terms of the highest degree therefore cannot all cancel.

*Step 2: degree 1 is excluded.* By step 1, a right-hand side of degree at most 1 forces a network of degree at most 1. Every complex is then 0 or a single species. These complexes are affinely independent, so the deficiency is zero, and by the deficiency zero theorem there is exactly one positive steady state in each class. Xu [4] proves the same uniqueness for all first-order endotactic networks.

So the minimum is 2 for the network and also for the polynomials on the right-hand side, which is the form of the first question in [1].

## Related work

- Kothari and Deshpande [2] build endotactic and strongly endotactic networks that are not weakly reversible and have infinitely many positive steady states. They also use a common factor, and they do not treat the minimal degree.
- Feliu, Henriksson and Pascual-Escudero [3] answer another question of [1]: a network cannot have infinitely many positive steady states in a class for every choice of rate constants in an open set. This agrees with the examples here, whose rate constants are tuned exactly.
- Plesa, Erban, Gasull and Craciun [5] give reversible planar systems of degree 3 with an ellipse as an algebraic limit cycle. That ellipse is a periodic orbit, not a set of steady states.

## Example A

Species X, Y, Z. The word 012 stands for the complex Y + 2Z. Reactions and rate constants:

| | | |
|---|---|---|
| 012 → 102 : 96 | 011 → 012 : 144 | 200 → 300 : 504 |
| 012 → 021 : 12 | 030 → 200 : 9 | 021 → 300 : 6 |
| 300 → 011 : 24 | 030 → 000 : 8 | 110 → 300 : 36 |
| 101 → 000 : 170 | 011 → 000 : 300 | 021 → 030 : 24 |
| 110 → 011 : 9 | 000 → 012 : 128 | 200 → 101 : 366 |
| 110 → 030 : 252 | 021 → 110 : 6 | 102 → 300 : 21 |
| 101 → 300 : 4 | 000 → 021 : 32 |  |

Steady states: x = z + y/2 − 1 and (y − 2)² + (z − 2)² = 1. On this ellipse y and z lie in [1, 3] and x > 0.

## Example B

Species X1 to X5. The word 00110 stands for X3 + X4. Reactions and rate constants:

| | | |
|---|---|---|
| 00000 → 00010 : 252 | 00001 → 00002 : 13,264 | 00002 → 00001 : 4,658 |
| 00002 → 01010 : 84 | 00010 → 01010 : 1,260 | 00020 → 00101 : 1,890 |
| 00100 → 00200 : 124,741 | 00101 → 00000 : 2,728 | 00101 → 00001 : 42,976 |
| 00200 → 00020 : 728 | 00200 → 10000 : 10,411 | 00200 → 10001 : 80 |
| 00200 → 10100 : 99 | 01000 → 02000 : 46,788 | 01010 → 00010 : 110,376 |
| 01010 → 01000 : 5,712 | 02000 → 00001 : 360 | 02000 → 20000 : 31,770 |
| 10000 → 00000 : 27,912 | 10001 → 20000 : 2,448 | 10100 → 00020 : 224 |
| 10100 → 20000 : 22,628 | 20000 → 00100 : 105 | 20000 → 02000 : 4,578 |

Steady states, for every angle θ, with C = cos θ and S = sin θ:

- x1 = 1 − 3C/4 − S/4
- x2 = 1/2 − C/4 − S/4
- x3 = 1/2 − C/4 + S/4
- x4 = 1/3 + S/6
- x5 = 2 + C/2

All five stay positive.

## Variants with fewer reactions

**23 reactions, integer rate constants.** 5 species, 17 complexes, rate constants up to 1,103,549,236. The network is in `degree2-23.json` and passes the same exact checks as Example B. Its steady states are x1 = 5 − 3C − S, x2 = 1/2 − 3C/10 + S/10, x3 = 2 − 2C/5 − 4S/5, x4 = 1 + 2S/5, x5 = 1/2 + C/10 + S/10.

**21 reactions, real rate constants.** 5 species, 19 complexes. *This is the most fragile result of the note.* The rate constants and the ellipse are not known in closed form. The file `degree2-21.json` gives them to within 10⁻²⁴, and only the existence of an exact solution near these numbers is proved, by computer, as follows.

There are 21 rate constants and 10 coefficients of the ellipse x_i = 1 + a_i C + b_i S. The condition f = 0 on the ellipse is a system of 25 polynomial equations g = 0. Fix 6 of the 31 numbers. Let z be the given value of the 25 others, B the box of radius 10⁻²⁴ around z, and R an approximate inverse of the Jacobian of g at z. Interval arithmetic with exact rational bounds shows that z − R g(z) + (I − R·J)(B − z) lies in the interior of B, where J contains the Jacobian of g at every point of B. This is the test of Krawczyk [6]. By the mean value theorem, the map w ↦ w − R g(w) then sends B into itself, so by Brouwer's theorem it has a fixed point w in B, with R g(w) = 0. The strict inclusion also makes R invertible, so g(w) = 0. All rate constants and all coordinates are positive in the whole box.

This proof depends on the correctness of the interval program `verify3.py`. A second program, written separately with another library, gave the same answer, but both were written with the same AI system. We do not know whether these 21 reactions admit integer rate constants.

The 21-reaction network has no common factor either, if the appendix is correct. The five components are linearly independent and have degree at most 2, so a common factor would have degree 1, say f_i = g l_i with independent affine functions l_i. If the hyperplane g = 0 meets the positive orthant, the steady states are not compact, against step (c) of the appendix. If not, the steady states in the orthant are common zeros of the l_i, so there is at most one, against the ellipse.

## A variant with 12 complexes

**12 complexes, 26 reactions, integer rate constants.** 5 species, one linkage class, deficiency 6. Example B has 15 complexes, and the example of the first version had 14. The rate constants go up to 108,549,452,508,008. The network is in `degree2-12c.json` and passes the same exact checks as Example B:

| | | |
|---|---|---|
| 00002 → 01000 : 280,398,923,239 | 00002 → 01010 : 60,588,058,704 | 00010 → 00020 : 1,155,848,180,184 |
| 00010 → 00101 : 34,969,094,160 | 00020 → 00101 : 95,370,256,800 | 00020 → 00200 : 434,775,256,860 |
| 00101 → 00002 : 650,264,951,688 | 00101 → 00010 : 106,029,102,732 | 00200 → 00020 : 155,256,900,429 |
| 00200 → 20000 : 99,132,337,866 | 01000 → 02000 : 108,549,452,508,008 | 01001 → 00002 : 1,470,255,487,832 |
| 01001 → 10001 : 50,620,768,272 | 01010 → 00020 : 67,538,118,730,920 | 01010 → 00200 : 91,798,856,520 |
| 01010 → 01000 : 67,991,612,402,736 | 02000 → 01000 : 39,341,928,869,492 | 02000 → 01001 : 21,723,225,160 |
| 02000 → 10000 : 3,543,453,779,040 | 10000 → 20000 : 10,689,418,900,104 | 10001 → 00002 : 8,276,247,893,028 |
| 10001 → 00101 : 14,428,749,960 | 10001 → 01000 : 87,060,506,028 | 10001 → 10000 : 9,689,794,837,512 |
| 20000 → 00200 : 21,183,005,280 | 20000 → 02000 : 3,134,178,217,008 |   |

Steady states: x1 = 1 − C/2 − S/3, x2 = 1 − C/3 − S/2, x3 = 1 + S/3, x4 = 1 + C/6 + S/3, x5 = 1 + C/3.

## How many complexes are needed?

Boros, Craciun and Yu [1] also ask for the smallest number of vertices (complexes) and of reactions. Here is a partial answer for ellipses at degree 2 with 5 species.

**A general inequality.** Let a weakly reversible network have m complexes and a stoichiometric subspace of dimension s. Let E be any set of positive steady states, and w the dimension of the space spanned by the vectors Ψ(x), x in E, where Ψ(x) lists the monomials of the m complexes. Then m ≥ s + w.

*Proof.* Write the right-hand side as Y A Ψ(x), where A is the m × m matrix of the rate constants and Y the matrix of the complexes. For a weakly reversible network with ℓ linkage classes, A has rank m − ℓ. Its image lies in the span of the differences e(y′) − e(y) over the reactions, which also has dimension m − ℓ, so the two are equal. The image of YA is therefore the whole stoichiometric subspace, and its kernel has dimension m − s. This kernel contains every Ψ(x) with x in E. ∎

**A conditional lower bound.** Take a weakly reversible network with 5 species, degree 2, s = 5, and an ellipse of positive steady states. Suppose in addition:

(H) the plane of the ellipse cuts the positive orthant in a bounded pentagon whose five sides lie on x1 = 0, …, x5 = 0, and on this plane the right-hand side is q·v, where q is the equation of the ellipse, positive outside, and the five numbers v_i are positive.

*Then the network has at least 9 complexes, hence at least 9 reactions. It has at least 10 complexes, except perhaps for some special pentagons.* The proof is in `size-bound.pdf`, together with the exact description of the special pentagons.

**Condition (H) is an assumption.** It holds for Example B, for the 23-reaction variant and for the 12-complex variant. We have not proved that it holds for every ellipse with 5 species. Without it, only the general inequality is proved.

So for such networks, under (H), the minimal number of complexes is between 9 and 12. Random searches found no network with 11 complexes. This proves nothing about 9, 10 or 11.

## Why a finite check is enough

On the ellipse each component of the vector field is a trigonometric polynomial of degree at most d, the degree of the network. If it vanishes at 2d + 1 distinct angles it vanishes everywhere. That is 7 angles for A and 5 for B.

## Checks

- `verify1.py` (Python standard library, exact fractions) checks weak reversibility, the rank, positivity on the whole ellipse, and exact zeros at 31 rational points.
- `verify2.py` (sympy, networkx) substitutes the parametrisation symbolically, finds the zero polynomial, and finds that the components have no common factor. At one point of the ellipse the Jacobian has rank 2 for A, and rank 4 for B, for the 23-reaction variant and for the 12-complex variant, so near that point the steady states form exactly this curve.
- `verify3.py` (Python standard library, exact fractions) runs the existence test for the 21-reaction variant.

Run them with `python verify1.py degree2.json`, and the same for `degree3.json`, `degree2-23.json`, `degree2-12c.json` and `verify2.py`. Run `python verify3.py degree2-21.json` for the last variant.

## How they were found

Fix an ellipse in the positive orthant. The condition that the vector field vanishes on it is linear in the rate constants of the complete graph on all complexes of degree at most d. A linear program gives the feasible reactions, and reactions between different strong components are removed until none is left. The result was then made sparse and exact. For Example B and the 23-reaction variant, an integer program on small groups of reactions reduced their number. For the 21-reaction variant, the ellipse was deformed together with the rate constants, so as to bring rate constants to zero one at a time. For the 12-complex variant, complexes were removed one at a time in random order, for many ellipses.

## Limits

- No independent expert has checked this.
- I found no earlier example of degree 3 or 2, and none without a common factor. The search (25 December 2026) covered arXiv, the web, and the papers that cite [1] and [2] in OpenAlex and Semantic Scholar. Most of these were checked by title, excerpt or keyword, not read in full, so an earlier example may exist.
- The searches tried only ellipses. They found nothing of degree 3 with 2 species (5,555 ellipses), and nothing of degree 2 with 3 species (about 13,400) or 4 species (about 10,000). The searches alone do not prove impossibility. The appendix treats these cases, and leaves open 4 species without a conservation law.
- The lower bound of 9 complexes depends on condition (H), which is not proved. A short web search (27 December 2026) found no earlier bound of this kind, but one may exist. The general inequality has a short proof and may already be known.
- The networks are mathematical examples. No chemical realisation is claimed, and they are not claimed to be minimal in reactions, complexes, species or size of the rate constants. No integer example with fewer than 23 reactions was found.

## References

1. B. Boros, G. Craciun, P. Y. Yu. Weakly reversible mass-action systems with infinitely many positive steady states. SIAM J. Appl. Math. 80(4), 1936–1946, 2020. arXiv:1912.10302.
2. S. Kothari, A. Deshpande. Endotactic and strongly endotactic networks with infinitely many positive steady states. J. Math. Chem. 62, 1454–1478, 2024. arXiv:2303.08781.
3. E. Feliu, O. Henriksson, B. Pascual-Escudero. The generic geometry of steady state varieties. arXiv:2412.17798.
4. C. Xu. First-order endotactic reaction networks. J. Math. Biol., 2026. arXiv:2409.01598.
5. T. Plesa, R. Erban, A. Gasull, G. Craciun. From algebraic curves to chemical limit cycles. arXiv:2611.40065, 2026.
6. R. Krawczyk. Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken. Computing 4, 187–201, 1969.
