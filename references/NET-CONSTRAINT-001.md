---
id: NET-CONSTRAINT-001
title: Waveform constraints in a nearly aligned burst network
domain: network-analysis
status: verified
summary: Choose and calibrate a fixed-direction gain or an SNR-variability fit when both polarizations are mathematically observable but one is weak.
aliases: [dominant polarization frame, alignment factor, constraint likelihood, SNR variability, cWB regulator]
prerequisites: [NET-PROJ-001, NET-RANK-001]
related_concepts: [NET-RECON-001, STAT-TRIALS-001, BURST-VETO-001]
sources: [PAPER-KLIMENKO-2005, PAPER-MOHANTY-2006, PAPER-KLIMENKO-2008]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Waveform constraints in a nearly aligned burst network

At a fixed sky direction, delay-align and whiten one **real** network sample \(x\). Let \(F=U\,\mathrm{diag}(s_1,s_2)V^T\) map two independent polarization amplitudes to detector space, with \(s_1\ge s_2>0\). Rotating into the dominant polarization frame diagonalizes the response Gram matrix. Set \(z=U^Tx\), \(\epsilon=s_2^2/s_1^2\). The unrestricted doubled log-likelihood gain is \(z_1^2+z_2^2\), even for arbitrarily small positive \(s_2\). Noise in the corresponding reconstructed polarization has variance \(1/s_2^2\) in unit-variance whitened noise. At exact alignment the response rank falls to one.

**Choose the statistic.** A hard constraint suppresses the second gain when \(\epsilon\) falls below a prescribed physical threshold. The 2005 soft statistic weights that gain by \(\epsilon\). In the 2008 regularization its weight is \(w=s_2^2/(s_2^2+\delta)\), with \(\delta\) in the same units as \(s_2^2\). The algebra follows by adding a zero-valued auxiliary observation with response \(\sqrt\delta\) to the weak polarization. At \(0<w<1\) the resulting quadratic has two positive eigenvalues, \(1,w\). A search using \(w\) must reproduce it in its background. For independent standard real Gaussian coordinates the null law is \(\chi^2_1+w\widetilde{\chi}^2_1\) with independent terms. The two-coordinate threshold 9.21034 gave 988 unrestricted, 247 soft, and 234 hard crossings per 100,000 noise trials at \(\epsilon=1/16\). [2005 definition, Eqs. (60), (66)](https://arxiv.org/pdf/gr-qc/0508068v2) · [2008 regulator, Eqs. (9)–(13)](https://arxiv.org/pdf/0802.3232v2)

**Reconstruct the specified waveform.** In the 2008 algorithm the regularized score is also used to choose a waveform on the *original* likelihood surface. Writing \(h_{\rm ML}=z_2/s_2\), solve \(2s_2z_2 h-s_2^2 h^2=wz_2^2\). The selected smaller root is \(h_{\rm ML}[1-\sqrt{1-w}]\). The least-squares solution in the augmented network is instead \(w h_{\rm ML}\). These amplitudes generally differ even though the augmented optimum supplies the target score. In the 2005 soft prescription the waveform amplitude in Eq. (69) has yet another attenuation, \(\sqrt\epsilon\).

**Penalize sky variability.** The 2006 method uses the local derivatives \(F_\theta,F_\phi\) at fixed polarization coordinates and fixed alignment convention. For a unit response direction \(Ud\), \(d^Td=1\), recover its polarization coordinates as \(T d\) with \(T=V\,\mathrm{diag}(1/s_1,1/s_2)\). The directional penalty is \(d^TMd\), where \(M=\sum_{a=\theta,\phi}(F_aT)^T F_aT\). The angular coordinates and derivative conventions used to calibrate \(\alpha\) are part of the statistic. Profiling a free signed response amplitude gives the penalized objective
\[
 d^T(zz^T/2-\alpha M)d .
\]
Choose a unit leading eigenvector and report the intended ranking convention. The paper's preprint prose uses \((z^Td)^2/2\) at this direction, while its displayed Eq. (47) uses the penalized value. In a fixed example the two conventions reverse candidate order. The preferred direction also moves with the data amplitude because only the likelihood term scales quadratically. IMPL-BURST-CONSTRAINTS-001 exposes both scores. For an exact tie in the leading eigenspace the unpenalized ranking needs a tie convention. [Mohanty et al., Eqs. (28), (35)–(49)](https://arxiv.org/pdf/gr-qc/0601076v1)

**Keep the sky common to a burst.** The cWB trigger map can maximize over sky separately at each pixel. After clustering, sum the pixel gains for each common trial sky before maximizing to assign an event score and direction. In a two-pixel example the sum of separate maxima was 13, while the largest common-sky sum was 9. Both the trigger selection and event reconstruction enter a search-level calibration. The numerical study establishes these fixed-design identities and single-pixel noise tails; it does not measure observational localization accuracy. [Klimenko et al., Eqs. (16)–(18)](https://arxiv.org/pdf/0802.3232v2)
