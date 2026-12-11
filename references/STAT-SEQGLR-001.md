---
id: "STAT-SEQGLR-001"
title: "A sequential GLR for unknown onset and amplitude"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Profile a shared parameter over each candidate segment and quantify the role of window length, independent training and continuous monitoring."
aliases: ["sequential generalized likelihood ratio", "window-limited CUSUM", "scan statistic", "unknown postchange mean"]
prerequisites: ["STAT-CUSUM-001", "STAT-MATCH-001"]
related_concepts: ["STAT-SHIRT-001", "STAT-TRIALS-001"]
sources: ["PAPER-VEERAVALLI-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# A sequential GLR for unknown onset and amplitude

For a known prechange law and postchange family \(f_\eta\), use the same \(\eta\) across the entire proposed interval. A window of \(w\) samples gives the live score
\[
 G_t=\max_{\max(1,t-w+1)\le k\le t}\sup_{\eta}\sum_{j=k}^t\log[f_\eta(X_j)/f_0(X_j)] .
\]
An alternative is to integrate the product likelihood over a proper prior on \(\eta\), once for the interval. Integrating or maximizing a fresh value at each sample admits a different signal family. An unknown prechange law needs independent estimation or an explicit joint likelihood, including the distribution of any training data. [Veeravalli & Banerjee, v1, §VI.A, discussion of GLR and window-limited procedures](https://arxiv.org/abs/1210.5552v1)

**A real Gaussian calculation.** At fixed \(k,t\), suppose independent real samples have calibrated unit variance and a shared unknown mean \(a\ge0\). Write \(m=t-k+1\) and \(S=\sum_{j=k}^t X_j\). The segment log ratio \(aS-ma^2/2\) is a concave quadratic maximized at \(a=S_+/m\). Hence \(2G_{k,t}=S_+^2/m\). In pure noise at a fixed interval its law has half its probability at zero and half a \(\chi^2_1\) law. At a fixed end time, standardized sums for nested lengths \(m\le m'\) have correlation \(\sqrt{m/m'}\), by their shared \(m\) samples. This correlation survives even if the original samples were independent. Maximizing over lengths, repeatedly monitoring end times and reporting a stopped candidate invalidate a fixed-interval calibration. Cumulative sums give all interval sums in constant time per candidate, \(O(w)\) per step, with no strain-unit ambiguity after whitening.

A short window caps the duration of coherent evidence. With an exactly constant mean, a window of \(w\) gives a maximum fixed-segment expected *true* log ratio of \(wa^2/2\), however long the change persists. Increasing the window also admits more correlated null candidates and older prechange states. Compare choices by mean no-change run length, by crossing probability by a fixed horizon, or by probability of timely detection for a specified duration law. A chirping signal with rapidly alternating phase has small block mean even at appreciable total whitened energy. In that case the shared-mean alternative is inadequate. A deterministic phase template or a defensible stochastic model would specify a different per-segment likelihood, which needs its own monitoring calibration.
