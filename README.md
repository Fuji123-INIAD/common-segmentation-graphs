# Common Precomputation for Exact Noisy Piecewise Polynomial Segmentation

**Yuki Fujita** · Independent Researcher · [ORCID 0009-0006-0581-6828](https://orcid.org/0009-0006-0581-6828) · Preprint, December 2026

[Preprint PDF](paper.pdf) · [LaTeX](paper.tex) · [Japanese reading guide](GUIDE-ja.md) · [Prior work](PRIOR.md)

Which intervals must be kept to preserve every optimum, including ties? The answer depends on the noise, the allowed windows and the number of pieces. A bound on support size alone does not construct the graph.

**Research status.** AI systems did most of the proof development, testing and writing. Independent human verification is pending. This work has not received human peer review. Priority remains unresolved. [Contributions and review](AI.md)

[Code: MIT](LICENSE) · [Paper and documentation: CC BY 4.0](LICENSE-docs) · [License scope](LICENSING.md)

## Abstract

We study the union of intervals used by exact least-squares segmentations and the cost of constructing a graph containing that union. We consider polynomials of fixed degree at most $g$ on a uniform grid with equal weights and independent standardized strictly sub-Gaussian noise, with variance and proxy variance both one. The signal has at most $K$ changes of polynomial, and $L=\lceil\log_2(2n)\rceil$. Given $0\le G\le A\sigma^2L$ for fixed $A$, we construct a common graph for all prefixes and for partitions with at least three pieces on arbitrary windows. It preserves every optimum whose pieces each have split gain at most $G$, including all ties, with expected size and construction time $\widetilde O_{g,A}((K+1)n)$. A reference partition certifies the gain condition for sufficiently many fitted pieces. For constant regression the gain restriction can be omitted. With no signal changes, an unrestricted graph covers all prefix counts and penalties and all window optima having at least three pieces. Under the same noise bound, the expected actual prefix support over all counts and ties is $\widetilde O_{g,\mathcal L}((K+1)n)$ for non-atomic coordinates or identically distributed coordinates, where the constant in the atomic case may depend on the common law $\mathcal L$. Under independent Gaussian noise we solve all prefix two-piece problems and give a separate branch-and-bound screening procedure that uses perturbed terminal scores to approximate the optimal scores while retaining all exact maximizers. Together with the reference certificate this gives a common prefix construction for all counts and penalties when $K\le2$. With $K=0$ and Gaussian noise, the expected support sizes over all windows for fixed-count and penalty-selected two-piece optima are $\widetilde\Theta_g(n^2)$ and $\widetilde\Theta_g(n^{3/2})$, respectively. For every $g\ge1$, a four-change signal with Gaussian noise gives quadratic support with high probability even for three fitted pieces.

## Reading the claims

Counting intervals used by optimal fits and finding those intervals have different costs. The hypotheses on gains, noise, windows and ties vary by result.

check.py uses exact arithmetic for a two-piece example with a unique best cut and a local moment test. No probability bound or complete graph construction is certified. The additional rounding.py evaluates the loss scale for the coarser Gaussian grid at five sizes using compressed run sums and decimal arithmetic.

## Reproduction

Use a clean copy. Check the distributed files before rebuilding the PDF. Use Python 3.12 with assertions enabled and its standard library. A command-line replay is provided.

```sh
python3 -IB -X utf8 verify.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
```

The tests compare the recorded output with a fresh run, allowing differences in line endings. The PDF was built with pdfTeX and TeX Live 2023. Fonts and timestamps can change PDF hashes. The checksums identify the supplied version.

## Related manuscripts

These three alphaXiv preprints by Yuki Fujita (2026) study related approximation problems. Here the goal is to preserve every exact optimum in the specified family, including ties.

- [Principal angles of interval designs for predetermined queries and causal segmentation](https://www.alphaxiv.org/abs/2612.interval-regression-angles) ([DOI 10.83249/srtn-5s76](https://doi.org/10.83249/srtn-5s76), [code](https://github.com/Fuji123-INIAD/interval-regression-angles)). Predetermined scalar queries approximate interval costs. A separate causal algorithm handles incoming observations. Approximating costs alone need not preserve every tied optimum.
- [Causal Approximation for Convex Quadratic Interval Losses](https://www.alphaxiv.org/abs/2612.causal-quadratic-segmentation) ([DOI 10.83249/dtme-3366](https://doi.org/10.83249/dtme-3366), [code](https://github.com/Fuji123-INIAD/causal-quadratic-segmentation)). A causal algorithm chooses a feasible approximate parent at each prefix for convex quadratic losses. The common graph here can retain multiple optimal parents.
- [Offline Approximation for Penalized Piecewise Regression via Exact Geometric Search](https://www.alphaxiv.org/abs/2612.offline-regression-transfer) ([DOI 10.83249/m6j9-zs65](https://doi.org/10.83249/m6j9-zs65), [code](https://github.com/Fuji123-INIAD/offline-regression-transfer)). Static geometric searches on the full sequence yield relative approximations. The expected graph bounds here depend on the signal and noise assumptions.

[Exact Subquadratic Algorithms for Penalized Univariate Piecewise Polynomial Regression](https://github.com/Fuji123-INIAD/interval-regression-angles/blob/main/related/exact/README.md) is a companion manuscript without a separate DOI. Its geometric search computes exact fits for arbitrary observations. The present paper studies which intervals can be shared across solutions.

## Citation and reuse

Please use [CITATION.cff](CITATION.cff) or [BibTeX](CITATION.bib). Cite the commit for a specific snapshot. [SHA-256 manifest](SHA256SUMS) · [MIT for code](LICENSE) · [CC BY 4.0 for the manuscript and documentation](LICENSE-docs) · [Scope](LICENSING.md).
