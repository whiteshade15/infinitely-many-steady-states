# Appendix. How few species allow infinitely many positive steady states?

Cyrus White (whiteshade15). 25 December 2026. Preprint, not peer reviewed. The proofs, the programs and this text were produced with Claude, an AI system by Anthropic, under my direction. **No independent expert has checked these proofs.**

This appendix goes with the note "Weakly reversible networks of degree 3 and 2 with infinitely many positive steady states" (`note.md`). Example A of that note has degree 3 and 3 species. Example B has degree 2 and 5 species. Here we ask whether fewer species are enough.

## 1. Results

A network is weakly reversible, with mass-action kinetics:

f(x) = Σ_y x^y w_y, with w_y = Σ k(y → y′)(y′ − y).

Its degree is the largest number of molecules in a complex. S is the span of the reaction vectors, P = (x₀ + S) ∩ {x > 0} is a positive compatibility class, and E is the set of steady states in P. There is a conservation law when dim S is smaller than the number of species.

**Theorem 1.** With at most 2 species and degree at most 3, E is finite.

**Theorem 2.** With at most 3 species and degree at most 2, E is finite.

**Theorem 3.** With 4 species, degree at most 2 and a conservation law, E is finite.

**Theorem 4 (partial result).** Take 4 species, degree at most 2 and no conservation law. If E is infinite, then:

1. E consists of finitely many points and of components contained in non-planar curves of four types: a quartic that spans a hyperplane, a rational normal quartic, an elliptic quintic, or a sextic of arithmetic genus at most 2;
2. each species is produced by some reaction whose source does not contain it, and some reaction starts from a complex with 2 molecules and lowers the number of molecules.

**The case of 4 species, degree 2 and no conservation law remains open.** Theorem 4 does not say whether such a network exists.

| Degree | Species | Can E be infinite? |
|---|---|---|
| 3 | 1 or 2 | No (Theorem 1) |
| 3 | 3 | Yes (Example A) |
| 2 | 1, 2 or 3 | No (Theorem 2) |
| 2 | 4, with a conservation law | No (Theorem 3) |
| 2 | 4, without a conservation law | **Open** (partial result: Theorem 4) |
| 2 | 5 | Yes (Example B) |

If the proofs are correct, 3 species is the minimum at degree 3, the minimum at degree 2 is 4 or 5, and the minimal degree for 2 species is 4, which is the degree of the example of Boros, Craciun and Yu [1].

## 2. Relation to earlier work

- **Boros, Craciun and Yu [1]** showed that E can be infinite, with a 2-species example of degree 4. They suggest low degree as a possible extra assumption that would make E finite. The theorems above confirm this in some cases.
- **Deng, Feinberg, Jones and Nachman [2]** announced that E is finite for every weakly reversible network. If that were true it would contain all the theorems above. It is false in general, by [1].
- **The case dim S = 2 at degree 2 is a consequence of known arguments.** It includes 3 species with a conservation law. The function 1/(x₁⋯x_n) is a Dulac function for these networks: Boros and Hofbauer [3] use it to exclude periodic orbits, and Correia [4] states that the divergence is strictly negative under weak reversibility. We only add the remark that this also excludes a closed curve of steady states (Section 4). We have not seen this consequence written down, but we do not present it as a new method.
- **Compactness** of the steady states in a class is in Peng, Deng, Zou and Li [5], who do not claim it as new.

We found no earlier statement of Theorems 1 to 4. The search (25 December 2026) covered arXiv, the web, Zenodo, and the papers citing [1] and [2]. It proves nothing about what was missed. What was read:

- *In full:* [1] and [5].
- *In part (statements and relevant passages):* [2], [4], and Banaji and Feliu, arXiv:2409.06877.
- *By keywords only:* [3], and about fifteen other papers on related questions.
- *Title or abstract only:* the other papers citing [1] and [2].

Books, including Feinberg's 2019 monograph, were not consulted.

## 3. Tools

These hold for every degree and every number of species, unless stated otherwise.

**(a) Rank.** *The vectors w_y span S.* For a weakly reversible network, the image of the Kirchhoff matrix is the set of all combinations of complexes with sum zero on each linkage class. Its image in species space is S.

**(b) Signs near infinity and the boundary.** Let x⁽ʲ⁾ be positive points with L_j = max_i |log x_i⁽ʲ⁾| → ∞ and −log x⁽ʲ⁾/L_j → u. For each linkage class K with field f_K, either u·f_K is identically zero, or u·f_K(x⁽ʲ⁾) > 0 for large j.

*Proof.* If u·y is constant on K, then u·f_K = 0. Otherwise let h be the minimum of u·y on K. By strong connectivity some reaction leaves level h upwards. Every reaction of K that goes down starts at a level > h, so its monomial is negligible compared with the monomial of the first reaction. ∎

