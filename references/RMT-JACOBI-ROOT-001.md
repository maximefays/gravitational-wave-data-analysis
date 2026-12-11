---
id: RMT-JACOBI-ROOT-001
title: A two-scatter greatest-root test with common unknown covariance
domain: cross-disciplinary
status: source-reviewed
summary: Identify a scale-free extremal test for a covariance departure over all fitted
  directions.
aliases:
- Jacobi ensemble
- double Wishart
- greatest root
prerequisites:
- PROB-WISHART-PRECISION-001
related_concepts:
- RMT-CCA-NULL-001
- RMT-WISHART-UPPER-001
sources:
- PAPER-JOHNSTONE-JACOBI
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# A two-scatter greatest-root test with common unknown covariance

Suppose \(A\sim W_p(C,m)\) and \(B\sim W_p(C,k)\) are independent central real Gaussian scatters, \(C\succ0,m\ge p,k\ge1\). Under a shared covariance, maximizing the apparent excess along a direction gives \(L=\max_{v\ne0} v^TBv/(v^TAv)\). The bounded form \(\theta=L/(1+L)\) solves \(\det[B-\theta(A+B)]=0\) at its greatest root. Multiplying both scatters by the same nonsingular congruence leaves the roots fixed. Thus \(C\) drops out exactly; unequal exposure counts still enter the distribution. If comparing normalized covariances, the ratio of \(B/k\) to \(A/m\) is \((m/k)L\). Under the scalar null \(\theta\sim{\rm Beta}(k/2,m/2)\) because the independent chi-squared scatters share a scale.

For real even \(p\to\infty\), \(m,k\to\infty\), \(\lim\min(p,k)/(m+k)>0\) and \(\lim p/m<1\), Johnstone (v2, §1.1, Theorem 1) obtains an \(F_1\) pivot for \(W=\log[\theta/(1-\theta)]\). With \(D=m+k-1\), let \(\sin^2(\gamma/2)=(\min(p,k)-1/2)/D\), \(\sin^2(\phi/2)=(\max(p,k)-1/2)/D\), both angles in \((0,\pi)\). Center \(W\) at \(2\log\tan[(\phi+\gamma)/2]\) and divide by \([16/(D^2\sin^2(\phi+\gamma)\sin\phi\sin\gamma)]^{1/3}\). This double-scatter pivot uses different centering and fluctuations from a single white Wishart upper edge.

A comparison of two predeclared detector epochs tests common covariance through their most different variance direction. A change in astrophysical event rate, a line appearing in one epoch, a changed whitening filter and a varying instrumental scale can all break the same null. Choosing the epoch split from the data creates a scan. If \(A=B\) through identical samples, every root is \(1/2\) wherever the scatter is invertible, irrespective of how well either marginal scatter resembles a Wishart distribution. The independence assumption therefore enters before any large-dimensional approximation.

[Inspected publication](https://arxiv.org/abs/0803.3408v2)
