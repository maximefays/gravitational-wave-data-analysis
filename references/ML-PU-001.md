---
id: ML-PU-001
title: Positive-unlabelled risk and the cost of biased signal labels
domain: machine-learning
status: analytically-checked
summary: Derive classification risk from positives and a mixture and expose which
  selection assumptions prevent an astrophysical interpretation.
aliases:
- positive-unlabelled learning
- nnPU
- nonnegative empirical risk
- selection bias
prerequisites:
- ML-MIXTURES-001
related_concepts:
- ML-MIXTURES-001
- ML-LABELSHIFT-001
sources:
- PAPER-KIRYO-PU
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Positive-unlabelled risk and the cost of biased signal labels

Let P_U=πP_+ +(1−π)P_- with a known positive fraction 0<π<1. The labeled positive sample must follow P_+. For a fixed scoring function g write R_j^k=E_j ℓ(g(X),k). Linearity of expectation gives the ordinary classification risk as

    R = π R_+^+ + R_U^- − π R_+^-.

The last difference is a nonnegative population quantity for nonnegative losses. Its empirical estimate can be negative, particularly if a flexible model fits the scarce positives. The nonnegative estimator clips the empirical difference at zero. For fixed g this introduces upward bias relative to the unbiased estimator whenever negative values occur with nonzero probability: the bias equals E[max(−D,0)] for empirical difference D. This statement concerns fixed g and exact π. Simultaneously minimizing over a rich model changes the distribution of D. The paper's finite-sample and asymptotic bounds impose further conditions, including restrictions on losses and the negative risk.

Suppose confidently cataloged events populate only the loud half of the source distribution. Treating their law P_loud as P_+ leaves the putative negative component P_U−πP_loud=(1−π)P_-+π(P_+−P_loud), a signed measure. Where the source positive sample is overrepresented this can be negative even at the population level. Clipping the objective cannot identify the missing weak-positive distribution. A representative injection prior, a selection model with support or information about the absent region is needed. A positive set containing instrumental contaminants further changes the mixture algebra.

Define the trial population and its label policy before assigning π. The astrophysical rate per unit source time is dimensionful; the prior probability of a positive trial is a dimensionless quantity conditional on exposure, detection stage and window definition. A low PU objective can improve classification for the modeled mixture without calibrating a ranked event to a noise-only FAR.

**Evidence.** Manuscript §§2–4, Eqs. (1)–(2), Algorithm 1 and Theorem 2. The signed-measure counterexample follows by substitution. [Inspected manuscript](https://arxiv.org/abs/1703.00593v2)
