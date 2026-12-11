---
id: "STAT-SHIRT-001"
title: "Bayesian change times and the Shiryaev–Roberts limit"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Distinguish posterior odds, the zero-hazard rescaled recursion and the false-alarm risks appropriate to each stopping rule."
aliases: ["Shiryaev posterior odds", "geometric hazard", "Shiryaev–Roberts", "Pollak delay"]
prerequisites: ["STAT-CUSUM-001"]
related_concepts: ["BAYES-EVID-001", "STAT-SEQGLR-001"]
sources: ["PAPER-VEERAVALLI-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Bayesian change times and the Shiryaev–Roberts limit

Let the first changed sample \(\nu\ge1\) have independent geometric hazard \(h\in(0,1)\). For fully specified iid pre- and post-change laws write \(L_t=f_1(X_t)/f_0(X_t)\). If \(O_t=P(\nu\le t\mid X_{1:t})/P(\nu>t\mid X_{1:t})\) and \(O_0=0\), propagating the survival probability through the hazard gives predictive odds \((O_{t-1}+h)/(1-h)\). The observation then gives
\[
 O_t=L_t(O_{t-1}+h)/(1-h).
\]
Thresholding these odds is optimal for the classical Bayesian delay versus false-alarm problem under the model. At an almost surely finite stopping time \(T\), the prior-averaged probability of a premature alarm is \(P(T<\nu)=E[1/(1+O_T)]\). Consequently a cut \(O_T\ge(1-\alpha)/\alpha\) is sufficient for prior-averaged false-alarm probability at most \(\alpha\); overshoot can make the bound conservative. It does not bound the probability of some eventual alarm under eternal noise. [Veeravalli & Banerjee, v1, §III, Eqs. (10)–(23)](https://arxiv.org/abs/1210.5552v1)

**A singular limit with a different criterion.** Divide by \(h\) before sending \(h\downarrow0\). The statistic \(R_t=\lim O_t/h\) at fixed \(t\) satisfies \(R_0=0,\ R_t=(1+R_{t-1})L_t\). Expanding gives \(R_t=\sum_{k=1}^t\prod_{j=k}^t L_j\), a sum over possible onsets. Under the null \(E_\infty[L_t|\mathcal F_{t-1}]=1\), so \(R_t-t\) is a martingale. This calculation identifies the average accumulation from constantly admitting new onsets. It does not turn \(R_t\) into finite-probability posterior odds. The ordinary SR rule starts at zero; an initial distribution chosen to equalize conditional delays gives the distinct SRP construction. Pollak measures the worst over deterministic onsets of average delay *given survival* to that onset, whereas Lorden also takes an essential supremum over prechange histories. Neither conditions on a prior arrival-time distribution. [Veeravalli & Banerjee, v1, §IV.A, Algorithms 3–4](https://arxiv.org/abs/1210.5552v1)

A known on-source window or a partner instrument alert changes the onset prior. A learned per-sample hazard can enter this recursion only as a predictable conditional model for occurrence, with a matching observation likelihood. If every LR equals one, the posterior odds grow as \((1-h)^{-t}-1\): the mere passage of time increases the prior probability of a change before now. An eventual threshold crossing can therefore occur without informative strain. Reporting the posterior probability of an astrophysical transient requires a credible astrophysical arrival and persistence model. This control is an independent derivation.
