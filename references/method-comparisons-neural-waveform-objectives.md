# Which neural objective answers the waveform question?

For measured strain \(d\), waveform \(h\) and a fixed observation model, a single output image can represent incompatible scientific estimands. Choose the estimand before interpreting an improvement in the training loss.

| Training information | Population quantity under the stated assumptions | Diagnostic for GW use |
|---|---|---|
| A time–frequency mask or a labeled arrival at each bin, unweighted cross-entropy | Conditional mean of the label distribution, including any analyst timing kernel | Measure per-event timing/segmentation and false events per unit exposure after grouping contiguous bins. [PhaseNet](https://arxiv.org/abs/1803.03211v1) |
| Two aligned noisy views of the same signal, squared error, target noise conditionally centered given input | Conditional mean waveform in the target channel | Compare recovered amplitude and phase at fixed injected waveform, including weak signals that regression shrinks. [Noise2Noise](https://arxiv.org/abs/1803.04189v3) |
| Two binary mixtures with fixed component densities and unequal proportions | A monotone transform of the signal-to-noise likelihood ratio under population-optimal classification | Independently calibrate the final ranking, check that epoch or instrumentation cannot identify the sample label on its own. [CWoLa](https://arxiv.org/abs/1708.02949v3) |
| Simulated parameter–strain pairs under a prior and conditional flow log loss | Approximate \(p(\theta\mid d)\) for that generative model | Evaluate likelihood and proposal on posterior draws, inspect modes and weights before using evidence to compare physical hypotheses. [Dingo-IS](https://arxiv.org/abs/2210.05686v2) |

For a posterior equally divided between two opposite waveform phases, the squared-error optimal reconstruction is the zero waveform even if each individual posterior draw has large amplitude. A mask can still assign high probability to their common occupied bins. Phase ambiguity, amplitude reconstruction and evidence of an event therefore require different checks.