**(c) Compactness.** *E is a compact subset of P.* Otherwise a sequence in E satisfies the assumptions of (b), after passing to a subsequence. Since Σ_K u·f_K = 0, every u·f_K is identically zero, so u is constant on each linkage class and u ∈ S^⊥. Hence u·(x⁽ʲ⁾ − x₀) = 0. But x_i⁽ʲ⁾ → 0 if u_i > 0, x_i⁽ʲ⁾ → ∞ if u_i < 0, and u ≠ 0, so u·(x⁽ʲ⁾ − x₀) < 0 for large j. Contradiction. ∎ (Tools (b) and (c) follow Proposition 3.1 of [5].)

**(d) Consequence.** Let Z ⊂ x₀ + S be a real algebraic curve on which f vanishes. Then Z ∩ {x > 0} is compact by (c), and open in Z. So it is a union of compact connected components of Z. Therefore:

- a line that meets P is excluded;
- an irreducible conic with infinitely many points in P is an ellipse contained in P, because a parabola and each branch of a hyperbola are connected and unbounded;
- f does not vanish identically on an affine subspace of positive dimension that meets P, nor on P itself.

**(e) Independence.** *No nonzero u ∈ S satisfies u·f = 0 on all of P. So the components of f restricted to P span a space of functions of dimension exactly dim S. Moreover every class P contains a steady state.*

*Proof.* Choose rate constants k* for which the system is complex balanced at some point of P: fix positive balanced fluxes on the graph and divide them by the monomials at this point. Join k to k* by a segment of positive rate constants.

1. The steady states in P stay in one compact subset of P along the segment. The proof of (c) applies to a sequence of steady states with varying rate constants, because these stay between two positive bounds. So the steady states stay inside a bounded open set Ω of x₀ + S whose closure is in P.
2. The topological degree of f : Ω → S at 0 is therefore the same for k and k*.
3. For k* there is exactly one steady state in P (Horn and Jackson). It is nondegenerate. Let h ∈ S be nonzero and g_i = h_i/x_i, and let J(y → y′) be the fluxes. With a = y·g and a′ = y′·g we get (f′(x)h)·g = Σ J a(a′ − a) = −½ Σ J (a′ − a)², since a(a′ − a) = ½(a′² − a²) − ½(a′ − a)² and Σ J (a′² − a²) = 0 for balanced fluxes. If this were 0, then g ∈ S^⊥, but h·g = Σ h_i²/x_i > 0. So the degree is ±1.
4. A nonzero degree implies that f(P) contains a neighbourhood of 0 in S. This gives a steady state in P, and it is impossible if f(P) lies in a hyperplane of S. ∎

A related index formula is stated in [2]. The proof above does not depend on it.

**(f) Signs and separation.** Write f_i = x_i A_i + P_i, where P_i collects the monomials without x_i. The coefficients of P_i are ≥ 0, because a reaction cannot consume a species that is absent from its source. If P_i = 0, no reaction produces X_i from a complex without X_i. By weak reversibility, complexes with X_i and complexes without X_i are then not connected.

**(g) Slack species.** Let D be the degree. Add a species X₀ and complete every complex with copies of X₀ so that it has exactly D molecules. The network stays weakly reversible. Its field F is homogeneous of degree D, the sum of its components is 0, and F_i = f_i at x₀ = 1 for i ≥ 1. Tool (f) applies to all species, X₀ included.

## 4. Degree 2 with dim S ≤ 2, any number of species

**Proposition 1.** *If the degree is at most 2 and dim S ≤ 2, then E is finite.*

*Proof.* If dim S = 0 there is nothing to prove. If dim S = 1 and E is infinite, f vanishes on the whole line, which (d) excludes.

Let dim S = 2 and E infinite. By (d), f is not zero on P, so E lies in a plane curve of degree at most 2 on which some component of f vanishes. By (d), E contains an ellipse C, and the inside of C lies in P because P is convex.

Let w = 1/(x₁⋯x_n). A reaction y → y′ with rate constant k contributes to div(wf)

k w x^y Σ_i (y_i − 1)(y′_i − y_i)/x_i.

If y_i = 0, the term is −y′_i/x_i ≤ 0. If y_i = 1, it is 0. If y_i = 2, it is (y′_i − 2)/x_i ≤ 0. So div(wf) ≤ 0. Suppose all these terms vanish. Then no reaction produces a species absent from its source. So the two complexes of a reaction y → y′ satisfy supp(y′) ⊂ supp(y), and by weak reversibility the supports are equal along each linkage class. A complex X_i + X_j is then alone in its class, and only X_i ⇌ 2X_i could remain. But 2X_i → X_i has y_i = 2 and y′_i = 1, a nonzero term, and by weak reversibility X_i → 2X_i cannot occur without it. So there is no reaction at all. Hence div(wf) < 0 everywhere in P. (This is Theorem 2.1 of [4], and the function w is used in [3].)

