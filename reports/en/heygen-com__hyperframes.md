# heygen-com/hyperframes

[简体中文](../heygen-com__hyperframes.md) | English

> **The first choice as a foundation.** It has the most engineering behind it of any project here, and several popular skills are built directly on it.

[GitHub](https://github.com/heygen-com/hyperframes) · Category: Code-rendered video and motion graphics · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 113,233 | 10,678 | 9.4% | 330 | 2026-03-10 | 2026-12-24 | 9650 (1676) | 213 | Apache-2.0 |

## What it does

An open-source video framework from HeyGen. You write the picture in HTML, CSS and JavaScript, and it renders deterministically to MP4. It can create from scratch, edit your own footage or remake a reference video. Besides the CLI and agent skills, there are browser and desktop versions of Studio.

## How it works

The renderer seeks each frame in headless Chrome and encodes with FFmpeg, so the same input gives the same output. Install with `npx skills add heygen-com/hyperframes`; it needs Node.js 22.19+ and FFmpeg. Skills are split by purpose, such as `/reverse-any-video` for remakes and `/style-sampling` for explainer series.

## Strengths

- No React needed; HTML is an easier target for agents than Remotion components.
- Apache-2.0, with few limits on commercial use.
- 213 committers, 1,676 commits in the last 30 days and about 4,400 test-related files.
- It already has an ecosystem: brag is built on it, and video-use uses it for animation overlays.

## Risks and limits

- It moves very fast, with 783 tags already. Pin a version for real projects.
- A company is behind it. Studio has a free tier and a $25/month Pro plan, and premium generation models use paid credits. Local rendering is unaffected.
- The docs include a privacy and telemetry page; read it if that matters to you.

## Who it suits

People who plan to make video with code long term and need a stable base. If you only want a finished clip, start with brag, which is built on it.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
