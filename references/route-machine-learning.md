# Machine learning

What does the loss estimate and which detector population supports its use?

[Reconstruction and likelihood-ratio objectives](syntheses-learned-evidence-and-reconstruction.md)

[Transporting predictions across observing states](syntheses-what-a-population-shift-changes.md)

## [Position, symmetry and detector response in attention models](ML-ATTENTION-001.md)

Determine which waveform order an attention head can preserve and how a detector-response constraint affects reconstruction.

ML-ATTENTION-001 · transformer, attention mechanisms, self-attention, positional encoding, permutation equivariance, physics-informed learning, coherent decoder

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked

## [Information gain from requesting a scientific label](ML-BALD-001.md)

Separate label ambiguity from model disagreement when choosing data for human review or additional simulations.

ML-BALD-001 · BALD, active learning, epistemic information, predictive entropy

Prerequisites · [ML-PRED-VARIANCE-001](ML-PRED-VARIANCE-001.md)

Evidence · source_checked, derivation_checked

## [Joint information and redundant batches of candidate labels](ML-BATCH-ACQUIRE-001.md)

Count the label information shared across review candidates and identify conditions behind a greedy acquisition guarantee.

ML-BATCH-ACQUIRE-001 · BatchBALD, submodular acquisition, batch active learning, duplicate candidates

Prerequisites · [ML-BALD-001](ML-BALD-001.md)

Evidence · source_checked, derivation_checked

## [Blind-spot regression with correlated coefficient noise](ML-BLINDSPOT-001.md)

Use an orthogonality identity to decide which coordinates may supervise one another in unpaired denoising.

ML-BLINDSPOT-001 · Noise2Self, blind-spot architectures, masked regression, J-invariance

Prerequisites · [ML-DENOISE-001](ML-DENOISE-001.md)

Evidence · source_checked, derivation_checked

## [Nuisance-conditional calibration of neural detection statistics](ML-CFAR-001.md)

Distinguish equality of conditional score distributions from pooled FAR calibration and finite rare-tail evidence.

ML-CFAR-001 · CFARnet, CFAR, maximum mean discrepancy, rare-event calibration, neural detection statistic, weak signal detection, conditional false-alarm rate

Prerequisites · [ML-TRANSFER-001](ML-TRANSFER-001.md)

Evidence · source_checked, derivation_checked

## [Finite calibration and the resolution of conformal ranks](ML-CONFORMAL-001.md)

Derive an operating-point guarantee from exchangeability and determine when finite calibration forces an uninformative decision.

ML-CONFORMAL-001 · split conformal, exchangeable ranks, marginal coverage, outlier testing

Prerequisites · [ML-CFAR-001](ML-CFAR-001.md)

Evidence · source_checked, derivation_checked

## [Prediction sets under covariate and group shifts](ML-CONFORMAL-SHIFT-001.md)

Determine when reweighting can transport a prediction set and when the only guaranteed set includes every label.

ML-CONFORMAL-SHIFT-001 · importance-weighted conformal, Mondrian calibration, stratified coverage, support overlap

Prerequisites · [ML-CONFORMAL-001](ML-CONFORMAL-001.md)

Evidence · source_checked, derivation_checked

## [What a denoiser trained on noisy targets reconstructs](ML-DENOISE-001.md)

Derive the conditional mean target and check amplitude, phase and morphology transfer when exposures or detector channels differ.

ML-DENOISE-001 · denoising autoencoder, Noise2Noise, Noise2Astro, astronomical photometry, self-supervised denoising, weak-signal reconstruction, conditional mean

Evidence · source_checked, derivation_checked

## [Neural posterior proposals, evidence and missing modes](ML-FLOW-001.md)

Use conditional flows and importance weights to reason about posterior accuracy and uncertainty under a specified likelihood.

ML-FLOW-001 · normalizing flows, DINGO, neural posterior estimation, importance sampling, effective sample size, uncertainty estimation, simulation-based calibration

