---
id: ML-MIXTURES-001
title: Weak supervision, label priors and changing detector populations
domain: machine-learning
status: analytically-checked
summary: Derive when mixture membership preserves likelihood-ratio ordering and when prior adjustment survives a domain shift.
aliases:
- CWoLa
- weakly supervised learning
- prior shift
- distribution shift
- simulation-to-real transfer
- rare-event classification
- class imbalance
prerequisites:
- ML-TRANSFER-001
related_concepts:
- ML-CFAR-001
sources:
- PAPER-METODIEV-2017
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Weak supervision, label priors and changing detector populations

For a fixed event representation \(x\), suppose samples A and B have densities \(m_j=f_jp_S+(1-f_j)p_N\). The signal and noise densities must each be common across samples. On common support where \(p_N>0\), write \(r=p_S/p_N\). The Bayes-optimal odds for classifying sample membership are proportional to
\[
g(r)=\frac{1+f_A(r-1)}{1+f_B(r-1)},\qquad
g'(r)=\frac{f_A-f_B}{[1+f_B(r-1)]^2}.
\]
Thus a classifier optimized on mixture labels recovers the *ordering* of the pure likelihood ratio when \(f_A>f_B\). Equal fractions eliminate the contrast. Unknown fractions leave the score-to-pure-odds conversion undetermined. At \(r=1\) the local slope is \(f_A-f_B\), so closely spaced fractions suppress weak-signal differences and demand more data. Finite network capacity, finite data and optimization introduce further errors. [Metodiev et al., Sec. 2.3, Theorem 1](https://arxiv.org/abs/1708.02949v3)

**Simulation-to-real transfer.** Training neutron-star and glitch examples with binary cross-entropy and class prior \(\pi_{\rm train}\) estimates \(q/(1-q)=[\pi_{\rm train}/(1-\pi_{\rm train})]r\) in the population limit under correct conditional densities. Under pure prior shift, use target odds in the prefactor. Relative class weighting also modifies this intercept. Under covariate shift with stable \(p(y\mid x)\), an expectation can instead be reweighted by \(p_{\rm target}(x)/p_{\rm train}(x)\) on shared support. Under changed class-conditional shapes neither correction suffices in general. Weight concentration increases sampling variance. Importance weighting cannot recover a missing glitch population.

**Counterexample.** Let A and B have identical astrophysical fractions and source morphologies, but only A contains a calibration line. A classifier can distinguish the mixtures by that line, even at zero signal amplitude. Time slides can likewise change coherent terrestrial noise while changing the signal fraction. Subtracting class priors cannot remove this feature. Condition on detector state, check noise-only score distributions, and reserve independent contiguous detector epochs. The proposed mixture construction for GW data requires a source of distinct fractions with stable conditional subpopulations. In the particle-physics paper the empirical test is quark/gluon tagging. [Metodiev et al., Secs. 3–4](https://arxiv.org/abs/1708.02949v3)

For target prevalence \(\pi\), power \(\epsilon\) and noise crossing probability \(\alpha\) per independent opportunity, precision is \(\pi\epsilon/[\pi\epsilon+(1-\pi)\alpha]\). A balanced validation set measures precision for its chosen prevalence. Event rates additionally require clustering, a search cadence, and livetime. Estimating a pure astrophysical posterior requires a population and a foreground–background rate model. [Burst ranking and population weighting](https://doi.org/10.1103/PhysRevD.104.023014)
