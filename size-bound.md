# A lower bound on the number of complexes

Cyrus White (whiteshade15). 27 December 2026. Preprint, not peer reviewed. The proof, the programs and this text were produced with Claude, an AI system by Anthropic, under my direction. This text completes `note.pdf` and uses two tools of `appendix.pdf`. It replaces the version published earlier on the same day (see "Correction" at the end).

## Statement

Consider a weakly reversible mass-action network with 5 species, complexes of at most 2 molecules, and stoichiometric subspace R⁵. Suppose that its right-hand side f vanishes on an ellipse in the positive orthant. Let m be the number of complexes.

**Theorem 1.** m ≥ 9.

Theorem 2 describes the ellipse, and Theorem 3 says more about the case m = 9. To state them we add a slack species X₀ and complete every complex with copies of X₀ to exactly 2 molecules. This gives a weakly reversible network on the six species X₀, …, X₅ whose field F is homogeneous of degree 2, with F_i = f_i at x₀ = 1 for i ≥ 1. It has the same number of complexes and of reactions. Let H be the space of dimension 3 spanned by the ellipse placed in {x₀ = 1}, and Π = H ∩ {x ≥ 0}. Since x₀ + … + x₅ > 0 on Π outside 0, Π is a cone over a convex polygon. Let q be the quadratic form on H that vanishes on the ellipse, negative inside the cone over the ellipse and positive outside this cone and its opposite. Every F_i vanishes on this cone, so F = q·v on H with a constant vector v.

**Theorem 2.** The polygon has exactly five sides. Five of the six species vanish on one side each, one species per side, and have v_i > 0. The sixth species vanishes at no point of Π outside 0 and has v_i < 0.

**Exchanging species.** The six species play the same role in F. If we exchange X₀ with another species X_j and set x₀ = 1 again, we get a weakly reversible network of degree at most 2 with 5 species, the same number of complexes, and stoichiometric subspace R⁵, since in both cases the homogeneous reaction vectors span the space of sum 0. The closed cone over the ellipse lies in the open orthant of R⁶ (apart from 0), so its section by the new plane x₀ = 1 is again an ellipse of positive steady states. So we may assume that the sixth species of Theorem 2 is X₀. We call this the *normal form*:

**(N)** The plane of the ellipse cuts the orthant in a bounded pentagon whose five sides lie on x₁ = 0, …, x₅ = 0. On this plane f = q·v, where q is the equation of the ellipse, positive outside, and v₁, …, v₅ > 0.

**Theorem 3.** In the normal form (N), if m = 9, then at least one of the following holds:

- (i) two sides of the pentagon are parallel;
- (ii) on one of the six lines r = {x_i = 0}, i = 0, …, 5 (i = 0 is the line at infinity), there are two real points p, p′, conjugate with respect to q, such that the traces on r of the five other lines satisfy one of two conditions. Either p and p′ are two of the traces and two other traces are harmonic conjugates with respect to p, p′. Or one of p, p′ is a trace, and the four other traces form two pairs of harmonic conjugates with respect to p, p′.

In all other cases m ≥ 10.

Conditions (i) and (ii) are necessary for m = 9, not sufficient. We know no network with 9, 10 or 11 complexes.

## Proof of Theorem 2

**Preliminaries.** The sum of the F_i is 0, so v has sum 0. And v ≠ 0, because f is not zero on the whole plane of the ellipse (appendix, tool (d)). The closed cone over the ellipse lies, apart from 0, in the interior of Π. So q > 0 on the boundary of Π outside 0. Write F_i = x_i A_i + P_i, where P_i collects the monomials without X_i. Its coefficients are ≥ 0, because a reaction can only create X_i if its source does not contain it. Call species i *touched* if x_i vanishes at a nonzero point of Π. At this point F_i = P_i ≥ 0 and q > 0. So v_i ≥ 0 for every touched species. Some v_i is < 0, so at least one species is not touched.

**Step 1.** Suppose that some side carries only species with v_i = 0. Let I be the set of species that vanish on it. For i in I, P_i = v_i q = 0 on this side, and the species outside I are positive inside the side. So every monomial of P_i contains a species of I. Hence no reaction leads from a complex without species of I to a complex with one, and by weak reversibility none leads in the other direction.