Prerequisites · [BAYES-EVID-001](BAYES-EVID-001.md)

Failure cases · [FAIL-PRIOR-RANK-001](FAIL-PRIOR-RANK-001.md), [FAIL-ML-SUPPORT-001](FAIL-ML-SUPPORT-001.md)

Evidence · source_checked, derivation_checked

## [Likelihood from a probability flow and its dependence on the density being modeled](ML-FLOW-DENSITY-001.md)

Use the divergence sign and terminal density to derive a model likelihood, then determine whether it is the density ratio required for detection.

ML-FLOW-DENSITY-001 · probability flow likelihood, continuous change of variables, instantaneous change of variables

Prerequisites · [ML-REVERSE-SDE-001](ML-REVERSE-SDE-001.md)

Evidence · source_checked, derivation_checked

## [Focal risk, class decisions and posterior odds](ML-FOCAL-001.md)

Distinguish the class decision recovered by focal loss from the conditional probability needed to interpret event odds.

ML-FOCAL-001 · focal loss, strictly proper scoring rules, probability calibration, class imbalance

Prerequisites · [ML-MIXTURES-001](ML-MIXTURES-001.md)

Evidence · source_checked, derivation_checked

## [Function-to-function regression with a Fourier neural operator](ML-FOURIER-OP-001.md)

Identify the signal directions in a Fourier operator layer, its translation symmetry and the distribution defining its error.

ML-FOURIER-OP-001 · neural operator, FNO, spectral convolution, operator learning

Prerequisites · [DSP-WINDOW-001](DSP-WINDOW-001.md)

Evidence · source_checked, derivation_checked

## [Equivariant group correlation and detector symmetries](ML-GROUP-CONV-001.md)

Identify the group action on measurement channels and the exact operation that preserves it in a convolutional network.

ML-GROUP-CONV-001 · group equivariant convolution, group correlation, intertwiner, symmetry representation

Prerequisites · [ML-MESSAGE-001](ML-MESSAGE-001.md)

Evidence · source_checked, derivation_checked

## [Conditioning a diffusion reconstruction on detector data](ML-GUIDANCE-001.md)

Distinguish the annealed observation likelihood from the clean-data likelihood and derive an exact Gaussian check for guided sampling.

ML-GUIDANCE-001 · conditional diffusion, likelihood guidance, inverse problem, posterior score

Prerequisites · [ML-REVERSE-SDE-001](ML-REVERSE-SDE-001.md)

Failure cases · [FAIL-CLEAN-GUIDE-001](FAIL-CLEAN-GUIDE-001.md)

Evidence · source_checked, derivation_checked

## [Learning a conditional variance and the attenuation of large residuals](ML-HETEROSKEDASTIC-001.md)

Derive what a Gaussian heteroscedastic loss estimates and why learned weighting can hide systematic signal loss.

ML-HETEROSKEDASTIC-001 · heteroscedastic regression, learned loss attenuation, Gaussian negative log likelihood

Prerequisites · [ML-TRANSFER-001](ML-TRANSFER-001.md)

Evidence · source_checked, derivation_checked

## [Observable likelihood ratios from latent simulation traces](ML-JOINTRATIO-001.md)

Identify the reference distribution under which regressing a latent likelihood ratio yields the marginal detector likelihood ratio.

ML-JOINTRATIO-001 · joint likelihood ratio, neural ratio estimation, ROLR, simulator traces

Prerequisites · [STAT-INFO-001](STAT-INFO-001.md)

Evidence · source_checked, derivation_checked

## [Identifiable class proportions under label shift](ML-LABELSHIFT-001.md)

Use a fixed detector classifier as a mixture measurement and diagnose when its confusion matrix destroys prevalence information.

ML-LABELSHIFT-001 · black-box shift estimation, confusion inversion, label shift, class prior correction

Prerequisites · [ML-TRANSFER-001](ML-TRANSFER-001.md)

