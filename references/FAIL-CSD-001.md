---
id: FAIL-CSD-001
title: Reversing the cross-spectrum phase in a network likelihood
summary: A transpose of a complex Hermitian spectral matrix can pass every positivity check while assigning a different likelihood to the same detector residual.
sources: [PAPER-CIREDDU-2024, PAPER-JK-2012]
related_concepts: [STAT-GAUSS-001, NET-PROJ-001, STAT-MATCH-001]
---

Take a column \(d=(1,i)^T\) in fixed coefficient units and a proper noise covariance \(C=E[nn^H]\) with both diagonal entries one and \(C_{12}=i/2\). The signal lies along the eigenvector of \(C\) with eigenvalue \(1/2\). Its noise-only cost is \(d^H C^{-1}d=2/(1/2)=4\). Conjugating the first detector index in an upstream noise estimate yields \(C^T\). Feeding that table to the same likelihood gives \(2/(3/2)=4/3\). Both matrices have determinant \(3/4\). A determinant check, successful Cholesky solve, or real-valued quadratic would accept either input.

Record which channel is conjugated and the sign of the Fourier transform. At fixed transform sign, transpose a first-index-conjugated table when passing it to a second-index-conjugated interface. Check the end-to-end ordering with channels of known relative phase. An auto-spectrum or a real symmetric test matrix hides the mistake. The conversion requires no extra noise samples. An undocumented input convention requires independent phase information to resolve. VAL-CIREDDU-001 exercises this case through the profiled network likelihood. [Cireddu et al., v3, Sec. II.A](https://arxiv.org/html/2312.14614v3#S2.SS1)

The same ordering matters for a signed matched filter. VAL-COV-001 compares the metric of two distinct detector columns against whitening and a real-spectrum control. REVIEW-GAUSSIAN-CONVENTIONS gives the edition-specific comparison for Jaranowski & Królak. [2012 journal edition, §5, Eqs. (131)–(132)](https://doi.org/10.12942/lrr-2012-4)
