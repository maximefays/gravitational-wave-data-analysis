---
id: BURST-GRAPH-001
title: Detecting weak tracks with a graph of admissible burst morphologies
domain: burst-searches
status: source-grounded
summary: Use a longest-path recursion to cluster pixels with a morphology prior and calibrate the later coherent network ranking separately.
aliases: [dynamic programming, coherent WaveBurst, Wavegraph, graph-based clustering, path-integrated statistic, extended structure, weak track detection]
prerequisites: [TF-ATOMS-001, NET-PROJ-001]
related_concepts: [BURST-TRACK-001, BURST-CONSISTENCY-001, STAT-TRIALS-001, TF-HOUGH-001]
sources: [PAPER-BACON-2018]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Detecting weak tracks with a graph of admissible burst morphologies

A waveform family can constrain **which** time–frequency–scale pixels should co-occur without fixing their carrier phases. Bacon et al. map sparse multiresolution representations of simulated compact binaries to nodes and join nodes ordered in time. Shared nodes merge paths into a directed acyclic graph. A graph assembled from a finite bank can admit recombinations and miss an astrophysical morphology outside its support. Freeze the graph and its alignment conventions before measuring the search background. [Bacon et al., arXiv v4, §III](https://arxiv.org/abs/1805.04023v4)

For each candidate pixel the source first adds site powers maximized over allowed arrival delays, \(E_p=\sum_I\max_{\Omega}|w_I(t_p-\tau_I(\Omega),f_p,M_p)|^2\), with \(w_I\) real whitened wavelet coefficients and \(M_p\) the resolution. Define \(s_p=E_p-\lambda\,\mathrm{median}_t E(t,f_p,M_p)\) to temper systematic accumulation on long paths. The sitewise maxima may occur at **different sky directions**. Thus a large proxy can be produced by time-shifted glitches. The selected cluster is passed to coherent cWB reconstruction, which evaluates allowed detector responses at common skies and uses coherent and residual energies. In X-Pipeline a loud-pixel cluster and event-level coherent/incoherent energy comparisons play a different role. In STAMP seedless searches accumulated directed cross power can itself be the track ranking. Specify which stage a reported path value belongs to. [Bacon et al., Eqs. (1)–(4)](https://arxiv.org/abs/1805.04023v4)

For a fixed start set and additive weights, the best score ending at \(v\) obeys \(D(v)=s_v+\max_{u\to v}D(u)\). Initialize allowed starts with \(s_v\) (also consider an incoming path if starts may be internal), and take the maximum over allowed ends. Unreachable nodes have value \(-\infty\). Keeping predecessor pointers reconstructs one maximizing path with \(O(|V|+|E|)\) operations per alignment. This follows by removing the last node of an optimal path. A soft transition penalty can be added inside the maximization if it depends only on the edge. For a ratio such as sum divided by \(\sqrt{\text{length}}\), the best prefix need not be the best sum-only prefix unless lengths are fixed. Track length in the state or use a justified alternative objective.

Weak individually subthreshold contributions can add along a path if the candidate-generation stage retains them. Overlapping paths share pixels, and maximizing over starts, lengths, scales and delays selects large noise excursions. A fixed-path mean and variance cannot determine the search tail. A background must repeat the same graph traversal, upstream thresholding and downstream rankings. The 2018 comparison used two BBH mass ranges in colored Gaussian noise. A real-detector follow-up evaluates an additional amplitude-profile veto. Sensitivity for an unanticipated irregular burst remains a separate question. [Bacon et al., §IV](https://arxiv.org/abs/1805.04023v4) · [Gayathri et al., real-noise extension](https://arxiv.org/abs/1907.10851v2)
