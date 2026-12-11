---
id: TF-HOUGH-001
title: Voting and integrating along time-frequency curves
domain: burst-searches
status: source-grounded
summary: Compute a fixed-track count or line-integrated power and identify how thresholding, track mismatch and a search over curves alter its interpretation.
aliases: [Hough transform, Radon transform, shift and sum, Hough number count, path-integrated detection statistic, unknown duration and bandwidth]
prerequisites: [TF-ATOMS-001, BURST-TRACK-001]
related_concepts: [BURST-GRAPH-001, CW-FSTAT-001, STAT-TRIALS-001]
sources: [PAPER-KRISHNAN-2004, PAPER-THRANE-2011]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Voting and integrating along time-frequency curves

On a rescaled image with dimensionless coordinates \(x=t/T_*\), \(y=f/F_*\), the Radon transform
\[
 R_I(b,\theta)=\iint I(x,y)\delta(b-x\cos\theta-y\sin\theta)\,dx\,dy
\]
integrates along each line. Coordinate scales, line width, intersection with the map boundary, and pixel interpolation set the weights. For a finite vector \(Y\) of signed cross-power pixels, a specified track with weights \(a\) has sum \(a^TY\) and variance \(a^T C a\) in the null covariance \(C\). For a known mean profile \(h\) up to amplitude, \(a\propto C^{-1}h\) maximizes squared mean divided by variance for invertible \(C\). A curved source can leave a straight strip before the integration ends. Widening the strip recovers signal at the cost of more background. The GW radiometry paper uses inverse-variance weighted Radon accumulation on cross power and also illustrates airplane tracks in environmental channels. [Thrane et al., §V.B and §VI](https://arxiv.org/abs/1012.2150v3)

In a binary Hough map a pixel casts a vote for **each** allowed parameter value whose predicted track passes through it. Equivalently, a fixed template counts its selected frequency bins over \(N\) short Fourier transforms. For independent Gaussian noise, known local PSD, positive interior bins and normalized powers \(\rho_i\sim\mathrm{Exp}(1)\), simple threshold \(u\) gives independent Bernoulli votes with \(p=e^{-u}\). Thus the fixed-template count is \(\mathrm{Binomial}(N,p)\). In Gaussian signal-plus-noise, \(2\rho_i\sim\chi^2_2(\lambda_i)\), so the probability is \(p_i=P(\chi^2_2(\lambda_i)>2u)\). With time-varying antenna response and known noise, the independent count has generating function \(\prod_i(1-p_i+p_i z)\). A bounded vote limits the leverage of a single very loud glitch. A long spectral line can vote repeatedly along a template. Selecting only local maxima, fitting the noise locally or overlapping segments changes these laws. [Krishnan et al., §§IV–V, Eqs. (5.4)–(5.10)](https://arxiv.org/abs/gr-qc/0407001v2)

For weak signals, expansion of the noncentral density about zero gives \(p_i=e^{-u}[1+\lambda_i u/2+O(\lambda_i^2)]\). For identical \(\lambda_i\), maximizing the weak mean shift in units of null count standard deviation reduces to maximizing \(u/\sqrt{e^u-1}\), hence \(u=2(1-e^{-u})\) with positive solution about 1.59. This assumes a fixed track, many independent equal-quality segments and simple thresholding. It does not choose the final search-level significance cut. A continuous-wave Hough template includes detector Doppler modulation and intrinsic frequency evolution. A long-burst transfer changes the family to tracks of finite duration and uncertain width. Apply the same bank, masks, duration constraints, chosen score and loudest-candidate policy to representative background. [Krishnan et al., §V.B](https://arxiv.org/abs/gr-qc/0407001v2)

## Analysis workflows

- [Search for persistent emission from an isolated spinning neutron star](methodology/CW-ALLSKY.md)
