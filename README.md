# Beyond IID Accuracy: crystal-property prediction evidence data

Companion data and analysis code for **Beyond IID Accuracy: A Critical Assessment of Generalization, Reliability, and Evidence-Aligned Evaluation in Crystal Property Prediction**, by Zeming Wang and Mingyang Wang.

## Contents

| Data | Description |
|---|---|
| S1–S2 | Evidence matrix for 494 studies; field definitions and coding rules |
| S3–S7 | Screening of 95 studies, eight regression-error studies, two classification/ranking studies, 42 numeric observations, and ten-study overview |
| S8–S10 | Study-level intervention coding, implementation evidence, and intervention frequencies |
| S11–S13 | Within-study OOD contrasts, shift–reliability intersections, and 12 source-level reliability records |

The CSV files are in `data/`. `si_index` is the shared study identifier. The eight database search expressions are in `queries/`. Original articles are identified by DOI or publication URL, and are not redistributed.

## Reproduce the checks

Python 3; no external dependencies. Run from the repository root:

```bash
python scripts/check_evidence_rows.py
python scripts/check_supplementary_counts_R468.py
python scripts/rebuild_s10_from_s8.py
```

The first two scripts validate selected data counts and intervention/contrast aggregates. The last reconstructs Data S10 from the 494 study-level assignments in Data S8 and overwrites that CSV.
