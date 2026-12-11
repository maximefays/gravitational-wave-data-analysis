---
id: "NET-NULL-001"
title: "Null streams and the residual consistency statistic"
domain: "network-analysis"
status: "pilot"
summary: "Construct independent null coordinates and quantify signal leakage from geometry, timing or calibration mismatch."
aliases: ["left null space","null energy","residual chi-square"]
prerequisites: ["NET-PROJ-001"]
related_concepts: ["NET-RANK-001","BURST-VETO-001"]
sources: ["PAPER-CHATTERJI-2006"]
verification: {"source_checked":true,"derivation_checked":true,"numerical_tested":true,"real_data_tested":false}
---

# Null streams and the residual consistency statistic

Let \(U_\perp\in\mathbb C^{D\times(D-r)}\) complete the whitened response basis to a unitary matrix. The null streams \(z=U_\perp^Hx\) reject every in-span signal because \(U_\perp^H A=0\). The basis choice is arbitrary but \(Q=U_\perp U_\perp^H=I-P\) and \(E_n=\|z\|^2\) are invariant under rotations among null coordinates. In three sites with two independent **real, time-aligned** response columns, their normalized cross product spans the null space. A complex response generally needs a Hermitian construction.

For known covariance, unit proper Gaussian noise and a fixed model, \(2E_n\sim\chi^2_{2(D-r)}(2\|Q\mu\|^2)\); \(P x\) and \(Q x\) have independent noise because their cross covariance vanishes and they are jointly proper Gaussian. At the correct response \(Q\mu=0\), regardless of signal strength. With calibration error \(\delta A\) the surviving mean is \(Q\,\delta A\,h\). Its energy grows quadratically with signal amplitude. A veto cut on an unmodeled leakage floor can reject loud astrophysical events. Add independent-bin degrees of freedom only when independence holds.

Evaluate projected coordinates explicitly for stable small residuals. The identity \(E_n+E_s=\|x\|^2\) provides a test; direct subtraction can lose significant digits. If \(r=D\), the null vector has zero length and its energy is identically zero at every amplitude. Conversely, an aligned two-site response proportional to \((1,1)^T\) has null coordinate \((x_1-x_2)/\sqrt2\). The one-site case \((x_1,x_2)=(a,0)\) leaves half of its power in this null, independent of \(a\)'s phase. An environmental transient proportional to \((1,1)^T\) cancels perfectly.

**Provenance and checks.** II.B–D, Eqs. (15)–(20), (24), (26)–(28), pp. 4–6 and II.E describe nulling and calibration. The mismatch noncentrality and covariance argument are independent derivations. VAL-NET-001 compares residual distributions under noise and matched injections using the same noise draws. Equality of those two empirical distributions is expected. Neither establishes the measured glitch background of any observatory. [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)

## Analysis workflows

- [Review a third-generation detector sensitivity claim](methodology/3G-MOCK-CHALLENGE.md)