Evidence · source_checked, derivation_checked

## [Residual, variational and diffusion models for waveform structure](ML-LATENT-001.md)

Distinguish a residual anomaly score, a variational bound and a synthetic diffusion denoiser before assigning physical significance.

ML-LATENT-001 · autoencoders, anomaly detection, variational autoencoder, VAE, ELBO, diffusion models, DDPM, generative waveform prior, score matching

Evidence · source_checked, derivation_checked

## [Mesh transfer and aliasing in a learned spectral operator](ML-MESH-001.md)

Determine which Fourier modes correspond to the same physical frequency when a field surrogate changes sampling resolution.

ML-MESH-001 · discretization transfer, zero-shot super-resolution, Fourier neural operator aliasing

Prerequisites · [ML-FOURIER-OP-001](ML-FOURIER-OP-001.md)

Evidence · source_checked, derivation_checked

## [Message passing with directed detector geometry](ML-MESSAGE-001.md)

Determine which network observables a finite-depth graph model can use and how detector relabeling acts on phase constraints.

ML-MESSAGE-001 · graph neural networks, message passing, instrument relabeling, graph readout

Prerequisites · [NET-PROJ-001](NET-PROJ-001.md)

Evidence · source_checked, derivation_checked

## [Weak supervision, label priors and changing detector populations](ML-MIXTURES-001.md)

Derive when mixture membership preserves likelihood-ratio ordering and when prior adjustment survives a domain shift.

ML-MIXTURES-001 · CWoLa, weakly supervised learning, prior shift, distribution shift, simulation-to-real transfer, rare-event classification, class imbalance

Prerequisites · [ML-TRANSFER-001](ML-TRANSFER-001.md)

Evidence · source_checked, derivation_checked

## [When orbit pooling preserves a detection statistic](ML-ORBIT-001.md)

Distinguish a known exact symmetry, marginalization over a nuisance group and a maximum over transformations.

ML-ORBIT-001 · invariant pooling, orbit pooling, nuisance group, group averaging

Prerequisites · [ML-GROUP-CONV-001](ML-GROUP-CONV-001.md)

Evidence · source_checked, derivation_checked

## [Predictive variance under measurement noise and uncertain network weights](ML-PRED-VARIANCE-001.md)

Decompose a posterior predictive distribution and identify what disagreement can establish about uncertainty.

ML-PRED-VARIANCE-001 · epistemic uncertainty, aleatoric uncertainty, posterior predictive variance, dropout uncertainty

Prerequisites · [ML-HETEROSKEDASTIC-001](ML-HETEROSKEDASTIC-001.md)

Evidence · source_checked, derivation_checked

## [Positive-unlabelled risk and the cost of biased signal labels](ML-PU-001.md)

Derive classification risk from positives and a mixture and expose which selection assumptions prevent an astrophysical interpretation.

ML-PU-001 · positive-unlabelled learning, nnPU, nonnegative empirical risk, selection bias

Prerequisites · [ML-MIXTURES-001](ML-MIXTURES-001.md)

Evidence · source_checked, derivation_checked

## [Scale-dependent anchor assignment and multiresolution event selection](ML-PYRAMID-001.md)

Translate anchor matching into a duration-bandwidth acceptance region before attributing sensitivity to a multiscale model.

ML-PYRAMID-001 · feature pyramid networks, anchor assignment, intersection over union, dense detection, multiscale receptive fields

Prerequisites · [ML-SEGMENT-001](ML-SEGMENT-001.md)

Evidence · source_checked, derivation_checked

## [Reverse diffusion and deterministic probability flow](ML-REVERSE-SDE-001.md)

Distinguish two dynamics with matching one-time densities and specify the marginal score and time convention they require.

ML-REVERSE-SDE-001 · score-based SDE, reverse diffusion, probability flow ODE, Fokker–Planck

Prerequisites · [ML-LATENT-001](ML-LATENT-001.md)

