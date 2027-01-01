# Reproducibility and computational scope

The paper's proofs are independent of finite tests. The suite is intended to help a referee detect implementation mistakes, incorrect finite examples, and mismatches between theoretical claims and actual encodings.

## Quick start

From the repository root run:

```bash
bash run_checks.sh
```

The script uses a temporary binary, stores fresh logs in `results/local/`, then (by default) compares key counts to `results/expected_counts.json`. It returns nonzero if any mathematical assertion or comparison fails. The count comparison runs in a distinct process after all enumerations. Use `bash run_checks.sh --enumerate-only` to run with the expected-count file absent; later invoke `python3 code/check_logs.py results/local` for a separate comparison. The recorded run was performed with the manifest physically absent. The environment variables `PYTHON` and `CXX` may select compatible executables. Do not run under Python optimization (`-O` or `PYTHONOPTIMIZE=1`).

The recorded run used Python 3.12 and GCC; CI selects Python 3.12. The random compiler check is seeded, but reproducibility across different interpreter versions is not assumed. The Python exact optimizer is deliberately exponential. It is a small-instance mathematical test, not an algorithmic efficiency claim. No computer-algebra library is needed.

## Individual checks and expected results

| Program | Domain | Expected outcome |
|---|---|---|
| `python3 code/independent_audit.py` | All base relations on 1–3 bits with designated copy patterns, additional selected six-coordinate lifts; all forests of total order 1–5 and finite affine feature sets | 341 exact peak comparisons; 5,280 cut comparisons; 3,408 redundant-deletion checks; 339 forests; 45,898 forest/feature-set pairs; 7,587 no-adjacent-solution cases |
| `python3 code/pure_product_peak_transfer.py` | 38 base inputs, each compiled both ways; small raw truth tables plus larger sampled comparisons; fixed seed 20261231 | 76 systems; 59 complete truth tables and 44,032 assignments; 4,220 retained cuts; 427,662 cut assignment comparisons; 21,360 order prefixes; 3,400 sampled full assignments for larger systems |
| `c++ -O3 -std=c++17 code/product_feature_observability.cpp -o /tmp/tt-observability && /tmp/tt-observability` | Every labelled simple graph on 0–6 vertices and all attainable edge vectors | 33,868 graphs; 1,111,759 fibers; 6,654,297 bit-observability checks; min component sizes 4 in general and 6 in forests |
| `python3 code/referee_checks.py` | All truth relations of order 0–3 with a separate weighted-cover optimizer; injectivity cases on all forests of order 1–5; actual one-hot lifts | 278 exact cost agreements; 10,953 injective-feature systems, 3,366 containing adjacent solutions; one-hot C4/P6 coordinate counts 21/27, term counts 31/37 |
| `python3 code/linear_baseline.py` | All single degree-≤2 canonical equations on 0–3 coordinates plus selected multi-equation cases; matching-support baseline and pure-lift zero-equation regressions | 158 matching systems; 7,731 complete assignment evaluations; 16 pure preprocessing/size cases; 90 coherent assignment checks |

The count of 278 relations is 2+4+16+256: it includes both possible relations on zero coordinates. The 45,898 finite forest cases include empty affine targets, the systems are counted with their specified labelled graph, and not all cases represent distinct solution relations. A forest's edges are allowed support; any particular affine feature system may omit some edges. The mathematical theorem applies with the specified graph whenever the relation is a union of its full fibers.

## Exact intrinsic minimization

The method implements the set-cover characterization (equation (5) in the manuscript). Truth masks encode Boolean functions by integer bit position, where an assignment's integer label determines bit index. An equation's nonzero truth support must lie in the complement of the target relation. Any collection covering that complement gives an exact defining system, and canonical ANF weights follow by a Boolean Möbius transform.

The upper bound is witnessed independently by a complement-indicator equation or a greedy cover completed with the indicator of the remaining uncovered false points. Only equations costing less than the upper bound can participate in a strictly cheaper system. Cover search branches on an uncovered point and subtracts the weight of an equation containing it. The retained-set dynamic program computes the exact minimum of the maximum cost over all elimination orders.

The second implementation uses direct parity on subassignments (instead of the iterative transform) and bottom-up weighted-cover dynamic programming. It is deliberately limited to very small instances.

## Important limits

* The 76 actual compiled systems have semantics and cut checks, not universally computed intrinsic minima. Larger tests use samples; the exact min/peak suite is a distinct set of small synthetic and selected term-block-shaped lifts.
* The graph enumeration verifies all forests of total order up to five, not all arbitrarily large unions of components.
* No finite enumeration establishes the unbounded theorems. The mathematical proofs are the basis for those conclusions.
* All intermediate costs allow arbitrary-degree Boolean polynomials on precisely the retained coordinates; no new intermediate auxiliary variables are introduced.
* The C4/P6 restriction refers to the **actual quadratic monomial graph of the input**, not its factor/primal graph.

## Provenance

`independent_audit.py`, `pure_product_peak_transfer.py` and `product_feature_observability.cpp` are the source programs in the supplied TT-01 research checkpoint. The latter two originated in the earlier Section 29 reproducibility archive. `referee_checks.py`, `check_logs.py` and the orchestration/CI files were added for the manuscript package. The pure lift now fixes scan order, rejects invalid modes and drops zero equations; the new baseline script checks the linear-allowed result and these regressions. Fresh recorded logs were generated with the expected-count JSON absent. The code never imports that JSON in any enumerator. The complete listing is also supplied in SOURCE_LISTING.txt.
