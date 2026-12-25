# Prior work and scope

This note summarizes the comparisons supported by *Common Precomputation for Exact Noisy Piecewise Polynomial Segmentation*. The central question is how many distinct intervals occur in optimal partitions across a family of problems, and how efficiently a graph containing all those intervals can be constructed. The family may include multiple penalties, prescribed piece counts, prefixes and windows. Tied optima count toward the required support.

## Closest overlaps

**Split gains and valid partitions.** [Exact multiple change-point detection via smallest valid partitioning](https://arxiv.org/abs/2602.04322) uses the maximum improvement obtained by splitting an interval and the necessary bound on that improvement in a penalized optimum. This is a direct overlap. Smallest valid partitioning gives priority to minimizing the number of valid intervals and then to fit. The present paper retains the original least-squares objectives. It develops a reference-partition argument to certify split gains for prescribed counts and uses local tests to bound the size and construction time of a shared graph.

**Convex hulls and one change.** [Fast online changepoint detection via functional pruning CUSUM statistics](https://arxiv.org/abs/2110.08205) provides the FOCuS setting for a particularly close comparison. Under the homogeneous expected hull-count premise stated in “Comparison with previous work,” restricting cumulative-sum hulls to constant-signal portions gives an expected vertex count of order


$$
(K+1)\log\frac{2n}{K+1}
$$


per prefix for continuous iid increments. Convexity of the two-piece score permits maximization at a hull vertex. The resulting all-prefix calculation already covers the constant-mean Gaussian special case of the paper’s search result.

The [multivariate convex hull analysis](https://doi.org/10.1093/jrsssb/qkaf046) cited in the paper gives an expected $O(\log^p n)$ vertex bound under continuous iid component assumptions, with additional assumptions for construction. For polynomial regression, the components of $(y_t,ty_t,\ldots,t^gy_t)$ share the same observation and depend on the design coordinate. The cited hypotheses therefore do not follow directly.

## Related algorithms and probability estimates

[Optimal detection of changepoints with a linear computational cost](https://arxiv.org/abs/1101.1438) establishes the PELT pruning framework. The least-squares costs here satisfy its superadditive cost inequality. The expected linear-time result discussed in the paper involves assumptions on segment lengths, parameters, moments and improvement relative to the penalty. The present analysis fixes a deterministic signal and makes resource bounds depend explicitly on its number of changes.

[Efficient penalty search for multiple changepoint problems](https://arxiv.org/abs/1412.3617) describes CROPS, which solves problems along a penalty range. A shared candidate graph still requires subsequent optimization and does not enumerate the penalty path.

[Survival probabilities of weighted random walks](https://alea.impa.br/articles/v8/08-13.pdf) studies prescribed growing weights. The survival estimate needed here allows one polynomial to be chosen after observing the increments, with a boundary depending on its coefficients. The construction also invokes the fixed-dimensional algorithm in Megiddo’s [*Linear programming in linear time when the dimension is fixed*](https://doi.org/10.1145/2422.322418), *Journal of the ACM* 31 (1984), 114–127.

## Remaining claims and limitations

Under the paper’s strictly sub-Gaussian assumptions, the main construction gives expected size and time $\widetilde O_{g,A}((K+1)n)$ for the specified gain-restricted family. The paper separately claims bounds on actual prefix support, Gaussian two-piece search, and different support exponents for fixed-count and penalty-selected window problems.

“Scope and remaining questions” identifies a gap between counting optimal edges and constructing them efficiently for every count. Even the Gaussian case $K=3,\ k=3$ remains outside the stated all-count construction. Arbitrary designs, unequal weights and general nonidentically distributed atomic noise require further arguments.

The complexity model uses exact real arithmetic. The support lower bounds concern graphs containing optimal edges and do not establish running-time lower bounds for every optimization algorithm. The supplied finite checks cannot certify the general proofs.