The field wf is tangent to the plane of P, so its divergence inside this plane is the same. By the divergence theorem, the integral of div(wf) over the inside of C is the flux of wf through C. This flux is 0, since f = 0 on C, and the integral is < 0. Contradiction. ∎

The same computation excludes an ellipsoid of steady states when dim S = 3 and the degree is at most 2.

## 5. Degree 2 with dim S = 3, any number of species

**Proposition 2.** *If the degree is at most 2, dim S = 3 and E is infinite, then E consists of exactly one ellipse, contained in P, and finitely many points.*

*Proof.* We work in the affine space x₀ + S of dimension 3, in which P is a convex open set. By (e), the components of f span a space V of polynomials of degree at most 2, of dimension 3. Let f₁, f₂, f₃ be a basis.

**No surface.** Suppose the f_i have a common irreducible factor g. If g has degree 2, the f_i are proportional, which is excluded. If g has degree 1 and its plane meets P, then f vanishes on this plane, against (d). If g has degree 1 and its plane does not meet P, then f_i = g l_i with l₁, l₂, l₃ affine and linearly independent. In P we have g ≠ 0, so E is contained in the common zeros of the l_i, which form at most one point. Then E is finite. So there is no common factor, and E lies in a finite union of irreducible curves and points. Let Z be one of these curves, containing infinitely many points of E.

**Z planar.** By (d), f is not zero on the plane of Z. So Z has degree at most 2, and by (d) it is an ellipse contained in P.

**Z non-planar: impossible.** No nonzero element of V is reducible or of degree ≤ 1, since Z would then lie in a plane. Pass to projective space, and let F_i be the homogenisation of f_i. F₁ and F₂ are two distinct irreducible quadrics. Their intersection has degree 4 and contains Z. An irreducible non-planar curve has degree at least 3.

- *Degree 4.* The intersection is Z, with multiplicity 1. The ideal (F₁, F₂) is a complete intersection, so it has no embedded component, and it is generically reduced. So it is the ideal of Z. It contains F₃, which has degree 2, so F₃ is a combination of F₁ and F₂. Contradiction.
- *Degree 3.* Z is a twisted cubic, defined over the reals because it has infinitely many real points. Its real projective points form a topological circle. The plane at infinity meets it in 3 points with multiplicity, so in at least one real point. Every component of the real affine part of Z is then unbounded, against (d).

**Only one ellipse.** Suppose E contains two distinct ellipses C and C′.

- *Same plane.* The f_i would vanish on this plane, against (d).
- *Different planes {ℓ = 0} and {ℓ′ = 0}.* On the plane ℓ = 0, a quadric containing C is a multiple of the equation of C. If this multiple is 0, the quadric is ℓm, and m vanishes on C′, so m is a multiple of ℓ′. So the quadrics containing C and C′ form a space of dimension at most 2. Contradiction. ∎

## 6. Proof of Theorem 2 (3 species, degree 2)

With fewer than 3 species, add species Z with Z ⇌ 0. An infinite E stays infinite (take z = 1). So let there be 3 species. If dim S ≤ 2, Proposition 1 applies: this is the case with a conservation law, and it follows from known arguments. Let dim S = 3, so that P is the open octant, and suppose that E is infinite. By Proposition 2, f vanishes on an ellipse contained in P. We derive a contradiction.

**Notation.** H is the plane of the ellipse. Q is the polynomial of degree 2 on H that vanishes on the ellipse and is positive outside. Its quadratic part Q₂ is positive definite. Let Π = H ∩ {x ≥ 0}. Each f_i restricted to H has degree at most 2 and vanishes on the ellipse, so

f = Q v on H, with v ∈ R³ constant, and v ≠ 0 by (d).

Let σ = f₁ + f₂ + f₃. Its coefficients of degree 2 are ≤ 0, because a reaction that starts from 2 molecules cannot increase their number. We call this fact (S).

### Step 1: some P_i is zero

**(1a)** *If Π meets the face x_i = 0, then v_i ≥ 0. If it meets it at a point where the two other coordinates are > 0 and v_i = 0, then P_i = 0.* At such a point f_i = P_i ≥ 0, f_i = Q v_i and Q > 0. If v_i = 0, then P_i vanishes at a point with positive coordinates, so all its coefficients are 0.

**(1b) Π bounded.** Then H = {n·x = 1} with n₁, n₂, n₃ > 0, and Π is a triangle that meets each face in its relative interior. So v_i ≥ 0 for all i. Suppose v₁, v₂, v₃ > 0. Replacing 1 by n·x, every polynomial of degree at most 2 on H is written in a unique way as a quadratic form in x. Let q be the form of Q. In the form of f_i, the monomials without x_i come only from P_i, so their coefficients are ≥ 0. As v_i > 0, the coefficients of q on the monomials without x_i are ≥ 0. Every monomial of degree 2 omits at least one of the three species. So all coefficients of q are ≥ 0, and Q ≥ 0 on Π. This is false inside the ellipse. So some v_i is 0, and P_i = 0 by (1a).

