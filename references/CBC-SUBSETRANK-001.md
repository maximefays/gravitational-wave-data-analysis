---
id: "CBC-SUBSETRANK-001"
title: "Likelihood ranking with detector participation and censored SNRs"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Use the identities of operating and triggered instruments as part of a candidate's mark while integrating over shared source geometry."
aliases: ["GstLAL likelihood ratio", "detector subset", "censored network triggers"]
prerequisites: ["STAT-DECISION-001", "CBC-BANDCHI-001"]
related_concepts: ["BURST-RANGE-001", "NET-PROJ-001"]
sources: ["PAPER-CANNON-2015-RANK"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Likelihood ranking with detector participation and censored SNRs

Consider a search producing discrete candidates with detector subset \(I\), observed SNR and consistency marks \(x_I\), intrinsic template class \(b\) and contemporaneous sensitivities \(H\). A generative likelihood ratio compares the same marks under astrophysical and noise trigger processes. Under signal, one latent distance, inclination, sky and polarization generate expected SNRs at all sites. Even independent detector noise conditional on that source produces dependent SNRs after marginalization. For example, given a common intrinsic amplitude \(A\) and equal known responses, ideal means in two sites are both \(A\). Independently drawing \(A\) at each site would assign spurious probability to strongly incompatible amplitude ratios.

In an illustrative independent-threshold model with site thresholds \(q_a\), the signal density for exactly \(I\) integrates \(p(\theta|b)\prod_{a\in I}p(x_a|\theta,H_a)\mathbf1_{\rho_a>q_a}\prod_{a\notin I,\,a\text{ live}}P(\rho_a\le q_a|\theta,H_a)\) over source parameters. A missing trigger at a highly sensitive site can be informative; an instrument recording no data supplies no censoring constraint. Real pipelines also select coincident times and templates and cluster their triggers. These decisions enter both mark models. Horizon distances encode the instantaneous detector sensitivity, so the prior density of marks among retained signals can vary with live configuration. The source v1 statistic explicitly omits recovered relative phases and measured time differences as ranking coordinates.

For a specified foreground population and noise law, the likelihood ratio is optimal within this compressed candidate space at fixed size. It can discard information present in the strain and can lose power under population or background shift. Empirical noise joint densities, sensitivities and foreground simulation priors must be consistent with how triggers were formed. Search FAR integrates the entire selected noise mark process over exposure; it cannot be read from a candidate's likelihood ratio alone. [Cannon, Hanna & Peoples, v1, Sec. III, Eqs. (1)–(3)](https://arxiv.org/pdf/1504.04632v1)
