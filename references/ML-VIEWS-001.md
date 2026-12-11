---
id: ML-VIEWS-001
title: Physical symmetries in contrastive representations
domain: machine-learning
status: analytically-checked
summary: Design positive pairs and distinguish location equivariance from invariance when learning weak-signal features.
aliases:
- SimCLR
- self-supervised learning
- contrastive learning
- representation learning
- augmentation
- NT-Xent
- equivariance and invariance
prerequisites: []
related_concepts:
- ML-SEGMENT-001
- ML-ATTENTION-001
sources:
- PAPER-CHEN-2020
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Physical symmetries in contrastive representations

A self-supervised target derives from the observation or a known transformation. It can supply many labels while asking the wrong physical question. For two views \(x_i,x_j\) of one underlying example, let \(u_i\) be the unit-normalized projection of an encoder output. For \(2N\) views in a minibatch, SimCLR minimizes the sum of directed losses
\[
\ell_{ij}=-u_i^Tu_j/\tau+\log\!\sum_{k\ne i}\exp(u_i^Tu_k/\tau).
\]
Here \(\tau>0\) is dimensionless. The partner appears once in the denominator. The other \(2N-2\) views are negatives, even if some have the same physical morphology. A projection head can absorb loss-specific information. Its input representation is what the paper uses for downstream prediction. A constant embedding incurs \(\log(2N-1)\) per pair. If both positives and negatives share only off-source noise fingerprints, a low loss may reflect recognition of the originating strain segment. [Chen et al., Sec. 2, Eq. (1), Algorithm 1 and Sec. 4.2](https://arxiv.org/abs/2002.05709v3)

**Choose the transformations by the target.** A ranking invariant to a common time translation may suit a search over arrival time. A time-localizing map needs equivariance, \(f(T_\delta x)=T_\delta f(x)\), so a shift of the injection moves the predicted peak. Independent shifts of different detectors alter relative delays and can destroy sky information. Random amplitude scaling of normalized single-detector series suppresses a clue for distance estimation and a ratio relevant to network consistency. An exact invariant representation \(u(Tx)=u(x)\) cannot support a deterministic head that distinguishes \(x\) and \(Tx\). This is an identifiability restriction independent of architecture. Trained contrastive projections need only approximately obey the imposed invariance. Causal transformations of source parameters should change the target consistently through the detector response.

**A weak signal paired twice.** If positive views share the same simulated waveform but independent noise and instrument states, recognizing nuisance fingerprints becomes more difficult. In the zero-amplitude limit the two views lose their common waveform information. Pairing two random crops of the same real noise creates a different objective. A proposed GW transfer should report what was shared, the signal-to-noise range, how time-overlap and repeated injections were isolated across folds, and how embeddings are used downstream. Compare to a frozen supervised model and an analytic coherent score with both trained decisions fixed before FAR evaluation. ImageNet linear-probe accuracy provides evidence about image representations. It gives no background exposure for a strain search. [Chen et al., Secs. 3–5](https://arxiv.org/abs/2002.05709v3)
