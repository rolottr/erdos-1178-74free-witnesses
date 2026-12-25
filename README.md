# Erdős Problem #1178: Explicit $(7, 4)$-Free 3-Graph Lower Bounds for $n \in \{26, 27, 28, 29, 30, 33, 36\}$ and Balanced Tripartite Extensions $F(9), F(10), F(11), F(12)$

**Outcome: PARTIAL.** This repository supplies explicit, independently verified $(7, 4)$-free 3-uniform hypergraphs (every four distinct triples span at least eight vertices) for $n \in \{24, 26, 27, 28, 29, 30, 33, 36\}$, establishing new finite lower bounds on $M(n) = f_3(n; 7, 4)$ and extending the balanced tripartite sequence $F(N)$ of Wu–Peng ($N \le 8$) to $N = 9, 10, 11, 12$. The Brown–Erdős–Sós asymptotic conjecture $f_3(n; 7, 4) = o(n^2)$ remains open.

## Summary of Certified Witnesses

| Vertices $n$ | Structure | Prior Recorded Frontier (Dec 2026) | **Certified Witness $m$** | Implied Bound |
|---:|---|---|---:|---|
| 24 | Balanced tripartite $(8, 8, 8)$ | $M(24) = F(8) = 42$ (Wu–Peng; Zenodo 25615113) | **<!-- const:M24_base -->42<!-- /const -->** | Exact baseline reproduced |
| 26 | Tripartite $(8, 9, 9)$ | No explicit witness $> 42$ located | **<!-- const:M26_ge -->44<!-- /const -->** | $M(26) \ge 44$ |
| 27 | Balanced tripartite $(9, 9, 9)$ | Wu–Peng balanced table stops at $F(8) = 42$ | **<!-- const:M27_ge -->48<!-- /const -->** | $M(27) \ge F(9) \ge 48$ |
| 28 | General linear (non-tripartite) | No explicit witness located | **<!-- const:M28_ge -->51<!-- /const -->** | $M(28) \ge 51$ |
| 29 | General linear (non-tripartite) | No explicit witness located | **<!-- const:M29_ge -->52<!-- /const -->** | $M(29) \ge 52$ |
| 30 | Balanced tripartite $(10, 10, 10)$ | Wu–Peng balanced table stops at $F(8) = 42$ | **<!-- const:M30_ge -->55<!-- /const -->** | $M(30) \ge F(10) \ge 55$ |
| 33 | Balanced tripartite $(11, 11, 11)$ | Wu–Peng balanced table stops at $F(8) = 42$ | **<!-- const:M33_ge -->64<!-- /const -->** | $M(33) \ge F(11) \ge 64$ |
| 36 | Balanced tripartite $(12, 12, 12)$ | Wu–Peng balanced table stops at $F(8) = 42$ | **<!-- const:M36_ge -->75<!-- /const -->** | $M(36) \ge F(12) \ge 75$ |

All 8 witnesses are stored in `witnesses.json` (SHA-256 `<!-- const:witnesses_sha256 -->dc4d9e297e6c79634f860cdd7676aea2890ca2c590e683f8455d6f17d4ff5e29<!-- /const -->`). Notably, the $n = 28$ witness (`51` triples) strictly exceeds our best tripartite $(9, 9, 10)$ construction (`50` triples) by adding a single cross-part linear triple `(1, 21, 27)`, and the $n = 36$ balanced tripartite witness achieves $75 / 12^2 = 0.5208 > 1/2$ (above the asymptotic limit density $1/2$ for balanced tripartite systems proved by Wu–Peng).

## Context and Credit

Prior work consulted on 25 December 2026:
- P. Wu and Q. Peng ([Zenodo 25067086](https://zenodo.org/records/25067086), 11 Dec 2026): exact $M(7..15) = 3,4,6,7,9,12,13,15,18$ and exact balanced tripartite maxima $F(3..8) = 6, 12, 16, 22, 30, 42$;
- Bitmatico (EPAD `cdj8tc`, [Zenodo 25527017](https://zenodo.org/records/25527017) & [Zenodo 25615113](https://zenodo.org/records/25615113), 22–24 Dec 2026): exact $M(16..22) = 18,21,23,25,28,31,34$, $M(24) = 42$, $37 \le M(23) \le 38$, and $42 \le M(25) \le 46$;
- David Balsa (EPAD `o75zhu`, 23 Dec 2026): explicit $M(22) \ge 34$ witness;
- ToskElCalcetin (`r4bnuh`, `hmex77`, `j76uya`, `vt2nuy`): asymptotic upper bounds on $D(e)$ and density constants.

## Verification (< 2 seconds, Python 3 stdlib only)

Both verifiers check the raw definition over all $\binom{m}{4}$ quadruples of triples directly without assuming linearity:

```sh
python3 verify.py                       # Exact 64-bit bitmask verifier (~0.4s)
python3 verify.py --self-test           # Planted Pasch (6,4) and (7,4) negative controls
python3 verify.py --self-test-violation # Exits 10 with VIOLATION: on planted fault
python3 independent/crosscheck_sets.py  # Independent frozenset-union verifier (zero bitmasks)
```
