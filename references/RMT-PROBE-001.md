---
id: RMT-PROBE-001
title: An independent residual certificate for an approximate basis
domain: cross-disciplinary
status: source-reviewed
summary: Use out-of-sketch probes to certify matrix approximation and distinguish
  that probability from a scientific false-alarm probability.
aliases:
- a posteriori residual
- Gaussian test vectors
- operator norm certificate
- adaptive range finding
prerequisites:
- RMT-RANGE-001
related_concepts:
- STAT-TRIALS-001
sources:
- PAPER-HALKO-RANGE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# An independent residual certificate for an approximate basis

Let \(B=(I-QQ^T)A\) be the residual **after** forming the approximate basis of a real matrix. For \(r\) independent standard Gaussian probe vectors \(\omega_i\), independent of \(B\), and \(\alpha>1\), with probability at least \(1-\alpha^{-r}\),
\[
\|B\|_{\rm op}\le \alpha\sqrt{2/\pi}\max_{i\le r}\|B\omega_i\|.
\]
This measures the worst error for any unit-norm model coefficient vector. In particular it controls the absolute squared SNR lost by compression of \(Ah\) for bounded \(\|h\|\) when \(A\) maps to whitened measurements. It does not bound fractional loss for near-null responses without an additional lower bound. [Halko, Martinsson and Tropp, Lemma 4.1 and Eq. (4.3)](https://arxiv.org/abs/0909.4061v2)

A direct derivation takes a top singular vector \(v\) of \(B\). For any probe, \(\|B\omega_i\|\ge\|B\|_{\rm op}|v^T\omega_i|\) and \(v^T\omega_i\) is standard normal conditional on \(B\). The mass inside \([-a,a]\) is at most \(\sqrt{2/\pi}\,a\). Set \(a=\sqrt{\pi/2}/\alpha\) and multiply the probabilities of \(r\) independent failures. Using the vectors that produced \(Q\) gives \(B\Omega=0\) identically, even for an arbitrarily large nonzero residual on other directions. This failure is exact, with no numerical precision issue.

Draw fresh probes conditional on the fitted basis and apply \(A\) and the orthogonal complement to them. Record the sketch randomness when interpreting the certificate. If a sequence of bases is repeatedly accepted or rejected using a fresh certificate at each attempt, budget a total failure probability over the stopping decisions, or apply the source's specifically analyzed adaptive procedure. The probe probability is over numerical sketch randomness. A GW noise false alarm concerns repeated strain records and a complete detection rule. The same number cannot be substituted for both even if both use Gaussian variables.

[Inspected source edition](https://arxiv.org/abs/0909.4061v2)
