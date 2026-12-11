---
id: "CBC-COVER-001"
title: "Template covering, sensitivity loss and population weighting"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Translate an amplitude-match requirement into local template density and then into a population-dependent loss of detectable volume."
aliases: ["template placement", "covering radius", "bank density"]
prerequisites: ["CBC-METRIC-001"]
related_concepts: ["BURST-RANGE-001", "STAT-TRIALS-001"]
sources: ["PAPER-OWEN-1996"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Template covering, sensitivity loss and population weighting

In \(d\) identifiable intrinsic directions, diagonalize or locally flatten the mismatch metric so \(m=1-M\simeq\|\delta y\|^2\). A hypercubic cell of side \(\ell\) has a corner at distance \(\sqrt d\,\ell/2\). Guaranteeing local mismatch at most \(m_*\) therefore gives \(\ell=2\sqrt{m_*/d}\). The approximate number in a region is \(\int\sqrt{\det g(\lambda)}d^d\lambda/\ell^d\), ignoring boundaries, curvature and padding. Reparameterization changes the coordinate density and Jacobian together, leaving proper metric volume invariant. A more efficient covering can change the cell-volume factor. This is a covering problem; merely prescribing nearest-neighbor separation does not bound the farthest point for arbitrary placements.

Halving the mismatch tolerance multiplies the interior bank count by \(2^{d/2}\) in this approximation. At fixed noise threshold, a match \(M\) reduces expected SNR by \(M\) and a Euclidean standard candle's volume by \(M^3\). For a minimum match 0.97, \(1-0.97^3\approx0.087\) is a worst local volume-loss fraction, not the population mean. The actual fraction weights \(M(\lambda)^3\) by the population and the perfectly matched sensitive volume, usually far from uniform in metric volume. Imperfect physics in the waveform family introduces an additional fitting loss even with a continuous bank.

Densification also alters the maximum over correlated noise trials. An equal-threshold volume comparison does not account for a changed threshold required to maintain FAR. Two choices with similar minimum match may differ in background, computational cost or source coverage near boundaries. In a singular region count the rank of the observable model before dividing by cell volume. Crossing a model boundary or a directional degeneracy can require direct match calculations with actual templates. [Owen, v1, Sec. II, Eqs. (2.14)–(2.16), (2.21)–(2.22)](https://arxiv.org/pdf/gr-qc/9511032v1)

## Analysis workflows

- [Build a compact-binary search and interpret its candidate list](methodology/CBC-CATALOG.md)
