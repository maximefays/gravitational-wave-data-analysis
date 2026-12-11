---
id: "BURST-VETO-001"
title: "Comparing null energy with its detector-diagonal contribution"
domain: "burst-searches"
status: "pilot"
summary: "Measure cancellation of a coincident transient against a baseline retaining its individual detector powers."
aliases: ["incoherent energy","glitch consistency","null-to-incoherent ratio","X-Pipeline"]
prerequisites: ["NET-NULL-001"]
related_concepts: ["STAT-TRIALS-001","NET-RANK-001"]
sources: ["PAPER-CHATTERJI-2006"]
verification: {"source_checked":true,"derivation_checked":true,"numerical_tested":true,"real_data_tested":false}
---

# Comparing null energy with its detector-diagonal contribution

With independent-site whitening and a fixed hypothesis let \(Q=I-P,\ J=\mathrm{diag}(Q_{11},\ldots,Q_{DD}),\ B=Q-J\). Use \(E_n=x^HQx,\ E_i=x^HJx,\ \Delta=E_n-E_i=2\mathrm{Re}\sum_{a<b} x_a^*Q_{ab}x_b\). Sum each energy over the specified bins before taking a ratio. \(E_i\) is a weighted power measured on the **same event**; it preserves single-site powers as the cross terms are removed. A consistent transient can have \(E_n\ll E_i\). For mutually independent zero-mean site transients and noise, the ensemble mean of \(\Delta\) is zero. A deterministic phase-aligned glitch can also have \(\Delta<0\).

For proper complex white Gaussian noise, \(x=\mu+z\) and any Hermitian \(H\), diagonalization gives \(E[x^HHx]=\mathrm{tr}(H)+\mu^HH\mu\) and \(\mathrm{Var}(x^HHx)=\mathrm{tr}(H^2)+2\|H\mu\|^2\). Use \(H=B\) for the difference; treating \(E_n,E_i\) as independent loses their covariance. These formulas follow by summing independent rotated \(|z_j+\mu_j|^2\) variables. The ratio \(E_n/E_i\) is itself a random ratio of dependent quadratic forms. Mask zero denominators (including full row rank), and replicate any minimum-over-sky and event selection in the background.

**Coordinate dependence.** For \(F=(1,1)^T,\ C=I\) the matched event \(x=(1,1)^T\) has \(E_n=0,\ E_i=1\). If the whitened basis is rotated to signal and null coordinates, then \(Q'\) is diagonal and \(E_i'=E_n'=0\). Therefore the diagonal baseline has a physical detector interpretation only after a basis convention is specified. Dense Cholesky whitening can mix sites and even its coordinate ordering matters. IMPL-NET-001 restricts this veto to diagonal input covariance. Null power itself remains well-defined for dense \(C\).

**Provenance and audit.** II.D (26)–(32), p. 6, supplies both energies; (39)–(44), pp. 7–8 give source moment expressions. Eq. (44)'s printed signal-dependent index differs from the expansion of \(\|B\mu\|^2\). For a rank-one aligned pair, \(B_{12}=B_{21}=-1/2,\ \mu=(3,0)^T\) gives \(\mathrm{Var}(\Delta)=5\); the printed contraction gives \(0.5\). VAL-NET-001 measures \(5.039\pm0.035\) (Monte Carlo standard error). Both PDF editions show the same index. Independent review REVIEW-CHATTERJI-44 using the three-site null projector with every entry equal to 1/3 and a matched mean (1, −1, 0) yields 10/9, while the printed expression yields −2/9. External expert adjudication remains open. Fig. 9 in the paper measures conditional injection classification; its reported efficiencies must not be used as background event rates. [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)

## Analysis workflows

- [Select observing time, characterize glitches and validate data-quality cuts](methodology/DETECTOR-SEGMENTS.md)
