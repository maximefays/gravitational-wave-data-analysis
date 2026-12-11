# Gravitational-wave data analysis

An offline Agent Skill by Maxime Fays (ULiège) for designing and reviewing gravitational-wave analyses. Version 3.1 includes 18 workflows, 235 scientific concepts and a source-linked glossary. Use it to find a method, check its assumptions and trace a claim to the original paper.

## Installation

### Codex, Claude Code and GitHub Copilot

With Node.js 22.20 or newer, run this from your project directory:

```sh
npx skills add maximefays/gravitational-wave-data-analysis
```

Choose your agent when prompted. Add `-g` to install across projects. The command installs directly from GitHub and works even before the skill appears in skills.sh search. [CLI options](https://github.com/vercel-labs/skills#install-a-skill) · [How skills.sh indexes installations](https://www.skills.sh/docs/faq)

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
