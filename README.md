# HLTH-20519: Pure Lean 4 Formal Resolution of HLTH-20519: Suboxone, Opioid Overdose Mortality Reduction, and Low-Barrier MOUD Access

[![Verify Lean 4](https://github.com/sntntHb/hlth-20519-suboxone-opioid-harm-reduction-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20519-suboxone-opioid-harm-reduction-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25498492.svg)](https://doi.org/10.5281/zenodo.25498492)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20519** (Tyler J. Sivils, Hannah M. Lyell, Kevin Wang, and Jaime A. Chu, *"Suboxone: History, controversy, and open questions"*, *Frontiers in Psychiatry*, 2022, `doi:10.3389/fpsyt.2022.1046648`).

## Verification
```bash
lean -o SuboxoneOpioidHarmReductionResolution.olean SuboxoneOpioidHarmReductionResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25498492`](https://doi.org/10.5281/zenodo.25498492)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25498491`](https://doi.org/10.5281/zenodo.25498491)
