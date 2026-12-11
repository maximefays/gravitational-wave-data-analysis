---
id: STAT-SUBSPACE-001
title: Detecting a signal subspace in deterministic interference
domain: cross-disciplinary
status: verified
summary: Profile the same nuisance mean under both hypotheses, count the remaining signal directions, and calibrate the statistic for a known noise level or a fitted scalar variance.
aliases: [matched subspace detector, interference rejection, nested linear models, partial F-test]
prerequisites: [STAT-GAUSS-001]
related_concepts: [NET-PROJ-001, NET-RANK-001, CW-FSTAT-001, STAT-TRIALS-001, PROB-ADAPT-001]
sources: [PAPER-SCHARF-FRIEDLANDER-1994]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Detecting a signal subspace in deterministic interference

Which part of a candidate waveform adds information once an interference model can fit the data? Consider one fixed measurement column \(d\) of length \(N\). Under \(H_0\) the mean is \(Jb\). Under \(H_1\) it is \(Jb+Fh\). Both hypotheses fit unrestricted nuisance coefficients \(b\), and the alternative fits unrestricted signal coefficients \(h\). The designs and the positive-definite covariance shape \(C_0=LL^H\) are specified in advance. Use \(C=\sigma^2 C_0\), with \(C_0\) in squared coefficient units and \(\sigma\) a dimensionless scale. Scharf and Friedlander use real data and call the signal and interference designs \(H\) and \(S\). The proper-complex extension below applies when the fitted coefficients are complex and the noise pseudo-covariance vanishes. [Scharf & Friedlander, Secs. II–III and VII–VIII](https://doi.org/10.1109/78.301849)

Whiten \(x=L^{-1}d,\ B=L^{-1}J,\ A=L^{-1}F\). Let \(V\) have orthonormal columns spanning \(\mathrm{col}(B)^\perp\). Minimizing over \(b\) for any given \(h\) leaves \(\|V^H(x-Ah)\|^2\). Thus the effective data and response are \(z=V^Hx,\ M=V^HA\). If \(U\) spans \(\mathrm{col}(M)\) with orthonormal columns, define
\[
E=\|U^Hz\|^2,\qquad R=\|(I-UU^H)z\|^2,\qquad
r=\mathrm{rank}(M),\quad v=N-\mathrm{rank}(B)-r.
\]
The two minimized residual sums of squares are \(E+R\) and \(R\). A change in the nuisance mean leaves both unchanged. A signal in the nuisance span gives \(r=0\) if its entire design lies there. Partial overlap removes only the shared directions. These overlap cases extend the independent-column assumption in the paper.

| Noise model | Statistic at a fixed design | Noise-only law |
|---|---|---|
| Known \(\sigma^2\), real | \(2\log\Lambda=E/\sigma^2\) | \(\chi^2_r\) |
| Known \(\sigma^2\), proper complex | \(2\log\Lambda=2E/\sigma^2\) | \(\chi^2_{2r}\) |
| Unknown scalar \(\sigma^2\), real | \((E/r)/(R/v)\) | \(F_{r,v}\) |
| Unknown scalar \(\sigma^2\), proper complex | \((E/r)/(R/v)\) | \(F_{2r,2v}\) |

For the ratio rows require \(r,v>0\). The two energies decompose independent Gaussian coordinates. Under an in-model signal the numerator is noncentral, with \(\lambda=\|Mh\|^2/\sigma^2\) for real data and twice that for proper complex data. The denominator remains central. Profiling a common unknown scale gives a likelihood ratio monotone in \((E+R)/R\). The raw energy ratio \(E/R\) requires the factor \(v/r\) to use standard \(F\) quantiles. If \(v=0\), the alternative fits the data exactly and profiling the variance drives it to zero. If a direction and its polarity are specified in advance, the sign of its real matched-filter output matters. A squared energy also accepts the opposite polarity.

**Compute and check.** Factor the covariance once and solve for all data and design columns in its metric. An SVD of \(B\) supplies \(V\). In the reduced coordinates, NET-PROJ-001 with identity covariance computes \(E\) and \(R\). Set the retained rank relative to a documented noise and response scale. Near complete overlap, a relative cutoff based solely on the largest singular value of the residualized design can promote roundoff to a signal mode. When \(B\) is empty, the known-scale result reduces directly to the network projector. When covariance shape is learned from finite training data, PROB-ADAPT-001 gives the rank-one null laws for independent and inclusive covariance training. Searching the sky or choosing nuisance directions from the same data also needs its own calibration.

REVIEW-SUBSPACE-001 derives the translation from the published equations. VAL-SUBSPACE-001 tests it on fixed designs in synthetic Gaussian noise. Applying a listed threshold to an instrumental glitch population or a search maximum requires separate evidence.
