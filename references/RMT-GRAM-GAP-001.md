---
id: RMT-GRAM-GAP-001
title: The zero singular directions in a response-perturbation bound
domain: cross-disciplinary
status: source-reviewed
summary: Use the full Gram spectrum when propagating calibration error into weak right
  or left singular subspaces.
aliases:
- singular-vector perturbation
- Wedin
- Gram spectrum
- rank-deficient boundary
prerequisites:
- RMT-GAP-001
related_concepts:
- NET-RECON-001
- NET-RANK-001
sources:
- PAPER-YU-DAVIS-KAHAN
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# The zero singular directions in a response-perturbation bound

Let \(A\) be the whitened detector response, \(\widehat A=A+E\). Right singular vectors diagonalize the entire Gram matrix \(G=A^HA\). Its perturbation is \(A^HE+E^HA+E^HE\), whence \(\|\widehat G-G\|_{\rm op}\le(2\|A\|_{\rm op}+\|E\|_{\rm op})\|E\|_{\rm op}\). The same argument for \(AA^H\) addresses the left space. Apply a Hermitian eigenspace bound using the eigenvalues of the actual Gram matrix, including zero eigenvalues protected only by the smallest retained squared singular value. The publication proves the real case. For complex matrices, the Hermitian expansion and enclosure hold unchanged; using a real block representation duplicates eigenvalues and requires retaining each complex pair. The bound involves squared response units both above and below the fraction.

**A rank boundary in the printed statement.** Yu, Wang and Samworth define \(\sigma_{\mathrm{rank}(A)+1}^2=-\infty\) in arXiv v1 Theorem 4 and journal Theorem 3, p. 320. For a real square \(A=\operatorname{diag}(10,1,0)\), \(\widehat A=\operatorname{diag}(10,0,1)\), choose the second singular vector. The two directions are \(e_2,e_3\) with sine one. The perturbation has operator norm one and Frobenius norm \(\sqrt2\). The printed population-gap formula gives a numerator \(2(2\cdot10+1)\cdot1=42\) and denominator \(\min(100-1,1-(-\infty))=99\), hence a bound below one. This exact counterexample concerns the **endpoint convention** in the rectangular-matrix extension. It does not involve the symmetric covariance theorem. The preprint TeX and journal rendering agree on that convention. [Journal, §4, p. 320](https://www.statslab.cam.ac.uk/~rjs57/Biometrika-2015-Yu-315-23.pdf)

With the complete Gram spectrum the denominator is \(\min(99,1-0)=1\), and the inequality permits the rotation. The large value is a conservative certificate, not a measured error. Physically, a nearly null polarization direction can exchange identity with an unmeasured direction. Comparing only the gap to a very strong polarization falsely suggests immunity. A source attribution requires keeping clear the matrix side, ambient dimension and target multiplicity. For a square invertible \(A\) the last singular vector has no lower ambient neighbor and omitting that gap is valid. No author or publisher adjudication was identified in the checked records.

[Inspected source edition](https://arxiv.org/abs/1405.0680v1)