**(1c) Π unbounded.** Let d ≥ 0 be a direction at infinity of Π. By (S), the quadratic part of σ is ≤ 0 at d. It equals Q₂(d)(v₁ + v₂ + v₃), so v₁ + v₂ + v₃ ≤ 0. As v ≠ 0, some component is < 0, say v₁. By (1a), Π does not meet the face x₁ = 0. So H is not parallel to the axis of X₁, since otherwise we could go down from the ellipse to this face. With y = x₂ and z = x₃,

H : x₁ = L(y, z) = c₀ + c₁y + c₂z, with L > 0 on {y, z ≥ 0}, so c₀ > 0 and c₁, c₂ ≥ 0.

Then Π meets the faces y = 0 and z = 0 at points where the other coordinates are > 0, so v₂, v₃ ≥ 0. If one of them is 0, then P₂ or P₃ is 0 and step 1 is done. Suppose v₂, v₃ > 0.

- *c₁ and c₂ are not both 0.* If c₁ = c₂ = 0, then x₁ is constant on H, and the coefficient of y² in f₁ comes only from P₁. It is ≥ 0, but it is the coefficient of y² in Q, which is > 0, times v₁ < 0. Contradiction.
- *v₁ + v₂ + v₃ = 0.* On H, the monomials of f₂ without y come from P₂(L, z), with coefficients ≥ 0. As v₂ > 0, the coefficients of 1, z, z² in Q are ≥ 0. In the same way, with f₃, those of 1, y, y² are ≥ 0. As Q < 0 at a point with y, z > 0, the coefficient of yz in Q is < 0. By (S) and c₁, c₂ ≥ 0, the coefficients of y² and yz in σ restricted to H are ≤ 0. The first gives v₁ + v₂ + v₃ ≤ 0, the second gives ≥ 0.
- *σ has degree ≤ 1.* Since σ vanishes on H, σ = (c₀ + c₁y + c₂z − x₁)(m₀ + μ₁x₁ + μ₂y + μ₃z). By (S), the coefficients give: x₁²: μ₁ ≥ 0; x₁y: μ₂ ≥ c₁μ₁; x₁z: μ₃ ≥ c₂μ₁; y²: c₁μ₂ ≤ 0; z²: c₂μ₃ ≤ 0; yz: c₁μ₃ + c₂μ₂ ≤ 0. Say c₁ > 0, the other case being symmetric. Then μ₂ = 0, so μ₁ = 0, so μ₃ ≥ 0, and yz gives μ₃ ≤ 0. So μ₃ = 0.
- *Contradiction.* The terms of degree 2 of σ are 0, and every reaction that starts from 2 molecules contributes to them with sign ≤ 0. So these reactions conserve the number of molecules. By weak reversibility, no reaction connects complexes with 2 molecules to the others. So σ = m₀(c₀ + c₁y + c₂z − x₁) comes only from the complexes 0, X₁, X₂, X₃. For these, the constant term is ≥ 0 and the coefficients of x₁, y, z are ≤ 0. So m₀ ≥ 0 and m₀c₁ ≤ 0, which gives m₀ = 0 and σ = 0. Then no reaction starts or ends at 0, and every reaction conserves x₁ + x₂ + x₃. This contradicts dim S = 3.

So some P_i is 0. Say **P₁ = 0**.

### Step 2: P₁ = 0 is impossible

**Separation.** By (f), complexes with X₁ and complexes without X₁ are not connected. The first are X₁, 2X₁, X₁ + X₂ and X₁ + X₃. Removing one X₁ from each gives a weakly reversible network on 0, X₁, X₂, X₃, with field g. So

f = x₁ g(x) + h(x₂, x₃), with h₁ = 0,

where h is the field of a weakly reversible network of degree at most 2 in X₂ and X₃.

**The plane.** We have g₁ = k₀ + k₂x₂ + k₃x₃ − βx₁ with k₀, k₂, k₃, β ≥ 0. If β = 0, no reaction starts from 2X₁, so by weak reversibility none ends there, g₁ = 0, and x₁ is conserved, against dim S = 3. So β > 0. On the ellipse x₁ > 0 and f₁ = 0, so g₁ = 0. So H is the plane x₁ = L(y, z) = (k₀ + k₂y + k₃z)/β, with coefficients ≥ 0.

**Signs of v₂ and v₃.** On H, f₁ = x₁g₁ = 0, so v₁ = 0 and (v₂, v₃) ≠ 0. At a point of Π with y = 0 and z > 0, f₂ = L g₂ + h₂ ≥ 0, because all terms without y have coefficients ≥ 0. As Q > 0 there, v₂ ≥ 0. In the same way v₃ ≥ 0.

