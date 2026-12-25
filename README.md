# Weakly reversible networks of degree 3 and 2 with infinitely many positive steady states

Author: Cyrus White (whiteshade15) (with Claude, an AI system by Anthropic). 25 December 2026. Preprint, not peer reviewed.

Two explicit weakly reversible mass-action networks, each with a full ellipse of positive steady states inside one stoichiometric compatibility class:

- Example A: degree 3, 3 species, 20 reactions.
- Example B: degree 2, 5 species, 25 reactions. The note also proves that degree 2 is the smallest possible.

In both, the right-hand side has no common polynomial factor. If correct, this answers two questions left open by B. Boros, G. Craciun and P. Y. Yu ([arXiv:1912.10302](https://arxiv.org/abs/1912.10302)), whose published example has degree 4.

## Appendix: fewer species

`appendix.pdf` gives proofs, not checked by any independent expert, that the set of positive steady states in a class is finite for:

- 2 species at degree 3;
- 3 species at degree 2;
- 4 species at degree 2 with a conservation law.

The case of 4 species at degree 2 without a conservation law remains **open**. Part of the 3-species case follows from known arguments, cited in the appendix.

## Files

- `note.pdf`, `note.md`: the note.
- `appendix.pdf`, `appendix.md`: the appendix on small numbers of species.
- `degree3.json`, `degree2.json`: the exact networks. `[a, b, "k"]` is the reaction from complex a to complex b with rate constant k. `curve` is the ellipse c + u cos θ + v sin θ.
- `verify1.py`: exact check with the Python standard library.
- `verify2.py`: symbolic check, needs `pip install sympy networkx`.

Run `python3 verify1.py degree2.json`, and the same for the other file and program. SHA-256 sums are in `SHA256SUMS`.

## Limits

No independent expert has checked the results. No earlier example of degree 3 or 2 was found, but one may exist. The search, the programs and the text were produced with Claude under the direction of Cyrus White (whiteshade15).
