# An Unconditional Arithmetic Coupon-Collector Theorem for Random Multiquadratic Extensions

*Poisson statistics for the last missing Frobenius elements and a Gumbel law for complete coverage*

[Tuomas Peronvuo](https://orcid.org/0009-0003-1626-3614) · 20 December 2026 · Research preprint

**[Read the paper (PDF)](Prism-Prime-Panel-Covering.pdf)** · [LaTeX source](hexagon_upload/main.tex) · [pdfLaTeX source ZIP](hexagon_upload/prism_hexagon_pdflatex.zip) · [Companion manuscripts](manuscripts/) · [Computational checks](replays/) · [AI disclosure](AI_PROVENANCE.md)

## Result and scope

Let $F=\mathbb{Q}(\sqrt{p_1},\ldots,\sqrt{p_h})$, where the $p_j$ are distinct primes sampled uniformly without replacement from $(Y,2Y]$. The degree is $n=2^h$. We read the primes $\ell\equiv17\pmod{32}$ outside this interval in increasing order and record their Frobenius elements in $F$. When $h\to\infty$ and $h=o(\log Y)$, we obtain an unconditional Poisson limit of mean $e^{-x}$ for the number of elements still missing after $\lfloor n(\log n+x)\rfloor$ observations. The first index of complete coverage, divided by $n$ and centered at $\log n$, has a standard Gumbel limit. We also give bounds on the completion window when $\liminf(\log Y)/h>2(\log 2)^2$. In the separate regime $h=Y^{a+o(1)}$ with $0<a<1/2$, we bound the missing fraction unconditionally and study prescribed lists and elliptic trace sums under explicit Riemann hypotheses. The full-alphabet limit in this latter regime remains open.

The probability is over the sampled row primes. The sequence of tested primes is deterministic. The results are presented for independent review. The computations check finite identities and examples.

## Guide to the proofs

| Companion | Where to start |
| --- | --- |
| [Directional covering](manuscripts/Prism_Directional_Covering.md) | Theorem U, part 1 and Theorem W2 give the full limit. Theorem W gives the completion window. Section B gives the conditional reduction (B14). |
| [Antipodal load](manuscripts/Prism_Antipodal_Load.md) | Sections 2, 6 and 8 develop the matrix, deletion and allocation estimates used in the directional comparison. |
| [Arithmetic covering](manuscripts/Prism_Arithmetic_Covering.md) | Theorem 1 and Sections 1–5 give the moment range and missing-fraction bound in the polynomial regime. |
| [Pinned transport](manuscripts/Prism_Pinned_Transport.md) | Theorem 2 gives the unconditional estimate for capped derivatives. |
| [Barrier extensions](manuscripts/Prism_Barrier_Extensions.md) | Theorem C1 treats small prescribed lists. Theorem D and equations (17)–(19) identify the completing prime as the twist parameter in a sum over row primes. |
| [Two frontiers](manuscripts/Prism_Two_Frontiers.md) | Sections 1–3 specify the polynomial list ranges, the two product laws and the bound on prefix counts. |
| [One column](manuscripts/Prism_One_Column.md) | Lower-tail conditioning and estimates for prescribed lists. |
| [Swap transport](manuscripts/Prism_Swap_Transport.md) | A sufficient condition for the unresolved polynomial-regime limit, together with finite checks. |

## Reproduce the finite checks

Use Python 3.10 or later with NumPy. From the repository root run

```bash
bash verify_all.sh
```

The script verifies the 51 entries of [SHA256SUMS](SHA256SUMS) and runs the arithmetic covering, barrier, frontiers, odds and transport suites. It uses the supplied tables. See the companion manuscripts for the separate C++17 and OpenMP regeneration steps. Last-place numerical differences in transport quadrature diagnostics can occur across platforms.

## Reuse

The manuscripts and documentation are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The verification scripts and C++ replay sources are available under the [MIT License](https://opensource.org/license/mit).
