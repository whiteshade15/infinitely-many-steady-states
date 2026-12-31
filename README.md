# Weakly reversible networks of degree 3 and 2 with infinitely many positive steady states

Author: Cyrus White (whiteshade15) (with Claude, an AI system by Anthropic). 25 December 2026, revised 27 December 2026. Preprint, not peer reviewed.

Two explicit weakly reversible mass-action networks, each with a full ellipse of positive steady states inside one stoichiometric compatibility class:

- Example A: degree 3, 3 species, 20 reactions.
- Example B: degree 2, 5 species, 24 reactions, integer rate constants up to 124,741. The note also proves that degree 2 is the smallest possible.

The note also gives two variants of Example B: one with 23 reactions and larger integer rate constants, and one with 21 reactions and real rate constants. For the last one only existence is proved, by interval arithmetic, and it is the most fragile result here. A third variant has only 12 complexes (26 reactions, integer rate constants).

The note also gives a lower bound: at degree 2 with 5 species and a stoichiometric subspace of dimension 5, a weakly reversible network with an ellipse of positive steady states has at least 9 complexes. An earlier version stated this bound under an extra condition (H). See "Changes" below.

In both examples, the right-hand side has no common polynomial factor. If correct, this answers two questions left open by B. Boros, G. Craciun and P. Y. Yu ([arXiv:1912.10302](https://arxiv.org/abs/1912.10302)), whose published example has degree 4.

## Appendix: fewer species

`appendix.pdf` gives proofs, not checked by any independent expert, that the set of positive steady states in a class is finite for:

- 2 species at degree 3;
- 3 species at degree 2;
- 4 species at degree 2 with a conservation law.

The case of 4 species at degree 2 without a conservation law remains **open**. Part of the 3-species case follows from known arguments, cited in the appendix.

## Files

- `steady-states-degree-two.pdf`: short article for specialists, 31 December 2026 (start here).
- `note.pdf`, `note.md`: the note.
- `appendix.pdf`, `appendix.md`: the appendix on small numbers of species.
- `size-bound.pdf`, `size-bound.md`: proof of the lower bound.
- `degree3.json`, `degree2.json`, `degree2-23.json`, `degree2-12c.json`: the exact networks. `[a, b, "k"]` is the reaction from complex a to complex b with rate constant k. `curve` is the ellipse c + u cos θ + v sin θ.
- `degree2-21.json`: the 21-reaction variant, with approximate numbers (error below 1e-24).
- `verify1.py`: exact check with the Python standard library.
- `verify2.py`: symbolic check, needs `pip install sympy networkx`.
- `verify3.py`: existence certificate for the 21-reaction variant, Python standard library.

Run `python3 verify1.py degree2.json`, and the same for `degree3.json`, `degree2-23.json`, `degree2-12c.json` and `verify2.py`. Run `python3 verify3.py degree2-21.json`. SHA-256 sums are in `SHA256SUMS`.

## Changes on 27 December 2026

Example B was replaced by a network with fewer reactions and much smaller rate constants. The first version stays in the history of this repository. The variants, `verify3.py` and reference [6] of the note were added. The appendix is unchanged. Its remark about Example B (a pentagon, five positive v_i) was checked again for the new network.

A later revision on the same day added the 12-complex variant and the conditional lower bound (`degree2-12c.json`, `size-bound.md`, `size-bound.pdf`). The other networks did not change.

A third revision corrects the lower bound. Condition (H) of the previous version, taken literally, fails for some networks. A slightly weaker condition is now proved to hold always, and the bound of 9 complexes no longer needs an assumption (`note.md`, `size-bound.md` and their PDF files). The networks and the programs did not change.

## Changes on 31 December 2026

The short article was added. It also reports one further isolated positive steady state, off the ellipse, for each of Examples A and B, found numerically. The networks and the programs did not change.

## Limits

No independent expert has checked the results. No earlier example of degree 3 or 2 was found, but one may exist. The search, the programs and the text were produced with Claude under the direction of Cyrus White (whiteshade15).
