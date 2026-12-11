---
id: "STAT-ACE-001"
title: "Scale invariance and shape mismatch in adaptive coherence"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Separate primary and secondary noise levels in a fixed-subspace test and determine exactly which heterogeneity an angular statistic absorbs."
aliases: ["adaptive coherence estimator", "adaptive cosine estimator", "ACE", "partially homogeneous environment", "CFAR ASD"]
prerequisites: ["STAT-KELLY-001", "PROB-SCATTER-001"]
related_concepts: ["NET-PROJ-001", "PROB-ADAPT-001"]
sources: ["PAPER-KRAUT-SCHARF-1999"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Scale invariance and shape mismatch in adaptive coherence

In \(D\) proper-complex channels let the primary measurement be \(y=Fa+n\), with zero mean under the null. The independent secondary vectors have common covariance \(C\succ0\) and their scatter is \(S\succ0\); the primary noise covariance is \(\gamma C\), with unknown \(\gamma>0\). The full-rank fixed signal matrix \(F\in\mathbb C^{D\times r}\) may include response phases at a specified sky. For \(0<r<D\), fit \(a\) in the secondary metric. If \(L L^H=S, x=L^{-1}y, A=L^{-1}F\), define
\[
 T=\frac{x^H P_A x}{x^Hx},\qquad P_A=A(A^HA)^{-1}A^H .
\]
For \(r=1\) this is squared adaptive cosine. For the Gaussian primary/secondary experiment Kraut and Scharf derive a GLRT monotone in this statistic by maximizing the joint likelihood, including separate scales. Using an SVD for \(P_A\) avoids normal equations. \(T\) has no units and is invariant to arbitrary nonzero scalar rescaling of the primary or common scalar rescaling of all training columns. Kelly's fixed-scale GLRT retains the relative primary energy. A common invertible change of detector coordinates in \(y,F,S\) leaves both energies unchanged when the scatter transforms by congruence. Wishart training makes the null nuisance-free after averaging over training under the homogeneous-shape model. Conditioning on a particular random scatter leaves dependence on its realized orientation relative to the true covariance. [Kraut & Scharf, 1999, pp. 2539–2541, Eqs. (15)–(27)](https://doi.org/10.1109/78.782198)

**A sharp counterexample.** Use the independently known secondary shape \(S=I_2\) and \(F=e_1\). For primary shape \(\operatorname{diag}(c,1)\), write \(T=cE_1/(cE_1+E_2)\) with independent unit exponentials. For \(0<t<1\), conditioning on \(E_2\) gives
\[
 P(T>t)=\frac{c(1-t)}{c(1-t)+t}.
\]
At \(t=0.99\) the nominal one-percent tail at \(c=1\) rises to one half at \(c=99\). A primary scalar multiplies both exponentials and cancels. Anisotropy stays even with unlimited training. With matched known shape and fixed rank \(r\), orthogonal gamma energies give \(T\sim\mathrm{Beta}(r,D-r)\) in proper-complex noise. Replacing that shape by a finite independent fit changes the law; inserting the scored vector in the fit changes it again. As \(r=D\), the ratio equals one almost surely and loses all discrimination.

A ridge \(S+\lambda I\) in a prescribed channel metric fails general congruence equivariance and, for fixed dimensional \(\lambda\), even rescaling every secondary vector changes the shape of the regularized matrix. A trace-scaled ridge restores common scalar equivariance but still privileges the chosen channel metric. Robust angular fitting can protect against secondary radial outliers, subject to existence and training assumptions. Neither strategy recovers an unknown change of primary shape without additional measurements or restrictions. These analytical results separate scalar mismatch, background-shape drift and random training uncertainty. The primary false-alarm curve has not been measured in detector data.
