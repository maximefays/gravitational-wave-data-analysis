---
id: BAYES-SELECT-001
title: Selection conditioning and Poisson population counts
domain: bayesian-inference
status: pilot-verified
summary: Distinguish event characterization, catalog shape inference conditional on the count, and joint rate inference with a thinned point process.
aliases: [detection efficiency, sensitive spacetime volume, selection function, rate marginalization, detected population]
prerequisites: [BAYES-EVID-001]
related_concepts: [BAYES-RECYCLE-001]
sources: [PAPER-THRANE-TALBOT-2019, PAPER-THRANE-TALBOT-2020]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

Define \(I(d)\in\{0,1\}\) as a fixed inclusion rule on the full measurements. For intrinsic source density \(f_\Lambda(\theta)\), define \(\epsilon(\theta)=\int I(d)p(d|\theta)dd\), \(\alpha(\Lambda)=\int\epsilon f_\Lambda d\theta\), and \(m_\Lambda(d)=\int p(d|\theta)f_\Lambda(\theta)d\theta\). Both efficiencies are dimensionless; \(m\) is a density on data space. A time- or network-dependent observing state belongs in the generative model and in the efficiency integral.

**Single-event conditioning.** At fixed population and on detectable support, the selected prior is \(\epsilon f_\Lambda/\alpha\) and the selected likelihood is \(I(d)p(d|\theta)/\epsilon\). Multiplying them cancels the parameter-dependent efficiency. For complete measured \(d\) already determining inclusion, \(p(\theta|d,I=1,\Lambda)=p(\theta|d,\Lambda)\). The event can still inform unknown \(\Lambda\) through a population likelihood, even for one detection. With a selection criterion using additional unobserved data, integrate the measurement and selection jointly; this cancellation cannot be assumed from a summary statistic alone.

**Catalog conditional on count.** The normalized density of one detected data mark is \(I(d)m_\Lambda(d)/\alpha\). For \(N\) exchangeable, conditionally independent detected events with the same observing-state model, multiply their mark densities. This produces \(\alpha^{-N}\prod_i m_\Lambda(d_i)\) on selected data space. When \(\alpha\) is constant across competing populations, this factor drops from relative shape likelihoods. If \(\alpha=0\), a nonempty catalog has zero probability under the data-generating model.

**Joint count and marks.** Let \(\mu\) be the dimensionless expected intrinsic count within the chosen exposure (rate times spacetime exposure in consistent units). Independent Poisson occurrence and selection yield \(N\sim\mathrm{Pois}(\mu\alpha)\). Multiply this mass by the ordered-mark density given \(N\). The joint likelihood is
\[
p(N,\{d_i\}|\Lambda,\mu)
=\frac{e^{-\mu\alpha}\mu^N}{N!}\prod_i m_\Lambda(d_i)
\]
for a random ordering of detected marks. Unordered point-process measures can absorb the factorial. Conditioning on \(N\) discards count information. Integrating a rate prior is a distinct operation: for a Gamma(shape \(a\), rate \(b>0\)) prior on \(\mu\), integration gives \(b^a\Gamma(N+a)/[N!\Gamma(a)(b+\alpha)^{N+a}]\) times the mark product. For \(N>0\) an unbounded formal prior \(d\mu/\mu\) produces the same shape dependence as the conditioned-count likelihood. Its absolute evidence has an arbitrary normalization, and the zero-count integral diverges.

**Implementation and diagnostics.** Use the actual search selection function. With \(J\) injections from known proposal \(g\) and recovered flags \(I_j\), estimate \(\alpha\) by \(J^{-1}\sum I_j f_\Lambda(\theta_j)/g(\theta_j)\) over *all* trials. This identity requires proposal support, matching noise/exposure, and a valid sampling design. Finite injection uncertainty in \(\log\alpha\) enters a conditional log likelihood multiplied by \(N\). Treat contamination, overlapping signals and sensitivity changes explicitly.

**Verification.** VAL-BAYES-001 enumerates data in three possible categories for two source classes. Conditional and Poisson–Gamma likelihoods differ as predicted, with direct numerical integration of the independent count-times-marks expression. FAIL-BAYES-001 gives an event-posterior counterexample. These checks cover no real search selection function.

**Provenance.** Tutorial v9 §5 pp. 6–7 and Appendix E, Eqs. (88)–(98), pp. 13–14; formal corrigendum pp. 1–2. The marked-process and normalized Gamma-prior derivations here use \(\mu\) to avoid the rate/exposure ambiguity of the paper's notation. [Tutorial](https://arxiv.org/abs/1809.02293v9) · [Corrigendum](https://doi.org/10.1017/pasa.2020.23)

## Analysis workflows

- [From a recovered injection population to sensitive spacetime volume and rate](methodology/INJECTIONS-POPULATION.md)