Failure cases · [FAIL-CLEAN-GUIDE-001](FAIL-CLEAN-GUIDE-001.md)

Evidence · source_checked, derivation_checked

## [Data-dependent simulation-based calibration ranks](ML-SBC-001.md)

Construct a diagnostic that can detect a posterior estimator which ignores the measured strain.

ML-SBC-001 · posterior ranks, simulation-based calibration, SBC, joint likelihood diagnostic

Failure cases · [FAIL-PRIOR-RANK-001](FAIL-PRIOR-RANK-001.md)

Evidence · source_checked, derivation_checked

## [Local score compression and information hidden in a simulator](ML-SCORE-001.md)

Project a complete-data score into the detector observables and determine which first-order parameter changes it can distinguish.

ML-SCORE-001 · SALLY, SALLINO, score compression, missing information, neural sufficient statistics

Prerequisites · [INFO-METRIC-001](INFO-METRIC-001.md)

Evidence · source_checked, derivation_checked

## [Spatial context, temporal localization and dense labels](ML-SEGMENT-001.md)

Choose the receptive field, target mask and calibrated event statistic for multiscale weak-feature localization.

ML-SEGMENT-001 · convolutional neural network, CNN, U-Net, PhaseNet, residual network, dilated convolution, receptive field, multiscale feature extraction, image segmentation, Dice loss, class imbalance

Prerequisites · [ML-TRANSFER-001](ML-TRANSFER-001.md)

Evidence · source_checked, derivation_checked

## [Permutation symmetry and latent dimension for a varying detector set](ML-SET-001.md)

Distinguish a valid symmetry of instrument records from a pooling operation that discards network geometry.

ML-SET-001 · Deep Sets, sum pooling, cardinality, permutation-invariant networks

Prerequisites · [ML-ATTENTION-001](ML-ATTENTION-001.md)

Evidence · source_checked, derivation_checked

## [Skeleton overlap for thin transient masks](ML-SKELETON-001.md)

Relate a centerline-based segmentation loss to connectivity and identify the physical measurements it omits.

ML-SKELETON-001 · clDice, centerline Dice, soft skeleton, topology preserving segmentation

Prerequisites · [ML-SEGMENT-001](ML-SEGMENT-001.md)

Evidence · source_checked, derivation_checked

## [Linear state-space sequence layers as causal convolutions](ML-STATE-FILTER-001.md)

Read a learned sequence model as a causal filter to identify memory, initial-condition and boundary assumptions.

ML-STATE-FILTER-001 · structured state space, S4, linear recurrence, impulse response

Prerequisites · [DSP-WHITEN-001](DSP-WHITEN-001.md)

Evidence · source_checked, derivation_checked

## [Sampling interval, stability and hidden transients in a state-space network](ML-STATE-POLE-001.md)

Derive how discretization moves continuous poles and why stable eigenvalues alone cannot exclude transient glitch amplification.

ML-STATE-POLE-001 · bilinear discretization, state-space stability, non-normal transient, memory length

Prerequisites · [ML-STATE-FILTER-001](ML-STATE-FILTER-001.md)

Evidence · source_checked, derivation_checked

## [Calibrating a learned transient ranking across populations](ML-TRANSFER-001.md)

Evaluate a trigger re-ranking at fixed background rate and distinguish morphology transfer, trigger recovery and population weighting.

ML-TRANSFER-001 · cWB XGBoost, selection function, train-test leakage, distribution shift, sensitive distance

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Evidence · source_checked, derivation_checked, numerical_tested

## [Physical symmetries in contrastive representations](ML-VIEWS-001.md)

Design positive pairs and distinguish location equivariance from invariance when learning weak-signal features.

ML-VIEWS-001 · SimCLR, self-supervised learning, contrastive learning, representation learning, augmentation, NT-Xent, equivariance and invariance

Evidence · source_checked, derivation_checked
