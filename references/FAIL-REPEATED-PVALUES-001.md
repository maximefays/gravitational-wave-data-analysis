---
id: FAIL-REPEATED-PVALUES-001
title: Perfect marginal p-values can manufacture an aggregate detection
summary: Replicating one calibrated p-value across n pixels inflates the variance of a tail count by n relative to its assumed binomial variance.
sources: [PAPER-DONOHO-JIN-2004]
related_concepts: [STAT-HC-001, STAT-BJ-001, STAT-SPARSEBOUND-001]
---

Copy one uniform null p-value U into n slots. For a prespecified tail probability t the count is n when U is at most t, zero otherwise. The count has its nominal mean nt. Its variance is n²t(1−t), whereas a binomial normalization assumes nt(1−t). Conditional on a rare small U, the standardized discrepancy therefore grows as the square root of the number of copies. Every marginal calibration plot remains exactly uniform. Even a binomial count likelihood estimated at the observed fraction will treat copies as additional independent evidence.

Hold raw observations fixed and duplicate an analysis representation. A change in the assigned global significance then diagnoses a problem if duplication was deterministic and one-to-one reversible by retaining the first copy. For a genuinely redundant spectrogram, calibrate the final count scan from complete null records processed with the same windows, sky selection and p-value fitting. Thinning reduces dependence at the cost of resolution and may remove signal power; a single effective pixel count need not represent every scanned tail probability. [Donoho & Jin, v1, §1.1–1.2](https://arxiv.org/abs/math/0410072v1)
