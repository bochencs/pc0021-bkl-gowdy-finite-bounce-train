# Research and Verification Trajectory (`PC-21`)

- **Date (UTC):** 2026-12-17
- **Model:** GPT-6 series (xhigh)

## Workflow Summary

1. **Problem scoping and literature check.** Reviewed `PC-21` and primary literature on vacuum Gowdy and BKL singularities, including Berger–Garfinkle (arXiv:gr-qc/9710102), Ringström (arXiv:gr-qc/0006035, arXiv:gr-qc/0204044, arXiv:gr-qc/0303051, Ann. Math. 170, 2009), Rendall–Weaver (arXiv:gr-qc/0103102), Garfinkle–Weaver (arXiv:gr-qc/0303017), Lim (arXiv:0710.0628), Lim–Andersson–Garfinkle–Pretorius (arXiv:0904.1546), Fournodavlos–Luk (arXiv:2003.13591), Fournodavlos–Rodnianski–Speck (arXiv:2012.05888), and Li (arXiv:2408.12427v1).
2. **Proof construction.** Reduced the 4D vacuum Gowdy Cauchy problem to first-order characteristic/constraint variables, proved uniform $O(e^{-cL})$ two-wall scattering and differentiated $C^1$ PDE shadowing over any fixed finite number $n \ge 1$ of alternating curvature/frame transitions on relatively open constrained data sets, established the infinite-time AVTD tail via rescaled periodic $H^2$/$H^1$ estimates, and verified the exact BKL Kasner reflection law and Kretschmann blow-up.
3. **Independent verification.** Audited Sections 1–6 line by line (including independent 4D Ricci contraction and multi-bounce numerical PDE stress tests with negative controls) and verified all symbolic identities via `verify_pc0021.py` (4/4 groups passing).
