---
id: BURST-CONSISTENCY-001
title: Testing burst consistency at the event and segment levels
domain: burst-searches
status: verified
summary: Compare cluster energy cancellation across sites and segment-level auto-power imbalance, then calibrate the event selection and retained observing time.
aliases: [X-Pipeline, median-tracking veto, auto-power difference, segment glitch flag]
prerequisites: [BURST-VETO-001, NET-PROJ-001]
related_concepts: [BURST-TRACK-001, STAT-TRIALS-001]
sources: [PAPER-SUTTON-2010, PAPER-PRESTEGARD-2012]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Testing burst consistency at the event and segment levels

**After clustering.** At fixed sky, whiten the time-aligned detector vector \(x_k\) in detector-preserving coordinates. For the projector \(Q_k\) onto a null stream, accumulate \(E=\sum_{k\in\Gamma} x_k^HQ_k x_k\) and \(I=\sum_{k\in\Gamma}\sum_i (Q_k)_{ii}|x_{ik}|^2\) over the *same* candidate pixels. Both are dimensionless. Cross terms can cancel the diagonal contribution for a coherent event. A one-site fluctuation has zero cross terms and hence \(E=I\). In two identical detectors with one common response, the data (1,1) give signal energy 2, null energy 0, and diagonal null energy 1. The equal-total-energy one-site input (√2,0) gives 1,1,1. The exact equality or cancellation in these noiseless controls does not supply an operating threshold. For the null veto one can compare \(I\ge rE\) without dividing by zero, with a policy for an empty null space. A per-polarization energy can have either sign of \(E-I\) even for a signal. [Sutton et al., Secs. II.F and III.D](https://arxiv.org/abs/0908.3665v2)

X-Pipeline selects loud pixels, clusters them, and ranks candidates across time–frequency resolutions. On background events it can estimate the median of \(I\) given \(E\) and use the signed difference divided by \(\sqrt{I}\) to characterize cancellation. This fitted score inherits the selected background and its tails. Freeze tuning on a separate background/injection split. Run all selections on independent off-source windows to calibrate the loudest surviving event. A fixed-pixel chi-square probability cannot substitute for this empirical window probability.

**Before a long-track search.** Let \(P_i\) be auto-power in one pixel, \(P'_i\) the mean in adjacent segments at the same frequency, and \(a_i>0\) the auto response for the assumed sky and polarization. The imbalance \(\Xi=(P_I-P'_I)/a_I-(P_J-P'_J)/a_J\) has mean zero if both excess powers are driven by the same source intensity with the modeled responses and the neighboring noise mean is representative. A one-site glitch can mimic excess cross power through its product with noise in the other site. Compare the signed imbalance against a data-dependent scale and aggregate the fraction of unusual bins in the segment. Require simultaneously that the affected detector has a large mean bin-wise ratio \(R_i=\langle P_i/P'_i\rangle_f\) while the other detector is quieter. This second check distinguishes the glitch from a clean segment whose neighboring estimate contains that glitch. [Prestegard et al., Eqs. (4)–(12)](https://arxiv.org/abs/1111.1631v2)

In the deterministic VAL-BURST-SEARCH-001 fixture, four loud bins out of 64 at one site place 6.25% in the positive glitch window, with stationarity ratios (64.94,1). The segment is flagged. Increasing both sites coherently in the same four bins yields zero imbalance and retains the segment. A noise process with the same two-site pattern can likewise survive. Very weak modeled responses and polarization mismatch make a common-power interpretation fragile. Apply the same masking to search backgrounds and to an injection population spanning the sky, duration and morphology of interest, then report removed livetime and lost detection efficiency separately.

## Analysis workflows

- [Short-duration all-sky burst search and candidate review](methodology/BURST-SHORT.md)