**Conclusion.** On H, g₁ = 0, so f₂ + f₃ = L·(g₁ + g₂ + g₃) + (h₂ + h₃). The coefficients of x₁, y, z in g₁ + g₂ + g₃ are ≤ 0, because a single molecule can only stay single or disappear. The coefficients of degree 2 in h₂ + h₃ are ≤ 0 too. As L has coefficients ≥ 0, the coefficient of y² in f₂ + f₃ is ≤ 0. It equals the coefficient of y² in Q, which is > 0, times v₂ + v₃. So v₂ + v₃ ≤ 0, and v₂ = v₃ = 0. Contradiction. ∎

## 7. Proof of Theorem 1 (2 species, degree 3)

Suppose E is infinite. If dim S = 1, then f is a polynomial in one variable times a fixed vector, with infinitely many zeros, so it vanishes on the whole class, against (d). This also covers 1 species. So dim S = 2 and P is the open quadrant.

By (g), with slack species Z, we get F = (F_x, F_y, F_z), homogeneous of degree 3 with sum 0. For i ∈ {x, y, z}, P_i is the sum of the monomials of F_i without the variable i, with coefficients ≥ 0. Let T be the triangle {x, y, z ≥ 0, x + y + z = 1}. Its interior is P.

By (a), f_x and f_y are both nonzero. As E is infinite, they have a common irreducible factor h that vanishes at infinitely many points of E. Its degree is 1, 2 or 3. Degree 1 is excluded by (d).

**Factor of degree 3.** Then F = h v with v constant, v ≠ 0, with sum 0. The zeros of h in P form E, which is compact. So h has constant sign in P near the boundary of T. Choose h ≥ 0 on the boundary. Some v_i is < 0. On the side i = 0, F_i = P_i ≥ 0 and F_i = h v_i ≤ 0. So h = 0 on this whole side, and the variable i divides h. This is impossible, because h is irreducible and vanishes in P.

**Factor of degree 2.** By (d), h is the equation of an ellipse contained in P. Let q be its homogeneous form, < 0 inside and > 0 outside. So q > 0 on the whole boundary of T. We have

F = q ℓ, with ℓ = (ℓ_x, ℓ_y, ℓ_z) linear, with sum 0.

*Step 1: no P_i is zero.* Suppose P_x = 0; the three variables play the same role. By (f), complexes with X and without X are not connected. So F_x = x g_x, where g is the field of a network whose complexes have 2 molecules. On x = 0, 0 = P_x = q ℓ_x and q > 0, so ℓ_x = a x and g_x = a q. The coefficients of x² and y² in q are > 0, because q > 0 at the vertices of T. The coefficient of y² in g_x is ≥ 0, since X is absent from the source, so a ≥ 0. The coefficient of x² in g_x is ≤ 0, since 2X can only lose copies of X, so a ≤ 0. So F_x = 0. By (a), every reaction conserves x. With conservation of the total this gives dim S ≤ 1. Contradiction.

*Step 2: a normal form.* Rescaling x, y and z by positive factors, we can write

q = x² + y² + z² − c₁ yz − c₂ zx − c₃ xy.

This keeps the signs of the coefficients of the P_i. The sum of the components is no longer 0, but this is not used below. On the side x = 0, ℓ_x = by + b′z, and

P_x = (y² − c₁ yz + z²)(by + b′z) = b y³ + (b′ − c₁b) y²z + (b − c₁b′) yz² + b′ z³.

The four coefficients are ≥ 0, and b, b′ are not both 0 by step 1. If c₁ > 0, then b′ ≥ c₁b and b ≥ c₁b′. So b and b′ are > 0, and 1 ≥ c₁². So c₁ ≤ 1. In the same way c₂ ≤ 1 and c₃ ≤ 1.

*Step 3: contradiction.* For x, y, z > 0,

q ≥ x² + y² + z² − yz − zx − xy = ½[(x − y)² + (y − z)² + (z − x)²] ≥ 0.

But q < 0 inside the ellipse, which lies in P. ∎

At degree 4 the factor ℓ is quadratic, and (y² − cyz + z²)(y² + √2 yz + z²) has coefficients ≥ 0 for c up to √2. The bound exceeds 1 and step 3 fails. This is consistent with the example of degree 4 in [1].

## 8. No ellipse with 4 species at degree 2

**Proposition 3.** *With 4 species and degree at most 2, E contains no ellipse and no ellipsoid.*

An ellipsoid contained in E contains ellipses, so it is enough to exclude ellipses.

### 8.1 Setting

By (g), we get N = 5 species X₀, …, X₄ and a field F of degree 2, homogeneous, with sum 0. Suppose that f vanishes on an ellipse in a class P. Place it at x₀ = 1, and let H be the 3-dimensional linear space that it spans. Let q be the quadratic form on H that vanishes on the ellipse, negative inside the cone over the ellipse and positive outside this cone and its opposite. Then

F = q v on H, with v constant, v ≠ 0 and v₀ + … + v₄ = 0.

