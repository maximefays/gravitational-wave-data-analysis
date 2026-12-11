---
id: "INFO-VANTREES-001"
title: "Prior-averaged information bounds for biased estimators"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Bound a population-averaged squared reconstruction error using prior and data information and track the boundary term that makes the inequality work."
aliases: ["van Trees inequality", "Bayesian Cramér–Rao bound", "Bayes risk", "prior Fisher information"]
prerequisites: ["INFO-DQM-001"]
related_concepts: ["PE-FISHER-001", "INFO-LECAM-001"]
sources: ["PAPER-GASSIAT-2024"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Prior-averaged information bounds for biased estimators

For a real parameter \(\theta\) drawn from a smooth proper density \(\pi\), data likelihood \(p_\theta(x)\), and target \(g(\theta)\), define the joint score \(V=\partial_\theta\log[\pi(\theta)p_\theta(X)]\). Under differentiability, integrability and vanishing boundary terms, integration by parts gives \(E[(\widehat g-g)V]=E[g']\). The conditional score mean is zero; hence \(E[V^2]=E_\pi[I_X(\theta)]+I_\pi\), where \(I_\pi=\int (\partial_\theta\log\pi)^2\pi\). Cauchy–Schwarz yields
\[
 E[(\widehat g-g)^2]\ge\frac{(E_\pi g')^2}{E_\pi I_X+I_\pi}.
\]
Here the expectation is over the parameter and the measurements. The estimator may be biased for every fixed parameter. A prior density that is constant right up to a finite endpoint can give a nonzero boundary contribution; setting its interior derivative to zero and ignoring endpoints can give a false lower bound. The source provides weaker assumptions formulated using differentiability in quadratic mean. [Gassiat & Stoltz, v1, §2, Theorem 4, and §3 for vector parameters](https://arxiv.org/abs/2402.06431v1)

Take \(X_i\mid\theta\sim N(\theta,\sigma^2)\) independently and \(\theta\sim N(0,\tau^2)\). For \(g(\theta)=\theta\) the bound is \((n/\sigma^2+1/\tau^2)^{-1}\), exactly the constant posterior variance. The posterior mean achieves it in joint squared risk and shrinks toward zero, so fixed-parameter frequentist biases can coexist with equality. For a detector null direction carrying zero information, the Gaussian-prior bound becomes its prior variance; any precise posterior coordinate would then rely on constraints or correlated measurements outside this scalar experiment. In units, both information terms have inverse squared parameter units.

Because worst-case risk exceeds its average over any supported prior, selecting a smooth prior concentrated in a neighborhood can produce a frequentist minimax lower bound. Concentrating a prior increases its own derivative information and can weaken the bound; taking the asymptotic limits in the wrong order can hide this trade-off. In a symmetric prior and an even target such as \(g(\theta)=\theta^2\), \(E g'=0\) can make this scalar bound trivial while the estimation problem remains hard. A different test function, local prior or two-point argument may be needed. This is a risk bound for reconstruction, not a significance threshold for astrophysical detection.
