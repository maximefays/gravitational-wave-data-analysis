---
id: "CBC-BANDCHI-001"
title: "Frequency-band residual test for a matched-filter trigger"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Derive Allen's consistency statistic and its real or complex degrees of freedom for a predetermined waveform and independent Gaussian frequency bands."
aliases: ["Allen chi-squared", "frequency-bin veto", "signal consistency"]
prerequisites: ["STAT-MATCH-001"]
related_concepts: ["CBC-VETOPOWER-001", "BURST-CONSISTENCY-001"]
sources: ["PAPER-ALLEN-2005-CHI"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Frequency-band residual test for a matched-filter trigger

Divide a normalized template into \(p\) disjoint bands contributing equal expected squared SNR. Use a complex matched-filter convention with unit noise variance in **each real quadrature of the full output**. Denote the band outputs \(z_j\), their sum \(z\), and under a matched signal \(E z_j=\mu/p\). Independent Gaussian noise then has quadrature variances \(1/p\) per band. The departures \(r_j=z_j-z/p\) sum to zero. Whitening each quadrature by \(\sqrt p\) gives
\[
X=p\sum_{j=1}^p|z_j-z/p|^2 .
\]
The residual projector \(I-\mathbf1\mathbf1^T/p\) has rank \(p-1\). Thus \(X\sim\chi^2_{2p-2}\), central under both noise and an exactly matching deterministic signal, for one fixed template and time. A real, known-phase filter has \(p-1\) degrees of freedom. If the full complex filter instead has \(E|z|^2=1\), its quadrature variances are one half and the corresponding statistic uses \(2p\). This conversion matters when importing the veto into proper-complex network code.

For Gaussian noise the full output and projected residuals are independent, since they are orthogonal Gaussian coordinates. Selection on the magnitude of this **same fixed** output alone leaves the distribution unchanged. Selecting the loudest local maximum over neighboring times or templates conditions on correlated measurements that can depend on the residual. Estimating the PSD, overlapping bands, spectral leakage or nonstationary glitches can also change the law. Unequal expected band fractions require centering with those fractions and using the actual covariance on the residual span.

This statistic tests whether a broadband candidate distributes its complex response across frequencies as the template predicts. An arbitrary noise disturbance can have equal projections in every band while carrying a large orthogonal component invisible to the test. Conversely, an astrophysical signal with a spectral modeling error can generate a large residual. Use the complete vetoed and clustered ranking in empirical FAR calibration. [Allen, v2, Secs. IV–VII](https://arxiv.org/pdf/gr-qc/0405045v2)

## Analysis workflows

- [Build a compact-binary search and interpret its candidate list](methodology/CBC-CATALOG.md)
