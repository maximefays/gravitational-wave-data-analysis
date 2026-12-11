---
id: TRACK-LENGTHBANK-001
title: Calibrating a bank of admissible chirplet path lengths
domain: burst-searches
status: source-reviewed
summary: Compare complexity classes using null-percentile scores and derive why a
  second outer calibration remains necessary.
aliases:
- best path statistic
- length-restricted chirplet paths
- minimum p-value
- adaptive complexity
prerequisites:
- BURST-GRAPH-001
related_concepts:
- TRACK-LOCALPHASE-001
- STAT-TRIALS-001
- TRACK-PATH-NULL-001
sources:
- PAPER-CANDES-CHIRPLET
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Calibrating a bank of admissible chirplet path lengths

On a DAG of overlapping admissible paths, define (Tℓ = max over paths W with |W| ≤ ℓ of ∑(a∈W) Eₐ) with nonnegative atom energies. As (ℓ) increases, nested path families make (Tℓ) nondecreasing. Reporting the best unpenalized value over nested bounds simply chooses the most permissive bound. Dividing by (ℓ) or requiring exact path length changes the target. For a fixed (ℓ), multiplying by a positive constant changes neither ranks nor tail probabilities; it does change a raw comparison between (ℓ)'s. A fixed path's chi-square tail does not equal that of (Tℓ), which includes all paths in that complexity class. [Candès et al., §3.1, Eqs. (3.3)–(3.4) and Fig. 3](https://arxiv.org/abs/gr-qc/0604017v1)

Let (pℓ=P_0(Tℓ(new) ≥ Tℓ(obs))) under a frozen class-specific search and a suitable repeated noise experiment. To adapt choose (U=min over ℓ∈L of pℓ). Its false-alarm probability is the CDF of that minimum under a *joint* null draw using the same record for all lengths. Even exact uniform per-length p-values do not make (U) uniform. If two classes always select the same path, (P(U ≤ a)=a); for independent uniform p-values it is (2a-a^2). Bonferroni's (P(U ≤ a)≤ |L|a) remains valid for superuniform component p-values without independence. The joint calibration can recover information about dependence left out of the bound.

A GW transfer should specify time coverage as well as atom count. Four long atoms and four short atoms can represent different durations in a dyadic dictionary. Restrict start/end flags and padding consistently. Prespecify candidate lengths or reproduce length-bank tuning on independent background; evaluating the minimum using the same finite noise draws that selected the bank adds bias. Weak signals smooth on different time scales can benefit from adaptation relative to a single frozen class. This possibility is compatible with a trials penalty relative to an oracle told the correct class.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0604017v1)
