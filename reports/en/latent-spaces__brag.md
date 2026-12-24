# latent-spaces/brag

[简体中文](../latent-spaces__brag.md) | English

> **The fastest to start.** Finish a project, say one sentence, get a launch video.

[GitHub](https://github.com/latent-spaces/brag) · Category: Code-rendered video and motion graphics · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 24,790 | 1,940 | 7.8% | 9 | 2026-06-16 | 2026-12-21 | 87 (3) | 21 | MIT |

## What it does

Run `/brag` in any project folder. It reads the code, finds the selling points, writes a storyboard, and produces a short launch video with share copy. No live URL or screenshots are needed.

## How it works

`/brag` owns the story, tone and choices, then hands a brief to HyperFrames to render. Newer models switch automatically to `/brag-slim`, where the model designs the visuals and music itself without HyperFrames or bundled assets. It needs Node.js 22+ and FFmpeg.

## Strengths

- Almost no input is needed, and you can set the tone.
- Directing and rendering are cleanly separated, which makes it a good model for writing skills.
- Works with many agents, is MIT licensed, and includes music and sound effects.

## Risks and limits

- Videos are short and made for sharing, not for full demos or tutorials.
- The full workflow depends on HyperFrames and is affected by its version changes.
- `/brag` changes workflow by model, so results can differ a lot between runs; use `--full` to fix the workflow.
- There is also a paid hosted version, letsbrag.app.

## Who it suits

Developers who just finished a small project and want to post it. For a more polished film, use video-shotcraft.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
