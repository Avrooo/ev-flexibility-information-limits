# Information Limits for Paired Electric Vehicle Charging Commitments

Reproducibility materials accompanying the manuscript by Sakib Shahrear Avro, University of Texas at El Paso.

## Contents

- `research/theorem.md`: statements, assumptions, proofs and consequences of the information-rank characterization.
- `research/rank27.py`: exact rank verification for 35 configurations.
- `research/codec27.py` and supporting modules: aggregate-only lossless reporting and matched baseline experiments.
- `research/fresh.csv`: derived held-out JPL session profiles.
- `research/fresh27.csv`: per-group results underlying Table I.
- `research/fresh/`: acquisition manifests and optional upstream preprocessing.
- `figures/`: generation script and vector figures.
- `research/README.md`: detailed methods, scope, and limitations.

## Reproduce the reported results

Python 3.12 is recommended. From the repository root:

```sh
python -m pip install -r research/requirements.txt
python reproduce.py
```

This checks the Fig. 1 example, the 35 saved rank results, and all five Table I entries. To rerun the held-out compression benchmark (98 groups, 715 answers per group) from the included profiles:

```sh
python reproduce.py --benchmark
```

To recompute the exact rank checks and closed-form counts as well:

```sh
python reproduce.py --rank
```

The full rank computation can take several minutes. The script uses a temporary directory for recomputations and compares with the archived outputs; it never overwrites the saved results. To regenerate the figures, enter the figures directory and run `python draw.py`.

## Data provenance and limitations

The source is [ACN-Data](https://ev.caltech.edu/dataset), with time series obtained from the [ACN-Data-Static snapshot](https://github.com/tongxin-li/ACN-Data-Static). The included CSV files contain integer derived energy budgets and experimental results, not the original high-frequency charging logs. Session groups are constructed by aligning records at plug-in time, with disjoint sessions at each tested size and reuse across sizes. Recorded pilot current times voltage is a proxy for available charging power. These are offline synthetic fleet tests. See the detailed research note before reusing the data.

Lee, Z. J., Li, T., and Low, S. H., “ACN-Data: Analysis and Applications of an Open EV Charging Dataset,” ACM e-Energy 2019. [DOI](https://doi.org/10.1145/3307772.3328313).

The numerical information bound assumes positive known rate shapes, divisible charging and the stated scalar-linear measurement model. Lossless reconstruction applies to the integer reports. It is distinct from a guarantee of lower operating costs, formal privacy or universal communication superiority.

## Citation and status

The accompanying manuscript is under preparation for submission. Cite the repository archive and paper separately once persistent identifiers are available. No DOI has been assigned to this package here. See `CITATION.cff` for provisional metadata. The manuscript PDF and LaTeX text are kept separate from this code package so that the author can decide whether to release a preprint.

The repository contains no new software or data license grant. Respect the upstream data terms and attribution requirements. The author should select the intended license before public release.
