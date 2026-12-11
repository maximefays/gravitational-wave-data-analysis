---
id: BURST-DELAY-001
title: Broadband delay coverage in a hierarchical long-transient search
domain: burst-searches
status: source-reviewed
summary: Bound the loss from delay-grid spacing and check whether a reduced delay interval preserves all frequencies in a candidate.
aliases: [PySTAMPAS, hierarchical clustering, phase mismatch, all-sky cross power, broadband delay ambiguity]
sources: [PAPER-MACQUET-2021, PAPER-LVK-LONG-O4A]
prerequisites: [BURST-TRACK-001]
related_concepts: [TF-ATOMS-001, STAT-TRIALS-001, BURST-DESIGN-001]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Broadband delay coverage in a hierarchical long-transient search

PySTAMPAS first clusters excess power in individual detector spectrograms. It then scores the selected pixels with the other detector using a common trial delay. This saves cross-detector work and imposes a selection effect. A signal can have positive expected integrated cross power yet fail to form a cluster at either site. The O4a analysis used four Hann-window durations from 0.5 to 4 s, line masks and postprocessing cuts. Its long-duration efficiencies incorporate those choices. [Macquet et al., v2, §§II–III](https://arxiv.org/abs/2108.10588v2) · [O4a analysis, v2, §III.B](https://arxiv.org/abs/2507.12282v2)

**Grid spacing.** Suppose a fixed selected cluster has nonnegative expected cross-power contributions \(w_k\) (in the chosen normalized units), real after rotation at the true delay. For constant delay error \(e\) in seconds, its expected sum becomes \(\sum_k w_k\cos(2\pi f_k e)\). For a required retained fraction \(0<q<1\), every contribution at positive frequency is at least \(q w_k\) if \(|e|\le\arccos(q)/(2\pi f_{\max})\). This bounds nearest-point error. A uniform grid with covered endpoints can use twice that as its spacing. An intrinsic intersite polarization phase, moving antenna response or sign-changing contributions requires a new calculation. An unknown pair delay belongs to the physical interval from minus to plus the baseline light-travel time.

**Grid extent.** In the discussion leading to Eq. (9), Macquet et al. v2 use the period at the lowest frequency to motivate a bounded delay interval. A common shift \(T\) preserves every phase exactly only if \(f_kT\) is an integer for every retained bin. At 200 and 300 Hz, a shift of 5 ms preserves the first contribution and reverses the second. Equal coherent contributions then sum to zero. The joint period is 10 ms. For a true delay of 7.5 ms, no point in [0,5 ms] is equivalent for both bins. Bins at integer multiples of a common spacing have a joint period given by the reciprocal of the greatest common frequency divisor. Approximate aliases can be adequate if justified by a weighted mismatch bound. The single-bin loss formula and the broadband interval argument therefore require separate checks. This is a counterexample to the general periodicity argument in the cited preprint. The magnitude of any sensitivity effect in an actual search depends on the bank, implementation and source population. [Macquet et al., v2, p. 4, Eqs. (7)–(10)](https://arxiv.org/abs/2108.10588v2)

Keep the sky search, clustering, vetoes and subsequent ranking fixed within the background and injection analysis. A phase-coverage bound conditions on an admitted cluster and specified signal model. Measuring detection probability also requires the probability of admission and threshold crossing. With three or more detectors, baseline delays must correspond to one common sky. Maximizing each pair independently can assign an unphysical network configuration.

## An interval can miss even a 95% target

For two equal positive weights at 200 and 300 Hz, place the true delay at 7.5 ms. Scanning 0–5 ms gives absolute errors of 2.5–7.5 ms. To retain at least 95% of the sum, each cosine must reach at least 0.9 because the other is bounded by one. For the 200 Hz bin this requires an error within arccos(0.9)/(2π·200) ≈ 0.359 ms of 5 ms, the only multiple of the period in that interval. At 300 Hz this neighborhood is centered on an odd half-cycle, and even its endpoints have negative cosine. No point of a *continuous* scan of that interval can meet the target. Increasing grid density within it cannot resolve the loss. This example conditions on an admitted two-pixel cluster and an expected phase-rotated cross-power sum. A source sampled at another delay or a population with most power near a single frequency can give a very different result.

The accepted and typeset 2021 editions give the same interval argument. The O4a publication describes a complete two-stage pipeline with empirical injection sensitivity; its PySTAMPAS subsection does not identify a per-cluster delay list. Using cWB's sky grid from a different subsection would misidentify the procedure. [Macquet et al., journal Sec. II.C, Eqs. (7)–(9)](https://people.carleton.edu/~nchriste/PhysRevD.104.102005.pdf#page=4) · [APS accepted manuscript](https://link.aps.org/accepted/10.1103/PhysRevD.104.102005) · [LVK, Sec. III](https://arxiv.org/abs/2507.12282v2)

## Analysis workflows

- [Designing and reviewing an all-sky long-duration burst search](methodology/BURST-LONG.md)
