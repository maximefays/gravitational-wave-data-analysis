---
id: PROB-ADAPT-001
title: Calibrating a coherent gain with an estimated covariance
domain: probability
status: verified
summary: Calibrate a rank-one complex gain, or the maximum of two gains sharing a fit, from the training size and overlap between training and scored vectors.
aliases: [adaptive matched filter, sample covariance, finite training, data reuse, internal studentization]
prerequisites: [STAT-GAUSS-001, NET-PROJ-001]
related_concepts: [STAT-SUBSPACE-001, STAT-TRIALS-001]
sources: [PAPER-ROBEY-1992, PAPER-CIREDDU-2024, PAPER-SCHARF-FRIEDLANDER-1994]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Calibrating a coherent gain with an estimated covariance

Consider a fixed response column \(f\ne0\) and one column \(x\) of \(p\) detector Fourier coefficients at an interior frequency. Under the null each column has known zero mean, proper complex Gaussian noise and positive-definite covariance \(C=E[xx^H]\). At fixed sky, bin and covariance, fitting one unrestricted complex amplitude gives the dimensionless gain

\[
 T(x,M)=\frac{|f^H M^{-1}x|^2}{f^H M^{-1}f}.
\]

For time-scaled strain coefficients, \(M\) has units (strain s)². Form the one-sided spectral matrix using the conjugate on the second detector, then divide by \(2\Delta f\) to obtain the coefficient covariance. A solve with the transposed matrix can succeed while reversing the cross-spectral phase. For \(M=C\) the normalized linear amplitude is a unit-variance complex normal, so \(T\) has unit exponential survival. [Cireddu et al., corrected v3, Eqs. (6)–(9)](https://arxiv.org/abs/2312.14614v3)

## Estimate the full covariance

Let \(M=ZZ^H/K\) for a \(p\times K\) matrix of simultaneous detector vectors. Use independent columns with the same covariance and \(K\ge p\). Leave the known mean at zero. Solve \(Mw=f\) and compute \(|w^H x|^2/(f^H w)\). Keep this weight fixed while fitting the amplitude. In particular this score does not refit a covariance under each signal hypothesis.

- **Independent off-source training.** All \(K\) columns are independent of \(x\). Conditional on a realized \(M\), the gain is exponential with mean \(w^H Cw/(f^H w)\). For a threshold \(t\ge0\), the probability averaged over training and test draws is \(E_B[(1+tB/K)^{-m}]\), where \(m=K-p+1\) and \(B\sim\mathrm{Beta}(m+1,p-1)\). For \(p=1\), set \(B=1\), recovering the independent scalar variance result. Robey et al. use the averaged covariance for the score in Eq. (8). Their Eq. (32) uses the scatter-matrix threshold, so insert \(t/K\) for its threshold parameter. Integrate over \(B\) and invert the survival at the required false-alarm probability. The unknown covariance shape drops out of this ensemble law. The scale of a particular realized filter can still differ from the ensemble calibration. [Robey et al., *A CFAR adaptive matched filter detector*](https://doi.org/10.1109/7.135446)
- **Scored vector in the estimate.** One column of \(Z\) is \(x\), the other \(K-1\) are independent draws, and the total divisor stays \(K\). The row \(f^H(ZZ^H)^{-1}Z\), normalized to unit length, is isotropic over the \(K\) sample labels by right-unitary invariance. Its scored coordinate has squared modulus \(T/K\). For \(K>1\) this fraction has law \(\mathrm{Beta}(1,K-1)\), giving threshold \(K[1-\alpha^{1/(K-1)}]\) at upper-tail probability \(\alpha\). This derivation also gives the bound \(T\le K\). With \(K=p=1\), \(T=1\) almost surely. ADAPT-001 derives this reuse result for the specified plug-in score.
- **Known shape, fitted scalar scale.** With covariance proportional to a supplied shape, use its metric to compute projected energy \(E\) and residual energy \(R\). At rank one and \(p>1\), the matched-subspace ratio \((p-1)E/R\) has law \(F_{2,2(p-1)}\) under the complex null. It fits one scale through residual information. The two full-covariance procedures above use every entry of the empirical matrix. [Scharf & Friedlander, Secs. VII–VIII, real formulation](https://doi.org/10.1109/78.301849)

## What changes at a 1% threshold

For \(p=2\) and \(K=3\), the known-covariance threshold \(\log 100=4.6052\) gives an off-source null exceedance probability of 23.24%. The inclusive gain cannot reach that threshold. For the same target of 1% the two thresholds are 42.981 and 2.700, respectively. At \(K=128\) the two thresholds are 4.764 and 4.558. Both null laws approach the known-covariance law as \(K\) grows at fixed \(p\). VAL-ADAPT-001 tests these effects with an imaginary cross spectrum and fresh covariance fits across trials.

The sample matrix is singular almost surely for \(K<p\). Centering, regularization, overlapping spectral windows, nonzero pseudo-covariance, or selecting the response from the data changes the experiment. A real search that freezes one estimate or searches many bins needs calibration with those same operations and dependencies. These probabilities count individual fixed trials. A rate per observing hour also requires the search, event selection and measured livetime.

## Two scored vectors sharing one fit

Take two independent noise vectors with the same \(C\) and fixed \(f\). Report one maximum per pair, drawing a fresh training set for each pair. Write \(S(t)\) for the single-vector survival under the corresponding design.

- **Independent off-source fit.** Conditional on the common weight matrix, the two crossings are independent with the same probability \(q\). Their joint probability averaged over fits is \(E[q^2]=S(2t)\), since the conditional tail is exponential. The maximum therefore has survival \(2S(t)-S(2t)\). Substituting \(S(t)^2\) for the joint probability overstates the maximum tail by \(\mathrm{Var}(q)\).
- **Both scored vectors included.** The \(K\) fractions \(T_j/K\) are the squared coordinates of one uniform complex unit vector. They sum to one and have the uniform Dirichlet law. Translating two coordinates by \(t/K\) leaves a fraction \((1-2t/K)_+^{K-1}\) of the simplex volume, with \(u_+=\max(u,0)\). The maximum has survival \(2S(t)-(1-2t/K)_+^{K-1}\). At thresholds above \(K/2\), at most one of the two vectors can cross. Treating the two crossings as independent understates the maximum tail there.

For two detectors and \(K=3\), a 1% chance of at least one crossing requires a gain threshold of 58.540 with independent off-source training, or 2.788 when both scored vectors enter the fit. With known covariance the corresponding threshold is 5.296. These ensemble thresholds apply to one pair at a time. VAL-ADAPT-002 checks the search law with complex detector correlations and separate calibration and evaluation ensembles.

## Power for a fixed signal with independent training

Whiten the true primary mean and rotate the known look direction onto the first coordinate. Write a for its squared parallel component and c for its squared orthogonal component. For p>1 detectors and K independent noise-only training vectors let m=K−p+1. Draw j from Poisson(c) and ρ from Beta(m+1,p−1+j) conditional on j. At cutoff t on the averaged-covariance gain, average the survival of a noncentral F with (2,2m) real degrees of freedom, noncentrality 2ρa and argument mρt/K over this mixture. The gamma scale of the training regression residual supplies the denominator degrees of freedom. The noncentral length of the orthogonal primary supplies the count mixture. In a single detector, use ρ=1 and c=0. [Robey et al., Eqs. (23)–(35)](https://doi.org/10.1109/7.135446)

With a fixed two-detector look, squared whitened signal norm ten and a separately calibrated 1% single-trial threshold, the predicted matched power is 37.0% at K=4, rising to 92.8% at K=64. An exactly orthogonal injection still crosses 10.7% and 1.85% of the time, respectively, compared with 1% under known covariance. Training fluctuations rotate the effective look. Noise-only false-alarm calibration therefore cannot establish rejection of off-axis signals. VAL-ROBEY-001 tested these predictions using fresh two-detector matrices and primaries in 50,000 trials per training size. The calculation assumes deterministic injection amplitudes and a response fixed before scoring.
