# OpenMontageInc/OpenMontage

[简体中文](../OpenMontageInc__OpenMontage.md) | English

> **The broadest coverage, and the heaviest.** Good as a complete production system, not for a quick one-off clip.

[GitHub](https://github.com/OpenMontageInc/OpenMontage) · Category: AI generation, short drama and prompting · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 90,800 | 12,421 | 13.7% | 418 | 2026-03-29 | 2026-12-19 | 753 (28) | 149 | AGPL-3.0 |

## What it does

Turns a coding agent into a video production process: research, scripting, generating or finding assets, editing and composition. It can start from a YouTube or TikTok reference, offering 2–3 concepts, a cost estimate and a sample before full production.

## How it works

The repository holds its pipelines, tools and knowledge in about 680 Python files and more than 1,100 Markdown files. The Backlot board shows storyboard, assets and spending live, and production pauses for approval before assets are generated. It needs Python 3.10+, FFmpeg and Node.js, and installs with `make setup`.

## Strengths

- Costs and progress are visible: spending on each asset is on the board, and you can reject visuals before rendering.
- It can make documentary-style edits from real footage and royalty-free music, so paid generation is optional.
- Self-checks cover ffprobe validation, frame sampling, audio levels and subtitles.

## Risks and limits

- **AGPL-3.0**: if you modify it and offer it as a network service, you must publish the corresponding source. This matters for anyone building a SaaS.
- It leans on outside services. The docs mention API keys for OpenAI, Runway, Kling, Suno, xAI and others, so costs are spread around.
- 28 commits in the last 30 days, slower than earlier, with 418 open issues and PRs.
- It is a whole project that you work inside, not a light, single skill to install.

## Who it suits

Individuals or small teams who need the full path from topic to finished video and accept the setup cost.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