(v ≠ 0 because f is not zero on the plane of the ellipse, by (d).) So some component of v is < 0. Let Π = H ∩ {x ≥ 0}, a cone whose base is a convex polygon. We say that i is *touched* if x_i vanishes at a nonzero point of Π. If i is touched, then v_i ≥ 0, since at this point F_i = P_i ≥ 0 and q > 0. So at least one species is not touched.

### 8.2 Polygon lemma

**Lemma.** *If Π has 3 or 4 edges, then for some edge, v_i = 0 for every species i that vanishes on this edge.*

*Proof.* Let B be the polar form of q, and V₁, …, V_m the vertices in cyclic order. Suppose that each edge (V_a, V_{a+1}) carries a vanishing species i with v_i > 0. On the plane spanned by this edge, v_i q = P_i. Here P_i is a sum with coefficients ≥ 0 of products x_k x_l, and the polar form of such a product is ≥ 0 at two points of Π. So B(V_a, V_{a+1}) ≥ 0. Moreover q(V_a) > 0.

- *Triangle.* Every point of Π is Σ λ_a V_a with λ_a ≥ 0, and all B(V_a, V_b) are ≥ 0. So q ≥ 0 on Π.
- *Quadrilateral.* Let M be on the intersection of the diagonals: M = aV₁ + bV₃ = cV₂ + dV₄ with positive coefficients. Then q(M) = B(aV₁ + bV₃, cV₂ + dV₄) involves only edges, so q(M) ≥ 0. Also B(V_a, M) ≥ 0 for every a, writing M on the other diagonal. So q ≥ 0 on each of the four triangles (V_a, V_{a+1}, M), and on Π.

But q < 0 inside the ellipse. Contradiction. ∎

Each edge carries at least one vanishing species, and a species vanishes on at most one edge. As at least one species is not touched, Π has at most N − 1 = 4 edges, and the lemma applies. Let I be the set of species that vanish on the edge given by the lemma. The species of I are proportional to each other on H.

### 8.3 Eliminating the species of I

On this edge, F_i = P_i = 0 for i ∈ I, and the species outside I are > 0 in its interior. So every monomial of P_i contains a species of I. So no reaction produces a species of I from a complex without species of I. By weak reversibility, complexes with and without species of I are not connected.

**(★)** *On H, each x_i with i ∈ I is a combination with coefficients ≥ 0 of the species outside I.*

*Proof.* Let t be the sum of the x_i, i ∈ I. Its rate of change is 0 on H. Only reactions between a complex with one molecule from I and a complex with two change t. The x_i, i ∈ I, are fixed positive multiples of t on H. Dividing by t, we get 0 = Λ − βt on H, where Λ is a combination with coefficients ≥ 0 of the x_m, m ∉ I, and β ≥ 0.

- If β > 0, then t = Λ/β.
- If β = 0, no reaction goes from two molecules of I to one. By weak reversibility none goes the other way, and t is conserved. If 0 ∉ I, then t is constant on the class, so t = C x₀, and x₀ is outside I. If 0 ∈ I, then the total and t are conserved, so the sum of the species outside I is constant on the class. It equals C x₀ with C > 0, so x₀ is a combination with coefficients ≥ 0 of the species outside I, and so is t. ∎

### 8.4 End of the proof

**Final fact.** *Suppose H is parametrised by 3 of the species, and each other species i is a combination of these with coefficients ≥ 0 and has v_i = 0. Then we have a contradiction.* Indeed Π is the whole cone where the 3 coordinates are ≥ 0. So these 3 species are touched, and their v_i are ≥ 0. Their sum is 0, so v = 0.

**I has at most 2 species.** Π has at least 3 edges, carried by different species, and one species is not touched. So |I| ≤ 5 − 1 − 2 = 2.

**Case |I| = 2.** Three species remain outside I. By (★) they parametrise H, and the final fact applies.

**Case I = {j}.** Then v_j = 0 and x_j = L(x′) on H, where x′ denotes the 4 other species and L has coefficients ≥ 0. Dividing by X_j the complexes that contain it, we get F = x_j g + h, where g is the field of a weakly reversible network of reactions X_a → X_b on the 5 species, and h that of a weakly reversible network without X_j, whose complexes have 2 molecules. We use Λ and β from the proof of (★), with t = x_j.

*Reduction to 4 species.* On x_j = L(x′), F becomes F′ = L·G + h, where G is the network g with X_j eliminated. If β > 0, then L = Λ/β, and each path a → j → b is replaced by a direct reaction, with rate constant k(a → j) k(j → b)/β. This keeps strong connectivity. If β = 0, X_j does not react in g, and G = g. As L is a sum of the x_m with coefficients ≥ 0, L·G is a sum of networks X_m + X_a → X_m + X_b. So F′ is the field of a weakly reversible network on 4 species whose complexes have 2 molecules. We still have F′ = q v′ on H, with v′ ≠ 0 of sum 0, and Π has not changed.

