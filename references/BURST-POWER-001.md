---
id: BURST-POWER-001
title: Calibrating excess power in a fixed time–frequency tile
domain: burst-searches
status: verified
summary: Count independent real quadratures in a prescribed tile and use the projected signal norm to predict detection probability.
aliases: [excess power, time-frequency volume, burst tile, noncentral chi-square, energy detector]
prerequisites: [STAT-GAUSS-001, DSP-PSD-001]
related_concepts: [STAT-SUBSPACE-001, STAT-TRIALS-001, DSP-WINDOW-001]
sources: [PAPER-ANDERSON-2001]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Calibrating excess power in a fixed time–frequency tile

Specify a real linear measurement \(y=Bx\) of strain samples \(x=s+n\) before looking at the data. A tile might retain the cosine and sine components of three positive-frequency bins in one short segment. If \(n\) is Gaussian with known zero mean and covariance \(R\), the covariance of the measurements is \(D=BRB^T\). Diagonalize \(D\) on its supported range with positive eigenvalues \(d_j\) and unit eigenvectors \(u_j\). Then \(z_j=u_j^Ty/\sqrt{d_j}\) are independent unit-variance normals. The dimensionless statistic
\[
 E=\sum_{j=1}^r z_j^2,\qquad
 \lambda=\sum_{j=1}^r (u_j^TBs)^2/d_j
\]
has law \(\chi^2_r(\lambda)\) for fixed signal \(s\). Here \(r=\mathrm{rank}(D)\) and \(\lambda=0\) under the null. The signal units cancel against those of the noise standard deviation. An injection component in the tile's kernel contributes zero to \(\lambda\). Duplicate measurements add no noise dimensions. Intentional removal of a small positive eigenmode changes both the count and the projected signal power. [Anderson et al., Sec. II.A–B](https://arxiv.org/abs/gr-qc/0008066v1)

For \(K\) distinct positive interior Fourier bins with independent proper-complex noise and known one-sided PSD \(S_k\), \(E=4\Delta f\sum_k |X_k|^2/S_k\) and \(r=2K\). Here \(X_k\) is the time-scaled FFT in strain s and \(\Delta f=1/T\) for segment duration \(T\). In a bin-aligned half-open band of width \(\Delta F\), \(K=T\Delta F\). A real-valued DC or Nyquist coordinate, if included, contributes one degree of freedom with its own normalization. A window that mixes quadratures calls for the covariance of the actual measurements. Diagonal weights by themselves leave the squared norm distributed as a weighted sum of chi-squares when the normalized coordinates are correlated.

At fixed single-tile false-alarm probability \(\alpha\), use the upper \(\alpha\)-quantile of the central law and evaluate the noncentral survival there for power. For \(K=3\) and \(\alpha=0.01\), the threshold is 16.8119 and a projected squared SNR of 10 gives 40.55% power. With two independent tiles and a search reporting their larger energy, this same threshold gives 1.99% false alarms. Overlapping tiles require the joint null distribution or a background that repeats the full selection. Each probability is dimensionless and refers to one specified trial. Estimating an event rate also requires a timing and clustering model.

**Evidence.** In VAL-BURST-POWER-001, 776 of 80,000 white-noise records crossed the fixed-tile threshold. The paired in-tile injection gave 32,294 crossings. An SVD of seven template columns retained six dimensions. The Poisson-mixture display on p. 6 of arXiv v1, Eq. (2.21), has total mass two when integrated over \(dE\). The adjacent Eq. (2.22) and the standard noncentral chi-square survival use unit mass. The preprint locator scopes this observation. [Source PDF, p. 6](https://arxiv.org/pdf/gr-qc/0008066v1#page=6)
