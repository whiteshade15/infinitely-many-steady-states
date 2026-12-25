# Weakly reversible networks of degree 3 and 2 with infinitely many positive steady states

Cyrus White (whiteshade15). 25 December 2026. Preprint, not peer reviewed. The search, the programs and this text were produced with Claude, an AI system by Anthropic, under my direction.

## Result

Boros, Craciun and Yu [1] showed that a weakly reversible mass-action system can have a continuum of positive steady states inside one stoichiometric compatibility class. Their published two-species example has degree 4. In Section 5 of their paper they list open questions. Two of them are treated here:

1. What is the minimal degree of the polynomials on the right-hand side?
2. Can a weakly reversible mass-action system have infinitely many positive steady states without a common factor on the right-hand side? All the examples in [1] have such a factor.

The two examples below have degree 3 and 2, and neither has a common factor. If they are correct, they answer the second question with yes and lower the known degree from 4 to 2.

**Example A (degree 3).** 3 species, 10 complexes, 20 reactions, integer rate constants from 4 to 504.

**Example B (degree 2).** 5 species, 14 complexes, 25 reactions, integer rate constants up to 3,831,448,200.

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
| 00110 → 00020 : 1,285,341,120 | 00200 → 10100 : 105,000 | 00200 → 00110 : 124,434,920 |
| 00101 → 00002 : 1,542,436,000 | 00020 → 02000 : 82,798,100 | 01100 → 01000 : 215,998,800 |
| 00101 → 00100 : 1,543,276,000 | 11000 → 20000 : 1,169,779,800 | 10010 → 00000 : 1,336,995,600 |
| 00000 → 01000 : 34,523,202 | 00020 → 00000 : 753,407,900 | 10100 → 20000 : 668,497,800 |
| 00002 → 11000 : 210,000 | 00100 → 00200 : 3,831,448,200 | 20000 → 00002 : 387,450 |
| 02000 → 00020 : 688,210,075 | 00110 → 01100 : 420,000 | 11000 → 00002 : 144,900 |
| 00000 → 10010 : 53,550 | 02000 → 00101 : 144,900 | 01000 → 02000 : 2,505,235,600 |
| 01100 → 00110 : 166,016,200 | 20000 → 00000 : 247,210,875 |  |
| 20000 → 00110 : 3,167,100 | 00020 → 00200 : 678,960 |  |

Steady states, for every angle θ, with C = cos θ and S = sin θ:

- x1 = 1 − 2C/5
- x2 = 1 + 2C/5
- x3 = 1 − C/5 + 2S/5
- x4 = 1 + 2C/5 + S/5
- x5 = 1 − C/5 − S/5

All five stay positive.

## Why a finite check is enough

On the ellipse each component of the vector field is a trigonometric polynomial of degree at most d, the degree of the network. If it vanishes at 2d + 1 distinct angles it vanishes everywhere. That is 7 angles for A and 5 for B.

## Checks

- `verify1.py` (Python standard library, exact fractions) checks weak reversibility, the rank, positivity on the whole ellipse, and exact zeros at 31 rational points.
- `verify2.py` (sympy, networkx) substitutes the parametrisation symbolically, finds the zero polynomial, and finds that the components have no common factor. At one point of the ellipse the Jacobian has rank 2 for A and 4 for B, so near that point the steady states form exactly this curve.

Run them with `python verify1.py degree2.json`, and the same for the other file and program.

## How they were found

Fix an ellipse in the positive orthant. The condition that the vector field vanishes on it is linear in the rate constants of the complete graph on all complexes of degree at most d. A linear program gives the feasible reactions, and reactions between different strong components are removed until none is left. The result was then made sparse and exact.

## Limits

- No independent expert has checked this.
- I found no earlier example of degree 3 or 2, and none without a common factor. The search (25 December 2026) covered arXiv, the web, and the papers that cite [1] and [2] in OpenAlex and Semantic Scholar. Most of these were checked by title, excerpt or keyword, not read in full, so an earlier example may exist.
- The searches tried only ellipses. They found nothing of degree 3 with 2 species (5,555 ellipses), and nothing of degree 2 with 3 species (about 13,400) or 4 species (about 10,000). This does not prove impossibility.
- The networks are mathematical examples. No chemical realisation is claimed, and they are not claimed to be minimal in reactions or species.

## References

1. B. Boros, G. Craciun, P. Y. Yu. Weakly reversible mass-action systems with infinitely many positive steady states. SIAM J. Appl. Math. 80(4), 1936–1946, 2020. arXiv:1912.10302.
2. S. Kothari, A. Deshpande. Endotactic and strongly endotactic networks with infinitely many positive steady states. J. Math. Chem. 62, 1454–1478, 2024. arXiv:2303.08781.
3. E. Feliu, O. Henriksson, B. Pascual-Escudero. The generic geometry of steady state varieties. arXiv:2412.17798.
4. C. Xu. First-order endotactic reaction networks. J. Math. Biol., 2026. arXiv:2409.01598.
5. T. Plesa, R. Erban, A. Gasull, G. Craciun. From algebraic curves to chemical limit cycles. arXiv:2611.40065, 2026.