**Step 2. This is impossible.** Let t be the sum of the x_i, i in I. The species of I vanish on the same side, so on H they are proportional: x_i = c_i t with c_i > 0. By Step 1, t changes only by reactions between a complex with one molecule of I and a complex with two. On H, a reaction of the first kind with source X_i + X_k, k not in I, has rate proportional to t x_k, and a reaction from two molecules of I to one has rate proportional to t². So on H

0 = Σ_{i∈I} F_i = t(Λ − βt), where Λ = Σ_{k∉I} λ_k x_k, λ_k ≥ 0, β ≥ 0.

So Λ = βt on H. Inside the side, t = 0 and x_k > 0 for all k not in I. So all λ_k are 0, and no reaction leads from one molecule of I to two. By weak reversibility none leads back. So every reaction keeps the number of molecules of I, and also the number of molecules outside I. If X₀ is not in I, the first number is a linear form in the true species X₁, …, X₅ that every reaction conserves. If X₀ is in I, the second one is, and it is not zero because some species is not touched. Both contradict the hypothesis that the stoichiometric subspace is R⁵.

**Step 3.** So every side carries a species with v_i > 0. By the polygon lemma (appendix, 8.2), a polygon with 3 or 4 sides has a side that carries only species with v_i = 0. The proof of this lemma uses only the facts listed above, for any number of species. So the polygon has at least 5 sides. A species vanishes on at most one side, and at least one of the six species is not touched. So there are exactly 5 sides, one touched species on each, with v_i > 0, and one species that is not touched, with v_i < 0 since the sum is 0. ∎

In the normal form (N), x₀ > 0 on Π outside 0, so the section x₀ = 1 of Π is a bounded pentagon, as stated.

From now on we assume (N). Exchanging species does not change m, so this proves Theorem 1 in general.

## Notation

On H, identified with R³, x₀, …, x₅ are six linear forms. A complex is a pair {i, j} with 0 ≤ i ≤ j ≤ 5, and its monomial is x_i x_j. There are 21 pairs. Let Q be the space of quadratic forms on R³, of dimension 6, M the set of pairs that are complexes of the network, and ⟨M⟩ the span of their monomials in Q.

Since f = q·v with v ≠ 0, q lies in ⟨M⟩. The quadratic forms that vanish on the ellipse are the multiples of q. So the monomials restricted to the ellipse span a space of dimension w = dim ⟨M⟩ − 1 ≤ 5. The general inequality of the note gives **m ≥ 5 + w**.

Linear functionals on Q are symmetric bilinear forms Λ on the space of linear forms, by Λ(xy) = Λ(x, y). The functionals that vanish on ⟨M⟩ form a space 𝓛 of dimension 5 − w. For Λ in 𝓛 we have Λ(q) = 0. Let Z(Λ) be the set of pairs {i, j} with Λ(x_i, x_j) = 0. So M ⊆ Z(Λ).

**Geometry of the pentagon.**

- The six forms are pairwise non-proportional.
- No three sides are concurrent or parallel, because at most two supporting lines of a convex polygon pass through a point outside it, only two sides meet at a vertex, and at most two are parallel to a given direction.
- So three of the six forms are linearly dependent only if they are x₀, x_a, x_b with sides a and b parallel. There are at most two such pairs {a, b}, and they are disjoint.
- Every species occurs in a complex, since v_i ≠ 0 for i = 0, …, 5 (v₀ < 0 because the sum is 0).
- q has no real zero on the line r = {x_i = 0}, i = 0, …, 5, since the ellipse is bounded and lies in the open orthant.

## Lemma

**Lemma.** Let Λ ≠ 0 vanish on q and on a set of pairs M′ that contains M. Then |M′| ≤ 8, unless Λ has rank 2 and its radical is spanned by one of the x_i. In that case |Z(Λ)| ≤ 12.

**Rank 1.** Λ(x, y) = ± x(p) y(p) for a real point p. Then q(p) = 0, so p is on the ellipse and no x_i vanishes at p. So Z(Λ) is empty, which is impossible.

**Rank 3.** Draw a graph on {0, …, 5} with an edge ij if Λ(x_i, x_j) = 0, i ≠ j, and a loop at i if Λ(x_i, x_i) = 0. Let t be the number of loops and e the number of edges, so |Z(Λ)| = t + e.

