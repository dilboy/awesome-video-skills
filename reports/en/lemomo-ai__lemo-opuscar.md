# lemomo-ai/lemo-opuscar

[简体中文](../lemomo-ai__lemo-opuscar.md) | English

> **The widest style library for films made in code.** Great for personal work; check the documentation license before commercial use.

[GitHub](https://github.com/lemomo-ai/lemo-opuscar) · Category: Code-rendered video and motion graphics · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 32,800 | 4,359 | 13.3% | 5 | 2026-09-26 | 2026-11-26 | 151 (3) | 11 | Custom (see below) |

## What it does

99 film styles, each with a demo made in code and a style guide. Pick a style and give a topic, and the agent directs, draws, scores and mixes the film without a video generation model.

## How it works

The agent first reads three files: `DIRECTOR.md` (how to direct), `TECHNIQUE.md` (how to build) and the style's `STYLE.md`. Pictures are canvas/WebGL rendered frame by frame, music comes from free sample libraries, and narration is TTS. It needs Node 20+, FFmpeg 7+ and Python 3.11+.

## Strengths

- You choose after watching a demo, so there is less back and forth. A Chinese guide and gallery are included.
- You can adapt a style or create your own, then save it for reuse.
- Licensing is documented in detail, file by file.

## Risks and limits

- **Licensing has three layers**: code is MIT and demo films are CC BY 4.0, but every Markdown file, including the style guides and the skill itself, is **CC BY-NC 4.0**. For commercial use, look first at the commercial license it mentions.
- By its own account, a film takes 30–60 minutes and a fair number of tokens.
- It is tuned for Claude; results with other models are not promised.
- Ubuntu 24.04 ships FFmpeg 6.1, which is too old, so you need a separate install.

## Who it suits

Creators who want short films with a strong artistic style and do not want to pay for video generation.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
