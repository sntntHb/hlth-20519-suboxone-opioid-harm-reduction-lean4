# HLTH-20519: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20519: Suboxone, Opioid Overdose Mortality Reduction, and Low-Barrier MOUD Access

[![Verify Lean 4](https://github.com/sntntHb/hlth-20519-suboxone-opioid-harm-reduction-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20519-suboxone-opioid-harm-reduction-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25498492.svg)](https://doi.org/10.5281/zenodo.25498492)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20519** (Tyler J. Sivils, Hannah M. Lyell, Kevin Wang, and Jaime A. Chu, *"Suboxone: History, controversy, and open questions"*, *Frontiers in Psychiatry*, 2022, `doi:10.3389/fpsyt.2022.1046648`).

## Verification
```bash
lean -o SuboxoneOpioidHarmReductionResolution.olean SuboxoneOpioidHarmReductionResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25498492`](https://doi.org/10.5281/zenodo.25498492)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25498491`](https://doi.org/10.5281/zenodo.25498491)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