The orthogonal of x_i is a plane of linear forms. It contains at most 2 of the six forms, or 3 if they are x₀, x_a, x_b with a parallel to b. Call i *special* in the last case. Each parallel pair gives at most one special vertex, so there are at most 2.

Two vertices with loops are not adjacent, because they would span an isotropic plane, which does not exist in rank 3. So a vertex with a loop has at most 1 edge and a vertex without a loop at most 2, with one more edge if it is special. This gives 2e ≤ t + 2(6 − t) + 2 = 14 − t.

- t ≤ 2: t + e ≤ 8. For t = 3: e ≤ 5 and t + e ≤ 8.
- t = 5: every edge meets the only vertex without a loop, so e ≤ 3 and t + e ≤ 8. For t = 6: e = 0.
- t = 4: e ≤ 5. Suppose e = 5. Then there are two special vertices and every bound above is an equality. Let u, v be the two vertices without loops. Every edge meets u or v.
  - *Both special vertices have no loop.* They are u and v, and x₀ is in both orthogonals. Vertex 0 is not u or v, because it would then have a loop. So 0 has a loop, is not special, and has 2 edges. Contradiction.
  - *Vertex 0 is special.* Its orthogonal contains x₀, x_a, x_b, so 0 has a loop and {a, b} = {u, v}. The other special vertex has x₀ in its orthogonal, so it is a or b, say a, and its orthogonal contains x₀, x_c, x_d. The vertices c and d differ from u and v, so they have loops. Then x₀, x_c, x_d are three dependent, pairwise non-proportional isotropic vectors of a form of rank 3. Contradiction, since a nondegenerate conic has no three collinear points.
  - *Some special vertex a ≠ 0 has a loop, and 0 is not special.* Its orthogonal contains x₀, x_a, x_b, so {0, b} = {u, v}. Let y be the other special vertex, with x₀, x_c, x_d in its orthogonal. If y has no loop, then y = b, since 0 is not special. But a is adjacent to b, so a is one of 0, c, d. Contradiction. If y has a loop, then y = c or d, say c. Then d is adjacent to c, so d has no loop and d is 0 or b. Contradiction.

So |Z(Λ)| ≤ 8 in rank 3.

**Rank 2.** Λ(x, y) = λ(x(p) y(p′) + x(p′) y(p)) with λ ≠ 0 and p ≠ p′, both real or complex conjugate. The radical is spanned by the equation of the line r = pp′. Modulo the radical, Λ(x, y) = 0 means that the class of y is the image of the class of x under an involution of the pencil of traces on r. It has two fixed classes, the traces p and p′, if p and p′ are real, and no real fixed class otherwise. Two forms have the same class if their lines meet on r. So a class contains at most 2 of the six forms, or 3 if they are x₀, x_a, x_b.

- *The radical is not spanned by any x_i.* A fixed class of size n gives n(n + 1)/2 pairs, and two exchanged classes of sizes n, n′ give n n′ pairs. The sizes add up to at most 6, and at most one class has size 3. The total is at most 8, except for two fixed classes of sizes 3 and 2, which give 9. In this exception the sixth form is not x₀, and it belongs to no pair of Z(Λ). A species would then occur in no complex, which is impossible. So |M′| ≤ 8.
- *The radical is spanned by x_i.* Since q has no real zero on r, q(p, p̄) ≠ 0 for conjugate points, so Λ(q) = 0 forces p and p′ to be real. There are 6 pairs {i, j}, and the pairs among the five other forms. If i = 0, each class has at most 2 forms, and the total is at most 6 + 3 + 3 = 12. If i ≥ 1, each class has at most one form, or two if they are x₀ and x_b with b parallel to i. The total is at most 6 + 3 + 1 + 1 = 11. ∎

## Proof of Theorem 1

If w = 5 then m ≥ 10, and if w = 4 then m ≥ 9. We show that w ≤ 3 is impossible.

Suppose w ≤ 3. The products x_i x_j span Q. So we can add pairs to M one at a time, each raising the dimension of the span by one, until this dimension is 4. The result M′ has at least (5 + w) + (3 − w) = 8 pairs. The space 𝓛′ of functionals that vanish on M′ has dimension 2.

