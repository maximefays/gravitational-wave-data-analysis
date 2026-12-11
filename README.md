# Gravitational-wave data analysis

An offline Agent Skill by Maxime Fays (ULiège) for designing and reviewing gravitational-wave analyses. Version 3.1 includes 18 workflows, 235 scientific concepts and a source-linked glossary. Use it to find a method, check its assumptions and trace a claim to the original paper.

```sh
npx skills add maximefays/gravitational-wave-data-analysis
```

[Installation options](#installation) · [Scientific index](references/index.md)

## Scientific coverage

- **Statistics and inference** — Likelihoods with [estimated noise covariance](references/BAYES-COVPRED-001.md), [trials factors](references/STAT-TRIALS-001.md) and [event parameter estimation](references/methodology/PE-EVENT.md).
- **Detection theory** — [Matched filtering](references/STAT-MATCH-001.md), [coherent network projection](references/NET-PROJ-001.md) and [null streams](references/NET-NULL-001.md).
- **Signal processing** — [One-sided PSD normalization](references/DSP-PSD-001.md), [whitening](references/DSP-WHITEN-001.md) and [window-induced bin correlations](references/DSP-WINDOW-001.md).
- **Machine learning** — [Spectrogram segmentation](references/ML-SEGMENT-001.md), [event ranking at fixed false-alarm rate](references/methodology/ML-SEARCH.md) and [simulation-based calibration](references/ML-SBC-001.md).
- **GW methodology** — Burst, compact-binary, continuous-wave and stochastic-background [search workflows](references/methodology/index.md), with procedures for [time slides](references/methodology/SIGNIFICANCE-SLIDES.md) and [injection recovery](references/methodology/INJECTIONS-RECOVERY.md).

## Research examples

**Can a glitch in just one detector pass a two-detector coherence test?** At a fixed sky position and frequency, two free polarization amplitudes can fit any pair of detector values if the response matrix is invertible. Even a glitch with zero amplitude at the second site then leaves zero null energy. The worked example gives the response matrix and shows how a waveform constraint shared across frequency bins can restore a consistency test. [Two-detector derivation](references/NET-RANK-001.md) · [Single-site glitch counterexample](references/FAIL-NET-RANK-001.md)

**Would ten times as many time slides shrink the background error bar by a factor of √10?** Each shift reuses the same single-detector triggers. In the independent-bin coincidence model, even averaging over every distinct shift leaves uncertainty from fluctuations in the original trigger counts. The derivation identifies the variance term that survives and the assumptions to revisit for clustered events. [Variance derivation and paper equations](references/BURST-SLIDES-001.md) · [Time-slide workflow](references/methodology/SIGNIFICANCE-SLIDES.md)

**My spectrogram masks have better Dice scores. Would the search detect weaker bursts?** In the Pyxel burst search, a trigger sharing at least five pixels with an injection counted as a match. Recovery also required its event score to cross the threshold set at one false alarm per 50 years. To compare two masks, freeze each event pipeline, calibrate both to the same false-alarm rate, and compare recovery on the same injections as a function of strain. [Pyxel case study and thesis locators](references/methodology/ML-SEARCH.md) · [Injection recovery](references/methodology/INJECTIONS-RECOVERY.md)

**Could a quieter strain channel also erase part of a signal?** In a bundled synthetic subtraction study, adding a modulation term reduced the held-out mean squared residual from 0.741 to 0.090 in normalized units. When the witness channel also contained a copy of the injected sinusoid at 20% amplitude, the frozen filter retained only 64% of the signal amplitude. Comparing the cleaned records with and without the injection exposed a loss invisible in the noise-only score. [Study and configuration](references/VAL-INSTRUMENT-ML-001.md) · [Witness-subtraction workflow](references/methodology/NOISE-SUBTRACTION.md)

## Installation

### Codex, Claude Code and GitHub Copilot

Run the install command at the top of this page from your project directory with Node.js 22.20 or newer. Choose your agent when prompted. Add `-g` to install across projects. The command installs directly from GitHub and works even before the skill appears in skills.sh search. [CLI options](https://github.com/vercel-labs/skills#install-a-skill) · [How skills.sh indexes installations](https://www.skills.sh/docs/faq)

**Already in Codex?** You can also paste this into a conversation to install the tagged release:

> $skill-installer Install gravitational-wave-data-analysis from the root of https://github.com/maximefays/gravitational-wave-data-analysis at tag v3.1, using the repository name as the skill name.

<details>
<summary>Manual installation directories</summary>

Copy the entire extracted `gravitational-wave-data-analysis` folder into one of these directories. Project paths are relative to the repository root.

| Agent | Project | Personal |
|---|---|---|
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| GitHub Copilot in VS Code | `.github/skills/` | `~/.copilot/skills/` |

</details>

### ChatGPT and Claude on the web

Download the packaged [v3.1 skill ZIP](https://github.com/maximefays/gravitational-wave-data-analysis/releases/download/v3.1/gravitational-wave-data-analysis.zip) and keep it zipped for upload.

| App | Where to upload |
|---|---|
| ChatGPT | In an eligible workspace, open **Plugins → Skills → Add → Upload from your computer**. Wait for the upload scan to finish. [ChatGPT skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Claude | Open **Plugins → Add → Upload plugin**. In the **Customize** layout, use **Customize → Skills → + → Create skill → Upload a skill**. Check your code execution and file creation settings if upload is unavailable. [Claude skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |

If ChatGPT only offers chat attachments, extract the ZIP and attach `SKILL.md` and the relevant workflow to a conversation. [ChatGPT file uploads](https://help.openai.com/en/articles/8555545-uploading-files-and-audio-to-chatgpt)

## Confirm the skill is available

In Codex, type `$gravitational-wave-data-analysis` and select the skill when it appears. In Claude Code, use `/gravitational-wave-data-analysis`. In Copilot Chat, ChatGPT or Claude, ask for the skill by name. [Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [VS Code skills](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)

> Use the gravitational-wave data analysis skill to explain how to measure long-duration burst sensitivity at a 50-year iFAR. Identify the workflow and cite its sources.

Look for the [BURST-LONG workflow](references/methodology/BURST-LONG.md) in the answer. To check the files directly, run this from the installed or extracted skill folder. The first result should be `BURST-LONG`.

```sh
python3 scripts/lookup.py workflow "long-duration burst sensitivity at 50-year iFAR" --limit 1
```

If Codex does not list the skill after a project install, open Codex in that project and restart it if needed.

## Citation

When the skill informs a publication, cite the release and the original scientific sources. [Scientific instructions](SKILL.md) · [Attribution and collaboration](ATTRIBUTION.md) · [Citation metadata](CITATION.cff)
