# Exact Peak Preservation under Boolean Copy-and-Pin Lifts and a Sharp Six-Vertex Threshold for Pure-Product Forests

**Jonathan H. Berger — 1 January 2027**

This is a human-directed, AI-generated research preprint and its reproducibility supplement. Jonathan H. Berger initiated, promoted and directed the project. OpenAI's ChatGPT performed the substantive literature research, mathematical exploration and proof development, computational experiment design, coding and execution, and manuscript writing and revision. No independent human mathematical verification or formal journal acceptance is claimed. The full contribution and AI-use disclosure appears in the manuscript. Read the [PDF](manuscript/manuscript.pdf) or [LaTeX source](manuscript/manuscript.tex).

The invariant is a static minimax over exact Boolean relation representations at coordinate projections. It is not an elimination algorithm: every unsatisfiable system has intrinsic peak 1. Copy-and-pin lifts cannot reduce intrinsic ANF cost.

## Main results

- Deterministic copy-and-pin lifts satisfy the exact optimal-peak identity `P*(C(S)) = max(P*(S), mu(C(S)))`.
- Pure-product input lifts have support in disjoint four-cycles or six-vertex paths and preserve the invariant subject to the initial lift cost.
- Six vertices is the sharp universal forest component bound for **parsimonious coordinate-projection extensions without linear terms**. With linear terms permitted, a direct matching construction gives the sharp two-vertex bound.
- Contraction-monotone representation costs obey the same identity, but cheap equality encoding is a separate requirement; DNF can incur exponential inflation.

These statements do not imply a separation of P and NP, efficient intrinsic minimization, general decision hardness, or impossibility of non-parsimonious P4/P5 reductions.

## Reproduce

Recommended: Python 3.12 (standard library), GCC or compatible C++17 compiler, Bash. Run from the repository root:

```bash
bash run_checks.sh
```

To run the enumeration and mathematical assertions **without any expected-count file**:

```bash
bash run_checks.sh --enumerate-only
```

Enumeration programs do not read expected counts. The standalone comparison command, run **after** enumeration when the manifest is available, is:

```bash
python3 code/check_logs.py results/local
```

All verification scripts use assertions; run Python without `-O`. Raw execution logs are saved in `results/local/`. The included `results/recorded/` logs were recorded in a run with the count manifest absent. See [reproducibility details](docs/REPRODUCIBILITY.md).

## Contents

| Path | Purpose |
|---|---|
| `manuscript/manuscript.pdf` | Manuscript |
| `manuscript/manuscript.tex` | Editable LaTeX source |
| `code/independent_audit.py` | Exact small-relation ANF cost and minimax; forest enumeration |
| `code/pure_product_peak_transfer.py` | Deterministic cycle/path lift and truth-table checks |
| `code/product_feature_observability.cpp` | Edge-product fiber enumeration |
| `code/referee_checks.py` | Independent cost oracle, injectivity and one-hot checks |
| `code/linear_baseline.py` | Matching-support baseline; pure-lift preprocessing and size regressions |
| `code/check_logs.py` | Post-execution count comparison |
| `SOURCE_LISTING.txt` | Complete executable source listing, including orchestration |
| `results/expected_counts.json` | Recorded count manifest (not imported by enumerators) |
| `results/recorded/` | Raw logs and execution environment |
| `docs/PRIOR_ART.md` | Related literature and scope of comparison |
| `.github/workflows/verify.yml` | GitHub verification workflow |
| `SHA256SUMS` | File integrity manifest |

Build the manuscript with a standard TeX Live installation:

```bash
cd manuscript
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```

The underlying proofs do not require finite enumeration. The tests are small-instance checks, not independent certification by an external referee. The manuscript's LaTeX source and PDF are included. A permanent archival repository identifier will be added upon actual deposit. Citation metadata is supplied in `CITATION.cff`. See the scoped licensing information below.

## Licensing

- **Software:** MIT, as set out in [LICENSE-CODE.txt](LICENSE-CODE.txt), applies to the original verification programs under `code/`, the reproduction script `run_checks.sh`, the automation workflow under `.github/workflows/`, and the reproduced program text inside `SOURCE_LISTING.txt`. Rights are licensed only to the extent held by the author.
- **Manuscript and scholarly documentation:** CC BY 4.0, to the extent that the author holds the relevant rights. See [LICENSE-MANUSCRIPT.md](LICENSE-MANUSCRIPT.md). This license applies to the preprint and its original documentation, not to any future journal-published version.
- Third-party references and any rights outside the author's authority are excluded. No blanket repository-wide license is asserted.

Release notes and archival workflow: [v1.0.0 notes](RELEASE_NOTES.md) and [archiving guide](docs/ARCHIVAL_RELEASE.md).