For each of the 21 − |M′| pairs c outside M′, some Λ ≠ 0 in 𝓛′ vanishes also on c. The lemma applies to M′ ∪ {c}, which has at least 9 pairs. So Λ has rank 2, its radical is spanned by some x_i, and it accounts for at most 12 − |M′| pairs outside M′. Call such a Λ *useful*, up to a factor.

**If there are at most 3 useful forms,** then 3(12 − |M′|) ≥ 21 − |M′|, so |M′| ≤ 7. Contradiction.

**Case 1: 𝓛′ contains a form of rank 3.** The determinant is a nonzero cubic form on 𝓛′, so at most 3 forms, up to a factor, are singular. Contradiction.

**Case 2: every form of 𝓛′ is singular.** By the lemma's rank 1 argument, all nonzero forms have rank 2.

- *All have the same radical.* It is spanned by some x_i. Let r be the line x_i = 0. The forms with this radical that vanish on q form a space of dimension 2, so this space is 𝓛′. Hence every monomial of M′, restricted to r, is a multiple of q restricted to r, which has no real zero. If j, k ≠ i, then x_j x_k restricted to r is not zero and has a real zero. So every pair of M′ contains i, and |M′| ≤ 6. Contradiction.
- *Two forms A, B have different radicals, spanned by a and b.* The coefficient of t in det(A + tB) is a nonzero multiple of B(a, a), so B(a, a) = 0. In the same way A(b, b) = 0. Take a basis a, b, c and its dual basis a\*, b\*, c\*. Then A = c\*·(β b\* + γ c\*) and B = c\*·(β′ a\* + γ′ c\*), with β, β′ ≠ 0. So c\* is a point p of the plane, and every form of 𝓛′ is a product of p and a point y, where y runs through a line that does not contain p. The radical of this form is the line py, and it determines y. A useful form has some x_i = 0 as this line. At most 3 of the six lines pass through p. So there are at most 3 useful forms. Contradiction. ∎

## Proof of Theorem 3

If m = 9 then w = 4, by the above. By the lemma, there is a form Λ of rank 2 that vanishes on M and q, with radical spanned by some x_i, and p, p′ real. At least 3 pairs of Z(Λ) do not contain i. If no two sides are parallel, every class has size 1. Let α ≤ 2 be the number of fixed classes that occur among the five other forms, and β the number of pairs of exchanged classes. Then α + 2β ≤ 5 and α + β ≥ 3, so (α, β) = (2, 1) or (1, 2). These are the two conditions of (ii), because the involution with fixed points p, p′ exchanges harmonic conjugates, and Λ(q) = 0 says that p and p′ are conjugate with respect to q. ∎

## Checks and limits

- No independent expert has checked this proof. A separate Claude agent reread, in the first version, the part from "Notation" to the proof of Theorem 1, and tested the lemma with its own exact program on 5,861 pentagons. In rank 3 it found at most 8 pairs in 31.6 million forms Λ. In rank 2 it found the maxima 9, 12 and 11 stated above. A second agent checked Theorem 3 and its proof, and built exact pentagons for both parts of (ii). Such tests do not replace the proof.
- A third agent refereed Theorem 2. It found an error in a first proof, and proposed the argument of Step 2, which was then checked again.
- Numerical searches, which prove nothing: on 936 random pentagons of types (i) and (ii), no weakly reversible network using only the pairs of Z(Λ) was found. For general pentagons, random removal of complexes stopped at 12. These search programs are not in this repository.
- To check first: Step 2 of the proof of Theorem 2, the polygon lemma and tool (d) of the appendix, and the case of rank 3 in the lemma.
- Theorem 1 covers only ellipses, and only a stoichiometric subspace of dimension 5.

## Correction

The first version of this text assumed a condition (H): it is the normal form (N), required of the original network without any exchange of species. It said that (H) was not proved for every ellipse. In fact (H) fails for some networks. For example, exchange X₀ with X₁ in Example B of the note and set x₀ = 1 again. The new network has an ellipse of positive steady states, but the species that is not touched is now X₁ instead of X₀. An exact computation confirmed this for the three networks of degree 2 with integer rate constants in this repository, with each of the five possible exchanges. Theorem 2 shows that (N) always holds, for the network itself or after one suitable exchange. So the bound m ≥ 9 is true without an extra condition.
