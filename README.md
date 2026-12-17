# Rigorous Separated Finite Bounce Trains in Inhomogeneous 4D Vacuum Gowdy Spacetimes (`PC-21`)

## Summary

This repository contains a self-contained mathematical proof and exact symbolic verification script addressing `PC-21` (*BKL behavior near generic vacuum spacelike singularities*) via a rigorous finite-bounce Cauchy theorem in genuinely inhomogeneous four-dimensional vacuum Gowdy spacetimes.

While alternating curvature-wall ($p \mapsto 2-p$) and frame-rotation ($p \mapsto -p$) transitions terminating in low-velocity AVTD behavior were previously identified heuristically and numerically by Berger–Garfinkle (arXiv:gr-qc/9710102) and Garfinkle–Weaver (arXiv:gr-qc/0303017), and one-bounce regimes were treated rigorously by Li (arXiv:2408.12427v1), the theorem here establishes a **rigorous, uniform, phase-resolved Cauchy evolution theorem** for **any prescribed finite number $n \ge 1$ of separated curvature transitions** (interleaved with $n-1$ frame transitions) on relatively open sets of regular constrained 4D vacuum Gowdy data over an open spatial domain $J \Subset I$ (addressing a localized formulation of Conjecture 1.3 of Li, arXiv:2408.12427v1):

- **Exact separated two-wall scattering and differentiated PDE shadowing (§§1–3a):** For each fixed $n \ge 1$ and sufficiently separated scale parameters, the exact 4D vacuum Gowdy Cauchy evolution shadows the explicit alternating sech/tanh transition profiles on $m = 2n-1$ pointwise cells to $O(e^{-cL})$ in $C^1$ (including exact $L^{-1}$-scale moving transition fronts), without assuming a fresh seed after each bounce.
- **Infinite AVTD tail without exchange of limits (§4):** After the $n$-th curvature transition, periodic $H^2$/$H^1$ energy estimates on rescaled causal cones yield exponential convergence to low-velocity AVTD behavior $V_\infty(x) \in (0, 1)$ uniformly across $J$.
- **Exact BKL Kasner reflection law and curvature blow-up (§5):** At every odd curvature wall, plateau Kasner exponents transform by the exact BKL map $k(2-p) = (k_1+2k_2, -k_2, k_3+2k_2)/(1+2k_2)$; the lapse decays at least as $e^{-3\tau/4}$ (finite proper time to the crushing singularity) and the normalized Kretschmann scalar $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}/(3H)^4 \to 64(1-V_\infty^2)^2/(3+V_\infty^2)^3 > 0$, certifying a genuine spacelike curvature singularity.

## Scope and Honest Limitations

- This is a partial result on `PC-21`; it assumes $T^2$ Gowdy symmetry, scale-separated initial data (with scale depending on the fixed finite bounce count $n$), and nonvanishing initial seeds on $J$, and terminates in final AVTD behavior.
- It does not prove infinitely many bounces, handle spike zeros, or resolve generic nonsymmetric 4D vacuum BKL dynamics.

## Files

- `PROOF.md`: Complete mathematical proof (Sections 1–6).
- `verify_pc0021.py`: Standalone SymPy verification script checking all 16 full 4D Ricci-flat equations, constraint propagation, orthonormal coframe and expansion endomorphism, spatial scalar curvature, Hamiltonian constraint, two-wall flow and Kasner reflection maps, and exact local unpolarized solution (4/4 test groups).
- `AI_TRAJECTORY.md`: Concise research workflow and verification summary.
- `LICENSE`: Apache-2.0 license.
- `SHA256SUMS.txt`: SHA-256 checksums of repository files.

## Reproduction

```bash
python3 verify_pc0021.py
shasum -a 256 -c SHA256SUMS.txt
```
