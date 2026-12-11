# Gravitational-wave data analysis

An offline Agent Skill for gravitational-wave analysis and research by Maxime Fays (ULiège). Version 3.1 includes 18 analysis workflows, 235 scientific concepts and a source-linked glossary.

## Installation

Download the packaged asset, [gravitational-wave-data-analysis.zip (v3.1)](https://github.com/maximefays/gravitational-wave-data-analysis/releases/download/v3.1/gravitational-wave-data-analysis.zip). For ChatGPT or Claude, keep the ZIP intact. For a local coding agent, extract it and copy the whole `gravitational-wave-data-analysis` folder, including its references and scripts.

### Codex

For use across your local projects, place the folder in `~/.agents/skills/`. For a single repository, use `.agents/skills/` at the repository root. For example, on macOS or Linux, if the ZIP is in Downloads:

```sh
mkdir -p ~/.agents/skills
unzip ~/Downloads/gravitational-wave-data-analysis.zip -d ~/.agents/skills/
```

In Codex, type `$gravitational-wave-data-analysis` followed by your question. If the skill does not appear in the selector, restart Codex. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills)

### ChatGPT

In a workspace with Skills enabled, open **Plugins → Skills → Add → Upload from your computer** and select the release ZIP. Once the upload scan completes, check that the skill is available and ask the example question below. Availability depends on your plan, workspace settings and role. [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

If your account has file uploads but no Skills tab, you can still use the material in one conversation. Extract the ZIP and attach `SKILL.md` together with the workflow for your question, such as `references/methodology/BURST-LONG.md`. Ask ChatGPT to use those files in its answer. [ChatGPT file uploads](https://help.openai.com/en/articles/8555545-uploading-files-and-audio-to-chatgpt)

### Claude

In Claude’s sidebar, open **Plugins → Add → Upload plugin** and choose the release ZIP. If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**. Enable the skill if prompted. If the upload option is missing, check that code execution and file creation are enabled for your account or workspace. [Using skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Claude Code and GitHub Copilot in VS Code

Copy the extracted `gravitational-wave-data-analysis` folder into one of the directories below. For a project install, paths are relative to the repository root. For example, the Claude Code project layout is `.claude/skills/gravitational-wave-data-analysis/SKILL.md`.

| Agent | Personal directory | Project directory | How to use it |
|---|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` | Type `/gravitational-wave-data-analysis` followed by your question. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| GitHub Copilot in VS Code | `~/.copilot/skills/` | `.github/skills/` | Open Copilot Chat and ask it to use the skill for your question. [VS Code Agent Skills](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) |

## Try it

> Use the gravitational-wave data analysis skill to explain how to measure long-duration burst sensitivity at a 50-year iFAR. Identify the workflow and cite its sources.

For this question, look for the [long-duration burst workflow](references/methodology/BURST-LONG.md). You can also find it directly with Python 3 from the extracted skill folder:

```sh
python3 scripts/lookup.py workflow "long-duration burst sensitivity at 50-year iFAR" --limit 2
```

See the [skill instructions](SKILL.md) for retrieval and scientific reasoning guidance. Cite the release and the original scientific sources when they inform a publication. [Attribution and collaboration](ATTRIBUTION.md) · [Citation metadata](CITATION.cff)
