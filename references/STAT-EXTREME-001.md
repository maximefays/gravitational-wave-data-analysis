---
id: STAT-EXTREME-001
title: Extreme values and level crossings in a searched statistic
domain: statistical-detection
status: literature-synthesis
summary: Estimate which assumptions connect a finite search maximum, fitted block
  maxima and an excursion of a smooth random field.
aliases:
- extreme-value theory
- Gumbel
- Fréchet
- Weibull
- random field theory
- look-elsewhere effect
- rare-event calibration
- Davies bound
- upcrossings
- distromax
prerequisites:
- STAT-TRIALS-001
related_concepts:
- STAT-FDR-001
- CW-FSTAT-001
- BURST-TRACK-001
- STAT-EXTINDEX-001
- STAT-GAPS-001
- STAT-POT-001
sources:
- PAPER-GROSS-VITELLS-2010
- PAPER-TENORIO-2022
- PAPER-VITELLS-GROSS-2011
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Extreme values and level crossings in a searched statistic

**Block maxima.** With iid scalar statistics having CDF \(F\), \(P(M_n\le x)=F(x)^n\). For unit exponential scores \(P(M_n-\log n\le z)=(1-e^{-z}/n)^n\to e^{-e^{-z}}\) for fixed \(z\). This derives the dimensionless Gumbel limit in a fixed example. More generally a nondegenerate affine-normalized iid maximum has a generalized extreme-value limit when the parent lies in its domain of attraction. The CDF is \(\exp[-(1+\xi z)^{-1/\xi}]\) on \(1+\xi z>0\); the continuous \(\xi=0\) limit is Gumbel. Positive \(\xi\) describes a heavy upper tail and negative \(\xi\) a finite upper endpoint. A bounded statistic or a heavy-tailed likelihood score requires its own tail analysis. Dependence and nonstationarity require further assumptions.

With \(B\) independent, identically distributed block maxima of Gumbel location \(\mu\) and scale \(\sigma>0\), raising the CDF to the \(B\)-th power shifts location to \(\mu+\sigma\log B\) and preserves scale, exactly. For a finite template bank, fitting a Gumbel to batch maxima is an approximation. Batch size must be large enough for a useful tail limit, and enough comparable blocks must remain to estimate both parameters. If all \(B\) maxima duplicate the same random variable the location shift is zero. One loud signal can populate many blocks through nearby templates. Masking after viewing the loudest samples introduces its own selection. These conditions matter when transferring distromax from continuous-wave searches to a burst clustering pipeline. [Tenorio et al., v3, §IV Eqs. (23)–(28), §V and Apps. A–B](https://arxiv.org/abs/2111.12032v3)

**Smooth one-dimensional scans.** Let \(q(\theta)\) be a continuous noise-only field with regular level crossings on a fixed interval. If it exceeds \(c\), either the left endpoint exceeds \(c\) or at least one upcrossing occurs. Thus
\[
 P(\sup q>c)\le P(q(\theta_L)>c)+E[N_c].
\]
Under the differentiability and chi-square-process conditions of Davies used by Gross and Vitells, with \(s\) fixed local degrees of freedom,
\(E[N_c]=E[N_{c_0}]\,(c/c_0)^{(s-1)/2}\exp[-(c-c_0)/2]\).
The crossing bound is elementary; this specific extrapolation factor needs the field model. The isolated-excursion approximation at a high level adds an asymptotic assumption. Estimate the mean at resolvable \(c_0>0\) from independent null fields and quantify its sampling uncertainty across fields. A discrete grid can miss crossings. A multidimensional sky map has excursion topology and boundaries of different dimension; a single interval formula cannot calibrate it. A rank-changing projection or a clustered path maximum can also be nonsmooth. [Gross & Vitells, v3, §2 Eqs. (1)–(3)](https://arxiv.org/abs/1005.1891v3)

**A two-dimensional excursion.** For a smooth field on search region \(M\), form \(A_u=\{\theta:q(\theta)>u\}\). On a sufficiently resolved two-dimensional mesh its Euler characteristic is vertices minus edges plus faces. In a planar region this counts connected components minus holes. For a smooth chi-square field of one degree of freedom on a two-dimensional domain of Euler characteristic one, the source gives \(E[\chi(A_u)]=P(\chi_1^2>u)+e^{-u/2}(N_1+\sqrt{u}N_2)\). The geometry-dependent coefficients include boundaries and the field's correlations. More generally the leading local term is multiplied by \(\chi(M)\). Calibrate coefficients from average topology at multiple levels under the modeled null. At a high threshold where excursions are isolated contractible peaks, the expected characteristic approximates the probability that any peak survives. In a region admitting two exactly duplicated sky solutions, a single realization can generate two components with probability of the same order as detecting either; the heuristic then needs examination even far in the tail. The IceCube simulation is a concrete astronomical application. Transfer to mirror-degenerate GW skies remains conditional. [Vitells & Gross, v1, §§3–4 Eqs. (4)–(9)](https://arxiv.org/abs/1105.4355v1)

**Rare tails.** For \(m\) independent full noise experiments and zero exceedances of a fixed observed threshold, inversion of \((1-p)^m=0.05\) gives one-sided 95% upper limit \(1-0.05^{1/m}\). Counts from reused slides or correlated templates require a dependence model. Under exchangeability of the observed trial and \(m\) simulated nulls, the rank p-value \((1+\#\{M_i\ge M_{\rm obs}\})/(m+1)\) is valid (conservative for ties). A tail extrapolation can quote smaller values, contingent on its parametric model. Record the event counting rule separately to convert tail probabilities into rates. The limiting example, duplicate-block and finite-background calculations are independent checks. No new empirical background has been measured.

## A block maximum with clusters of exceedances

For iid latent amplitudes Z₀,…,Zₙ and Xᵢ=max(Zᵢ₋₁,Zᵢ), an n-trial no-crossing event has probability F_Z(u)^(n+1). The individual score CDF is F_Z(u)². Choosing a sequence uₙ with n[1−F_Z(uₙ)²]→τ gives a limiting no-crossing probability exp(−τ/2). The factor one half arises because each exceptional latent sample contributes to two adjacent scores. It is an asymptotic property of the specified process, independent of how many physical detectors produced a score. If a week's background consists of two epochs with different tails, neither the marginal quantile nor the cluster factor is necessarily common. STAT-POT-001 treats the marginal threshold tail, STAT-GAPS-001 the cluster separation, and STAT-EXTINDEX-001 the maximum limit. The earlier finite-sample and smooth-field arguments retain their original scope.

## Analysis workflows

- [Calibrating zero-lag candidates with time-shifted backgrounds](methodology/SIGNIFICANCE-SLIDES.md)
