---
id: ML-LATENT-001
title: Residual, variational and diffusion models for waveform structure
domain: machine-learning
status: analytically-checked
summary: Distinguish a residual anomaly score, a variational bound and a synthetic diffusion denoiser before assigning physical significance.
aliases:
- autoencoders
- anomaly detection
- variational autoencoder
- VAE
- ELBO
- diffusion models
- DDPM
- generative waveform prior
- score matching
prerequisites: []
related_concepts:
- ML-DENOISE-001
- ML-FLOW-001
sources:
- PAPER-KINGMA-2014
- PAPER-HO-2020
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Residual, variational and diffusion models for waveform structure

An autoencoder trained only to reconstruct a noise example \(x\) produces an anomaly score such as \(\|x-D(E(x))\|^2\). If the encoder and decoder realize the identity on the relevant domain, every signal has zero residual. In the linear orthonormal bottleneck case the score is \(\|(I-UU^T)x\|^2\). For a fixed \(d\times k\) orthonormal \(U\) and fresh \(N(0,I_d)\) noise, the residual follows \(\chi^2_{d-k}\). An additive signal within \(\mathrm{span}(U)\) leaves that law unchanged. Learned \(U\) fitted on the scored window, nonlinear models and unwhitened noise generally alter the law. This limiting calculation isolates what a residual ranks.

**Variational autoencoder.** A probability model instead specifies \(p(z)p_\theta(x\mid z)\) and an approximate posterior \(q_\phi(z\mid x)\). Add and subtract its log density under its own expectation to obtain
\[
\log p_\theta(x)=\underbrace{E_q\log p_\theta(x\mid z)-D_{\rm KL}(q_\phi(z\mid x)\|p(z))}_{\mathcal L(x)}
+D_{\rm KL}(q_\phi(z\mid x)\|p_\theta(z\mid x)).
\]
For a diagonal Gaussian encoder draw \(z=\mu_\phi(x)+\sigma_\phi(x)\odot\epsilon,\ \epsilon\sim N(0,I)\). The first term depends on the decoder's noise scale and density units. The second regularizes the code. A different variational gap can reverse the order of two observations by bound versus true likelihood. Even exact noise likelihood ranks by \(p_N(x)\), which can have a different ordering from \(p_S(x)/p_N(x)\). Calibrate an anomaly statistic on withheld search background, with glitches and lines represented. [Kingma and Welling, Secs. 2.2–3, Eqs. (1)–(3)](https://arxiv.org/abs/1312.6114v11)

**Diffusion model.** In standardized coordinates choose artificial variances \(0<\beta_t<1\), \(\alpha_t=1-\beta_t\), \(\bar\alpha_t=\prod_{s\le t}\alpha_s\). Forward corruption gives \(x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon\), \(\epsilon\sim N(0,I)\). This follows by composing independent Gaussian transitions. Minimizing the simplified noise-prediction MSE at fixed \(t\) targets \(E[\epsilon\mid x_t,t]\). Differentiating the Gaussian convolution yields the marginal score \(\nabla\log p_t(x_t)=-E[\epsilon\mid x_t,t]/\sqrt{1-\bar\alpha_t}\). The learned reverse chain progressively generates draws and requires repeated denoiser evaluations. Its corruption schedule is synthetic. An unconditional draw can have plausible morphology with no relation to the measured phase. In a conditional waveform reconstruction one must supply the measured data or a justified likelihood constraint, specify the waveform prior and detector noise, and test credible-region coverage and whitened residuals across SNR and morphology. DDPM's image-generation results give no evidence of calibrated posterior draws for a detector network. [Ho et al., Secs. 2–3, Eqs. (4), (14) and Algorithms 1–2](https://arxiv.org/abs/2006.11239v2)
