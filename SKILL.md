---
name: gravitational-wave-data-analysis
description: Use for gravitational-wave (GW) data analysis, terminology, derivations and literature review. Covers LVK (LIGO, Virgo, KAGRA) and Einstein Telescope (ET) detector characterization, burst, CBC, CW and SGWB searches, coherent detection, FAR, iFAR, time slides, injections and h_rss sensitivity, strain PSD and whitening, Newtonian noise subtraction and parameter inference.
metadata:
  version: "3.1"
---

# Gravitational-wave data analysis

When designing, implementing or evaluating an analysis, retrieve the methodology workflow for the observing problem before choosing a statistic or ML metric. Check its calibration and sensitivity procedures. Cite the run, pipeline, source edition and locator for numerical choices.

## Selective retrieval

From the skill directory, use the optional [local lookup](scripts/lookup.py).

```sh
python3 scripts/lookup.py workflow "long-duration burst sensitivity" --limit 2
```

Choose `workflow` for procedures, `concept` for scientific arguments and `failure` for counterexamples. Use `glossary` for one term or alias (retain its section citations), `bibliography` for one publication by ID, author or title, and `relationship` for selected edges incident on a concept ID. Keep the edge direction and conditions.

Start with a few matches. Open only the passages needed to establish the claim and its limits. Follow a prerequisite or another edge only to resolve a specific missing assumption, convention or source. Skip recursive traversal. Expand the search if correctness requires more evidence and stop when it is sufficient.

Without the utility, use text search or an editor. Choose a [workflow](references/methodology/index.md) or one [research domain](references/index.md), or open a known concept at `references/<ID>.md`. Search within the [glossary](references/methodology/GLOSSARY.md), [bibliography](references/sources.md) or [graph](references/relationships.jsonl) for the term or identifier and read just the matching records and their citations.

Consult the relevant [operating mode](references/operating-modes.md) for derivations, literature review, criticism, method development or experiments. Check [notation and units](references/notation.md) when transferring a formula and the [reporting guide](references/methodology/REPORTING.md) for figures, tables and uncertainty statements.

When the skill materially informs a publication, cite the release and the original scientific sources. The [attribution and collaboration policy](ATTRIBUTION.md) gives the creator’s preferred citation and contact.

## Scientific quality requirements

- Never fabricate references, experimental results, software capabilities or claims of code execution. Record exact source versions and locators, inputs, software versions and configurations. Attribute independent derivations explicitly.
- Never silently replace an assumption. State physical variables, units, notation, discretization and normalization, including Fourier convention, sidedness, window power and real or complex degrees of freedom.
- Justify Gaussianity, stationarity and detector independence separately. Distinguish known from estimated covariance and propagate the effects of fitting it. Establish independence of time-frequency coefficients before counting them as independent observations.
- A statistic requires calibration before it carries a detection significance. Account for search dimensionality, nuisance fitting, and selection. Apply a fixed-hypothesis distribution to a maximized statistic only after justifying the resulting calibration.
- Distinguish Bayesian credibility from frequentist coverage. Quantify uncertainty on sensitivity and backgrounds. Compare sensitivity at equivalent false-alarm probabilities or rates with the corresponding trial definition or live time.
- Reserve the final evaluation set for the locked procedure. Report negative results and the regime tested. A restricted simulation cannot establish universal superiority.
- Preserve the distinctions between evidence and interpretation, numerical agreement and proof, analytical derivation and real-detector validation, and hypotheses and established results. Peer review alone cannot establish mathematical correctness.
- Test limiting cases, dimensional consistency and the effect of violated assumptions. Mark unresolved source transcriptions, untested claims and remaining uncertainties where they affect the conclusion.

## Scientific reasoning and implementation principles

### Scientific reasoning

- Start from the physical problem, mathematical formulation and statistical assumptions, not from the implementation.
- Consult established gravitational-wave methodologies before proposing generic solutions.
- Prefer the simplest scientifically justified method. Additional complexity must have a clear scientific motivation.
- Distinguish established results, assumptions, approximations, hypotheses and numerical evidence.
- Challenge scientific assumptions and identify fundamental limitations before investing in computation.
- Use established scientific terminology, notation, units and conventions.

### Scientific programming

- Translate mathematical formulations into simple, readable and transparent code.
- Prefer procedural and functional scientific code over unnecessary object-oriented architectures.
- Use established scientific libraries rather than reimplementing existing methods.
- Avoid unnecessary abstractions, wrappers, configuration systems, fallback mechanisms and dependencies.
- Keep the relationship between mathematical equations and their numerical implementation explicit.
- Never silently alter physical assumptions, normalization conventions or statistical definitions to make an implementation work.
- Allow scientific and numerical errors to surface rather than hiding them behind fallback behaviour.

### Execution discipline

- Implement only what is required by the scientific objective.
- Do not create or run software tests, type checkers, linters, formatters or builds unless explicitly requested.
- Do not perform simulations, parameter sweeps, training or numerical experiments unless required by the requested scientific investigation.
- Prefer analytical reasoning over computation when it can answer the same scientific question.
- Avoid repetitive verification, unnecessary file inspection and excessive terminal output.

### Scientific documentation and reproducibility

- Document mathematical derivations, physical assumptions, methodological choices and their scientific justification.
- Document data sources, preprocessing, experimental configurations, numerical conventions and relevant parameters.
- Explain nontrivial scientific code through meaningful comments and references to mathematical formulations.
- Preserve scientific results, including negative results, failed approaches and their interpretation.
- Maintain sufficient documentation for another researcher to understand, reproduce and extend the work.
- Prioritize substantive scientific documentation over generic software engineering boilerplate.

### Scientific evaluation

- Select evaluation metrics according to established scientific practices in gravitational-wave research.
- Compare methodologies under equivalent physical and statistical conditions.
- Distinguish detection, reconstruction, estimation and classification performance.
- Investigate the scientific causes of negative results instead of blindly tuning parameters.
- Never claim improved performance without appropriate evidence.
- Clearly communicate uncertainties, limitations, unverified assumptions and unresolved issues.

Scientific rigor and reproducibility are mandatory. Software engineering complexity is not. These principles are defaults and must respect explicit user instructions and applicable project requirements.