*Second round.* One of the 4 species is not touched, as before. So Π is a triangle, and each edge carries exactly one of the 4 species. The lemma gives k with v_k = 0 and P′_k = 0. We show that x_k is a combination with coefficients ≥ 0 of the 3 others. Let β′ be the constant β of (★) for the reduced network and the species k. If β′ > 0, the proof of (★) applies. If β′ = 0, x_k is conserved by the reduced network, so by G and by h. There are two possibilities.

*(i) X_k is connected to no species in g.* Then x_k is conserved by the original network.

- *k ≥ 1, j ≠ 0.* Then x_k = b x₀, and x₀ is one of the 3 others.
- *k ≥ 1, j = 0.* Then x_k = b x₀ and x₀ = L(x′). If β = 0, x₀ and the total are conserved, so x₀ = (Σ_{m≥1} x_m)/C, with b < C since the other species are positive. So (1 − b/C) x_k = (b/C) × (sum of the 3 others). If β > 0, X_k is not connected to X₀ in g, so x_k does not appear in L, and x_k = b L.
- *k = 0.* Then x₀ and the total are conserved, so Σ_{m≥1} x_m = C x₀. If β > 0, x₀ does not appear in L, because X₀ is not connected to X_j in g. Replacing x_j by L gives x₀ as required. If β = 0, x_j is conserved, so x_j = a x₀ with a < C, and (C − a) x₀ is the sum of the 3 others.

*(ii) X_k is connected in g only to X_j.* Then x_j = λ x_k on H with λ > 0, and x_j + x_k is conserved by the original network. If j, k ≥ 1, then (1 + λ) x_k = C x₀, and x₀ is one of the 3 others. If j = 0 or k = 0, the sum of the 3 others is conserved, so it equals C x₀, and x₀ is x_k or λ x_k.

In all cases 3 free species remain, and the final fact applied to F′ gives a contradiction. This proves Proposition 3. ∎

**Proof of Theorem 3.** With 4 species and a conservation law, dim S ≤ 3. If dim S ≤ 2, use Proposition 1. If dim S = 3 and E is infinite, Proposition 2 gives an ellipse in E, against Proposition 3. ∎

**Why the argument stops at 4 species.** With 5 species, N = 6 and Π can have 5 edges, so the polygon lemma no longer applies. This is what happens in Example B of the note: Π is a pentagon, the 5 species have v_i > 0, and only the slack species is not touched, with v₀ < 0.

## 9. Proof of Theorem 4, part 1

Two classical facts are used. Let Z be an irreducible curve of degree d in Pⁿ, contained in no hyperplane, possibly singular.

- *Conditions on quadrics.* A general hyperplane section Γ of Z is a set of d points in general position. It imposes at least min(d, 2n − 1) conditions on quadrics, and Z imposes at least n + 1 more than Γ. See [6], Section 2.1, and [7], Lemma 3.2.
- *Castelnuovo's bound.* The arithmetic genus of Z is at most C(m, 2)(n − 1) + m r, where d − 1 = m(n − 1) + r and 0 ≤ r < n − 1. See [7], Proposition 3.1. For n = 4 this is 1 if d = 5, and 2 if d = 6.

There are 4 species and dim S = 4, so P is the open orthant of R⁴. By (a), the components of f are 4 independent polynomials of degree at most 2 that vanish on E. Quadrics in P⁴ form a space of dimension 15. So a curve or surface that contains infinitely many points of E imposes at most 11 conditions on quadrics.

**Dimension 3 is excluded.** A common factor of degree 2 would make the f_i proportional. A common factor of degree 1 whose hyperplane meets P is excluded by (d). If its hyperplane does not meet P, then f_i = g l_i with four independent affine functions l_i on R⁴, which have at most one common zero, and E is finite.

**Surfaces.** Let Z be an irreducible surface that contains a piece of surface of E.

- *Z in no hyperplane.* A general hyperplane section is an irreducible curve in P³ that lies in no plane, of degree at least 3. It imposes at least 4 + min(d, 5) ≥ 7 conditions. So Z imposes at least 5 + 7 = 12. Excluded.
- *Z a plane.* Excluded by (d).
- *Z in a hyperplane, not a plane.* By (d), f is not zero on this hyperplane, so Z is a quadric. By (c), its components that meet P are compact, so it is an ellipsoid. Excluded by Proposition 3.

**Curves.** Let Z be an irreducible curve that contains infinitely many points of E.

