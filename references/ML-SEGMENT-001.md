---
id: ML-SEGMENT-001
title: Spatial context, temporal localization and dense labels
domain: machine-learning
status: analytically-checked
summary: Choose the receptive field, target mask and calibrated event statistic for multiscale weak-feature localization.
aliases:
- convolutional neural network
- CNN
- U-Net
- PhaseNet
- residual network
- dilated convolution
- receptive field
- multiscale feature extraction
- image segmentation
- Dice loss
- class imbalance
prerequisites:
- ML-TRANSFER-001
related_concepts:
- ML-ATTENTION-001
sources:
- PAPER-RONNEBERGER-2015
- PAPER-YU-2017
- PAPER-ZHU-2019
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Spatial context, temporal localization and dense labels

A dense label can represent a cell boundary in a micrograph, an arrival time in a seismogram, or occupied bins in a GW time–frequency map. Specify the target before choosing the receptive field. A mask for power above a chosen injection threshold is a different target from support of a waveform in noise-free strain. With a soft target \(Y_{i,k}\) for class \(k\) at pixel \(i\), minimizing expected unweighted cross-entropy gives \(q_k(x)=E[Y_{i,k}\mid X=x]\). This follows by adding the nonnegative KL divergence from the conditional mean label to \(q\) to its entropy. Label widths and smoothing enter even at the population optimum.

**What a pixel can see.** A convolution reuses the same kernel at each location. For layer \(l\) with stride \(s_l\), dilation \(d_l\) and kernel width \(k_l\), the interval spanned by input pixels feeding one output has width \(R_l=R_{l-1}+(k_l-1)d_l J_{l-1}\), with \(J_l=s_lJ_{l-1}\), \(R_0=J_0=1\). Adjacent taps are separated by \(d_l J_{l-1}\) input pixels. Apply this recurrence separately along time and frequency, converting steps to seconds and hertz. It gives the span, including possible gaps. Repeated dilation 2 at unit stride and odd kernel size leaves one parity of sites invisible to an output. A weak one-bin track can fall in such a gap. Effective sensitivity within that span depends on the fitted weights.

An encoder pools or strides to see broad context. A U-Net decoder upsamples and concatenates earlier fine-resolution features for localization. A residual block adds a same-shape transformation \(F(x)\) to its input, giving Jacobian \(I+DF(x)\) and an identity path when \(F=0\). Concatenating U-Net features instead leaves their relative weights to a subsequent layer. Neither path restores high-frequency information absent from all inputs. Subsampling breaks exact single-pixel translation equivariance, and boundary padding can identify the window edge. Evaluate injected tracks at different offsets relative to both the stride grid and window edges. Translation in frequency can change detector noise and the physical track family. [Ronneberger et al., Fig. 1 and Secs. 2–3](https://arxiv.org/abs/1505.04597v1) · [He et al., Eq. \(1\)](https://arxiv.org/abs/1512.03385) · [Yu et al., Secs. 2 and 4, Fig. 4](https://arxiv.org/abs/1705.09914v1)

**Scientific transfer.** PhaseNet maps three-component traces sampled at 100 Hz to P, S and background scores, using truncated bell-shaped labels centered on analyst picks (width 0.1 s). The peak position and the width of such a map answer distinct questions. In particular a broad label can yield broad scores at precisely known times. In a GW spectrogram, state the pixel window, mask construction and whitening. Compare boundary or timing error on recovered injections, the fraction of all insertions recovered, and the number of clustered false events per unit exposure. A pixelwise softmax does not account for the maximization over times, sky directions or overlapping segments. A comparison with a track integrator needs the same input information and search-level operating point. [Zhu and Beroza, Figs. 4–5 and Table 1](https://arxiv.org/abs/1803.03211v1)

**Imbalance and loss.** Class weights \(w_k>0\) in cross-entropy change the population prediction to \(q_k=w_kp_k/\sum_j w_jp_j\) for true conditional label probabilities \(p_k\). Rare-boundary emphasis can be valuable even though its probabilities need recalibration. Location- and geometry-dependent weights require the full conditional moments \(E[wY_k\mid X]\). Dice overlap \(2\sum_i m_i\hat m_i/(\sum_i m_i+\sum_i\hat m_i)\) weights predicted mask extent globally, requires a convention for empty masks and is generally an improper probability score. Test whether splitting or joining two tracks changes astrophysical recovery at a common false-alarm rate. [U-Net, Eqs. \(1\)–(2)](https://arxiv.org/abs/1505.04597v1)

## Analysis workflows

- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [Evaluating a learned gravitational-wave event search at a calibrated false-alarm rate](methodology/ML-SEARCH.md)
