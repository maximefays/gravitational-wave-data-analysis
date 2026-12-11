---
id: NET-TFCOH-001
title: Measuring multichannel coherence in a time-frequency neighborhood
domain: network-analysis
status: source-grounded
summary: Derive the finite-sample null for sample spectral coherence and distinguish a shared component from a sky-consistent transient.
aliases: [multichannel time-frequency coherence, magnitude-squared coherence, coherence matrix, cross-spectral matrix, correlated instrumental line]
prerequisites: [TF-ATOMS-001, DSP-PSD-001]
related_concepts: [BURST-TRACK-001, NET-PROJ-001, NOISE-WIENER-001]
sources: [PAPER-COVAS-2018]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Measuring multichannel coherence in a time-frequency neighborhood

Over \(K\) local replicates at a common frequency form \(S=K^{-1}\sum_{k=1}^K x_k x_k^H\), with one complex coefficient per channel in \(x_k\). A common spectral normalization cancels in \(G=D^{-1/2}SD^{-1/2}\), \(D=\mathrm{diag}(S_{11},\ldots,S_{dd})\) with positive powers. \(G\) is dimensionless, positive semidefinite, has diagonal one, and has rank at most \(K\). Pairwise magnitude-squared coherence is \(C_{ab}=|G_{ab}|^2\). With one nonzero coefficient at each site, every pair has \(C=1\) even for independent noise. Pool first and square afterwards. Covas et al. describe a multisegment narrow-line diagnostic. The ratio printed on p. 8 of arXiv v1 omits the averaging operations. Applied literally to one complex pair it is one. The pooled definition above implements averaging and uses the project's conjugation convention. The magnitude is invariant to that choice. [Covas et al., §V.D, unnumbered coherence displays and Fig. 7](https://arxiv.org/abs/1801.07204v1)

**Exact fixed-pair null.** Suppose each site's \(K\)-vector consists of independent, equal-variance proper complex Gaussians of known zero mean, independent of the other site's vector. The unknown per-site variance cancels. Condition on the direction of the first vector and rotate it to the first coordinate. Rotational symmetry of the second vector gives
\[
 C=\frac{E_1}{\sum_{j=1}^K E_j},\qquad E_j\ {\buildrel\mathrm{iid}\over\sim}\ \mathrm{Exp}(1).
\]
Thus \(P(C>c)=(1-c)^{K-1}\) for \(0\le c\le1,\ K\ge2\), from conditioning on the gamma sum of the other \(K-1\) powers. \(KC\) tends to a unit exponential for large \(K\), the regime implicit in the source's exponential noise model. As a limit check \(K=2\) gives uniform coherence. An independent reference gives the standard significance threshold from the number of statistically independent spectral estimates. [NASA technical report, Eq. (11)](https://ntrs.nasa.gov/api/citations/20060011034/downloads/20060011034.pdf)

For a varying broadband burst, align the expected site phases *before* pooling across frequency. A pure delay rotates frequency bins differently and can erase an otherwise coherent pooled component. Equal-coordinate averaging also presumes the response, variance and nuisance cross spectrum stay approximately constant on the chosen support. Overlapping Hann windows, shared data between scales, fitting means from the samples and adaptive choice of the neighborhood alter the null. A monitor showing high magnitude coherence can flag common electronics or environmental coupling regardless of the response phase. A GW consistency test additionally uses timing, antenna factors, polarization constraints and an appropriate noise model. Site permutations and time slides must preserve the nuisance structure of the null being tested. The pairwise beta result supplies no tail for the largest eigenvalue or the loudest selected track.

## Analysis workflows

- [Condition calibrated strain and preserve the search response](methodology/DETECTOR-CONDITIONING.md)
- [Select witnesses and validate subtraction from calibrated strain](methodology/NOISE-SUBTRACTION.md)