- *Z planar.* By (d), f is not zero on its plane, so Z is a conic, hence an ellipse. Excluded by Proposition 3.
- *Z in a hyperplane T, not planar.* Let ρ be the number of independent quadrics obtained by restricting f to T. By (d), ρ ≥ 1. No such quadric is reducible, since Z is not planar. If ρ = 1, f vanishes on this whole quadric, which contains a surface through points of Z in P. This is excluded above. So ρ ≥ 2, and as in Proposition 2, Z has degree 3 or 4. Degree 3 is excluded because every component of a real twisted cubic is unbounded. What remains is a quartic, the intersection of two quadrics of T.
- *Z in no hyperplane, of degree d.* It imposes at least 5 + min(d, 7) conditions. This is at most 11, so d ≤ 6.
  - d = 4: a rational normal quartic.
  - d = 5: the arithmetic genus is at most 1. A rational curve of odd degree meets every real hyperplane in a real point of its parametrisation, so its infinite real components are all unbounded, and it is excluded by (d). What remains is a smooth elliptic quintic.
  - d = 6: the arithmetic genus is at most 2.

By (d), the part of Z in P is made of bounded components of Z. This proves part 1. ∎

## 10. Proof of Theorem 4, part 2

With the slack species, the claim is that P_i ≠ 0 for i = 0, …, 4. Suppose P_j = 0, and let Z be a curve of part 1.

**A linear form.** By (f), F = x_j g + h, where g is the field of a weakly reversible network of reactions X_a → X_b and h that of a network without X_j. So F_j = x_j g_j, with g_j = Σ_{a≠j} k_a x_a − βx_j, k_a ≥ 0 and β ≥ 0. If β = 0, weak reversibility makes all k_a zero, and x_j is conserved, against dim S = 4. So β > 0 and g_j ≠ 0. On Z ∩ P, x_j > 0 and F_j = 0, so g_j vanishes on Z.

**Z in no hyperplane.** Then g_j = 0, a contradiction. This settles rational normal quartics, quintics and sextics.

**Z a quartic in a hyperplane T.** Then T is the hyperplane x_j = L(x′), where x′ denotes the 4 other species and L = Σ k_a x_a/β has coefficients ≥ 0. As in Section 8.4, the restriction F′ of F to T is the field of a weakly reversible network on these 4 species whose complexes have 2 molecules. Let S′ be the span of its reactions.

- The quadrics of T that contain Z form a space of dimension 2, and by Section 9 at least 2 independent ones occur in F′. So by (a), dim S′ = 2, and the zeros of F′ in T are exactly the points of Z.
- So the reduced network conserves the sum s of the x′ and one more linear form m = Σ m_i x_i, not proportional to s. Its positive classes are given by the values of s and of m/s, and m/s takes all values in the open interval ]min m_i, max m_i[, which is not empty.
- By (e), each of these classes contains a positive steady state. It lies on Z after rescaling to x₀ = 1. So m/s takes all values of this open interval on Z ∩ P.
- But Z ∩ P is compact by (c), so m/s reaches a minimum on it. Contradiction. ∎

## 11. What remains open

For 4 species without a conservation law, one statement is missing:

> For every curve of the four types of Theorem 4, if quadrics F₀, …, F₄ vanish on it, have sum 0, and the coefficients of every P_i are ≥ 0, then at least one P_i is 0.

With Theorem 4 it would exclude 4 species, and the minimum at degree 2 would be 5. We could neither prove nor refute it. The argument for ellipses does not carry over, because F is no longer one quadratic form times a constant vector.

Numerical evidence, which proves nothing: the statement held for about 4,700 random curves of these types (linear programs in floating point), and a guided search of about 70,000 evaluations found no counterexample. The samples did not require a bounded component for three of the four types, and sextics of genus below 2 were not tested. These search programs are not in this repository.

## 12. Limits

- No independent expert has checked these proofs. They were reread only by Claude.
- To check first: tool (e); step 1, case (1c), of Theorem 2; the case I = {j} in Section 8.4; and the quartic case in Section 10.
- The literature search was partial (Section 2). An earlier proof of some of these statements may exist.

## References

1. B. Boros, G. Craciun, P. Y. Yu. Weakly reversible mass-action systems with infinitely many positive steady states. SIAM J. Appl. Math. 80(4), 1936–1946, 2020. arXiv:1912.10302.
2. J. Deng, M. Feinberg, C. Jones, A. Nachman. On the steady states of weakly reversible chemical reaction networks. arXiv:1111.2386, 2011 (preprint).
3. B. Boros, J. Hofbauer. Limit cycles in mass-conserving deficiency-one mass-action systems. Electron. J. Qual. Theory Differ. Equ. 2022, No. 42. arXiv:2202.10406.
4. T. Correia. Minimal weakly reversible bimolecular Hopf oscillators. Zenodo, 2026. doi:10.5281/zenodo.25239063 (preprint).
5. S. Peng, C. Deng, Y. Zou, R. Li. Weakly reversible mass-action systems have no nontrivial absolute concentration robustness. arXiv:2611.38052, 2026 (preprint).
6. I. Petrakiev. A step in Castelnuovo theory via Gröbner bases. arXiv:math/0604517, 2006.
7. G. Staglianò. On special quadratic birational transformations of a projective space (thesis, University of Catania), chapter 3. arXiv:1302.5579, 2013.
