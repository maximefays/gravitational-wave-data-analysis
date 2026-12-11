# Gravitational-wave data analysis

An offline Agent Skill for gravitational-wave analysis and research by Maxime Fays (ULiège). Version 3.1 includes 18 analysis workflows, 235 scientific concepts and a source-linked glossary.

## Use the skill

Download the ZIP from [the v3.1 release](https://github.com/maximefays/gravitational-wave-data-analysis/releases/tag/v3.1) and extract the `gravitational-wave-data-analysis` folder into your agent’s skills directory. From the extracted folder, use the standard-library lookup to find a relevant workflow.

```sh
python3 scripts/lookup.py workflow "long-duration burst sensitivity at 50-year iFAR" --limit 2
```

See the [skill instructions](SKILL.md) for retrieval and scientific reasoning guidance. Cite the release and the original scientific sources when they inform a publication. [Attribution and collaboration](ATTRIBUTION.md) · [Citation metadata](CITATION.cff)
