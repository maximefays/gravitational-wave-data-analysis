---
id: "INFO-FANO-001"
title: "Packing bounds for waveform or sky identification"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Compare the information in a family of predicted measurements to the logarithm of the number of resolvable target alternatives."
aliases: ["Fano inequality", "metric packing", "minimax localization", "multiple-hypothesis identification"]
prerequisites: ["INFO-LECAM-001", "STAT-INFO-001"]
related_concepts: ["INFO-ASSOUAD-001", "NET-RANK-001"]
sources: ["PAPER-YU-1997"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Packing bounds for waveform or sky identification

Choose \(M\ge2\) allowed waveforms or sky labels \(J\) uniformly, with data law \(P_j\) given label \(j\). A decoder \(\widehat J(X)\) has error probability \(p_e\). Conditioning on whether it is correct bounds the residual label entropy by \(h_2(p_e)+p_e\log(M-1)\). Since \(H(J)=\log M\), the weaker convenient bound is
\[
 p_e\ge 1-\frac{I(J;X)+\log2}{\log M}.
\]
All logs are natural and the right side may be negative. The mutual information equals \(M^{-1}\sum_j D(P_j\Vert\bar P)\) with \(\bar P=M^{-1}\sum_j P_j\). For any reference law \(Q\), expanding the logarithm shows \(M^{-1}\sum_j D(P_j\Vert Q)=I(J;X)+D(\bar P\Vert Q)\). A tractable reference therefore yields an upper bound on the information and a valid lower bound on identification error. [Yu, §29.2, generalized Fano lemma and packing discussion, pp. 426–429](https://doi.org/10.1007/978-1-4612-1880-7_29)

If targets form a \(2\delta\)-separated packing in the reported metric, select the closest target to any estimate. An estimate with loss less than \(\delta\) decodes correctly, so worst-case probability of loss at least \(\delta\) dominates \(p_e\). Expected distance is at least \(\delta p_e\). The metric of interest can be geodesic distance on the sky, waveform norm or a parameter distance; the KL calculation must instead use *measurement* separation. These metrics can differ by an ill-conditioned network response.

For fixed real whitened independent noise and means \(s_j\), taking \(Q=N(0,I)\) gives average KL \(M^{-1}\sum_j\|s_j\|^2/2\). An orthogonal template bank with common whitened norm \(a\) thus has classification error at least \(1-(a^2/2+\log2)/\log M\), clipped below at zero. In proper complex unit noise, the KL is \(\|s_j\|^2\); using physical squared matched-filter SNR restores \(\rho^2/2\) under either convention. For many labels and bounded signal power the bound can be large, yet a common waveform component shared by all labels might be readily detectable. Indeed subtracting a known common component in the reference \(Q\) can substantially tighten the localization bound while leaving the label experiment unchanged. A continuum bank needs a packing at the requested resolution. Counting finely oversampled templates without a separation requirement can manufacture an irrelevant identification problem.
