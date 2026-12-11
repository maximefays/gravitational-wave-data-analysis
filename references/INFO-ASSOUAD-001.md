---
id: "INFO-ASSOUAD-001"
title: "Hypercube lower bounds for recovery of many components"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Decompose a multicomponent estimation loss into coordinate decisions and sum the irreducible ambiguities of neighboring signal models."
aliases: ["Assouad lemma", "Hamming risk", "hypercube lower bound", "multi-component identifiability"]
prerequisites: ["INFO-LECAM-001"]
related_concepts: ["INFO-FANO-001", "INV-SPARSE-001"]
sources: ["PAPER-YU-1997"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Hypercube lower bounds for recovery of many components

Embed a cube \(v\in\{-1,1\}^m\) inside the physical parameter family with data laws \(P_v\). For a componentwise decoder and Hamming loss, impose a uniform prior over the cube. For bit \(j\), average the laws with \(v_j=+1\) into \(Q_{j,+}\) and those with \(v_j=-1\) into \(Q_{j,-}\). The best binary decision has error \([1-\operatorname{TV}(Q_{j,+},Q_{j,-})]/2\). Summing bitwise risks and bounding average risk by maximal risk yields
\[
 \inf_{\widehat v}\sup_v E_v d_H(\widehat v,v)
 \ge \tfrac12\sum_{j=1}^m[1-\operatorname{TV}(Q_{j,+},Q_{j,-})].
\]
Convexity of total variation bounds the distance of these mixtures by the average TV of adjacent vertices differing in bit \(j\). The argument requires no independence between the decoder's bit errors. Assouad's construction is valuable when every tested pair is only mildly ambiguous but many such ambiguities contribute to the target loss. [Yu, §29.2, Lemma 2, printed pp. 425–426](https://doi.org/10.1007/978-1-4612-1880-7_29)

**Template calculation.** Suppose real whitened data have mean \(\sum_j a v_j u_j\) with fixed dimensionless signal scale \(a>0\) and independently unit-variance Gaussian noise in an orthonormal measurement basis. Flipping bit \(j\) shifts the mean by \(2a u_j\). Using the midpoint Gaussian test yields bit-error lower bound \(\Phi(-a\|u_j\|)\). For orthogonal \(u_j\) the signs of the projected data attain each error and the sum is exact for Hamming loss. When all \(u_j\) coincide, many sign vectors share the same sum and the adjacent-pair bound may be weak; mixture TV or a different packing can expose the stronger degeneracy. A zero response direction gives irreducible one-half average error for that bit.

For squared error in an orthonormal *target* basis of sign coefficients \(a v_j\), decoding by the nearest sign makes a wrong bit cost at least \(a^2\), giving a squared-error bound equal to \(a^2\) times the Hamming bound. Separate target orthogonality from measurement orthogonality when the forward operator distorts basis vectors. A physical waveform or restricted polarization family may forbid arbitrary simultaneous sign flips. If the cube is outside the admissible model, the bound is on a different minimax problem. A prior lower bound under a broad model can overstate the difficulty for a well-constrained physical subpopulation. The cube calculation here is a project application of the source's per-coordinate reduction.
