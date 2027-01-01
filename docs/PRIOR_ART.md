# Prior-art comparison and literature screening

These references are included in the manuscript with DOI links. The comparison identifies neighboring established work; it does not claim comprehensive priority clearance. Bibliographic data were checked against publisher or author-hosted records where available.

| Reference | Established topic | Comparison with the manuscript |
|---|---|---|
| R. Dechter, *Bucket elimination: A unifying framework for reasoning*, AI 113 (1999), 41–85. [DOI](https://doi.org/10.1016/S0004-3702(99)00059-4) | Elimination procedures and induced width | Our peak minimizes over every exact representation of each semantic projection, not a specified bucket representation or algorithm. |
| S. Gao, A. Platzer, E. M. Clarke, *Quantifier elimination over finite fields with Gröbner bases*, CAI 2011, 140–157. [DOI](https://doi.org/10.1007/978-3-642-21493-6_9) | Finite-field elimination ideals and quantifier elimination | Exact coordinate projection is standard. The claimed result here is the optimal peak identity under copy/pin contraction. |
| M. Brickenstein, A. Dreyer, *PolyBoRi: A framework for Gröbner-basis computations with Boolean polynomials*, JSC 44 (2009), 1326–1345. [DOI](https://doi.org/10.1016/j.jsc.2008.02.017) | Boolean rings and compact data structures | Expanded monomial-occurrence cost is not a ZDD node count or the size of a selected Gröbner basis. |
| A. Darwiche, P. Marquis, *A knowledge compilation map*, JAIR 17 (2002), 229–264. [DOI](https://doi.org/10.1613/jair.989) | Representation succinctness and supported transformations | Separates representation-language operations from succinctness, relevant to contraction and the DNF inflation example. |
| C. A. Tovey, *A simplified NP-complete satisfiability problem*, DAM 8 (1984), 85–89. [DOI](https://doi.org/10.1016/0166-218X(84)90081-7) | Bounded-occurrence SAT | Variable splitting and enforcing equality are classical. The specific compiler and exact semantic peak are the focus, not variable splitting itself. |
| V. Lagerkvist, *Weak bases of Boolean co-clones*, IPL 114 (2014), 462–468. [DOI](https://doi.org/10.1016/j.ipl.2014.03.011) | Fine-grained Boolean constraint expressibility | Investigate potential algebraic characterizations equivalent to the support-graph obstruction. |
| V. Lagerkvist, G. Nordh, *On the strength of uniqueness quantification in primitive positive formulas*, MFCS 2019, art. 36. [DOI](https://doi.org/10.4230/LIPIcs.MFCS.2019.36) | Unique extension in pp definitions | Particularly relevant to parsimonious projection. The paper at hand restricts the raw monomial graph, not the co-clone of a fixed constraint language. |
| P. Gopalan, P. G. Kolaitis, E. Maneva, C. H. Papadimitriou, *The connectivity of Boolean satisfiability: Computational and structural dichotomies*, SICOMP 38 (2009), 2330–2355. [DOI](https://doi.org/10.1137/07070440X) | Hamming adjacency and structural properties of solution graphs | Our particular fiber and leaf-neighbor vertex-cover characterization is a restricted pure-product statement, not a general connectivity dichotomy. |

## Novelty claims to test

1. The exact maximum of the base optimal peak and the initial lift cost, for the semantic cost model and general copy-and-pin lifts.
2. Combining that identity with a pure pair-product compiler on C4 and P6 support, including bounded occurrence.
3. The leaf-neighbor affine obstruction and sharp six-vertex threshold for universal parsimonious coordinate-projection extensions, including arbitrary deterministic auxiliaries.
4. Explicit distinction between contraction-monotone semantic costs and equality-conjunction overhead, with DNF inflation for the actual compiler.

The first assertion is elementary after the definitions and may be an instance of a broader standard invariance principle. The direct variable-splitting baseline with linear equalities has matching support (two-vertex bound) and is classical; the six-vertex statement is specific to the pair-product-only feature model. Its value is especially in combination with the explicit compiler and matching obstruction. Do not state a priority claim without a more extensive literature and citation-chain review, especially of unique pp-definability, variable splitting, bounded-occurrence MQ, solution graphs, and exact intermediate representations. The mathematical assertions are independent of whether they are new.

This repository is not an external peer review, journal acceptance, or a priority certification.
