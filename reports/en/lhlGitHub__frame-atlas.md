# lhlGitHub/frame-atlas

[简体中文](../lhlGitHub__frame-atlas.md) | English

> **A handy atlas for choosing a style and copying prompts, but it is not a skill and has no license.**

[GitHub](https://github.com/lhlGitHub/frame-atlas) · Category: Art styles and style libraries · Researched: 2026-12-25

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 142 | 17 | 12.0% | 1 | 2026-12-13 | 2026-12-13 | 8 (8) | 1 | No LICENSE file in the repository |

## What it does

Frame Atlas is a web atlas of AI video aesthetics. Two volumes hold 32 art styles, 33 reference images, 103 prompt sets and 13 motion suggestions, in six groups: 2D animation, painting and illustration, stylized 3D, handmade stop-motion, fantasy imagery and mixed media. [Browse it online](https://lhlGitHub.github.io/frame-atlas/).

## How it works

It is a static site; download it and open `index.html` to use it offline. The data lives in `atlas.js`: each style has Chinese and English names, keywords, a palette, an art breakdown, a general style prompt and sample scene prompts, and some add motion and negative prompts. For a new subject, copy the style prompt and add subject, action and shot size. To get close to the sample, the author suggests giving the model the reference image too.

## Strengths

- Reference image, palette, breakdown and prompts sit together, which is easier to reproduce than a style name alone.
- The breakdowns explain eyeline, light and material, and work as art-direction notes.
- Volume two adds motion and negative prompts.
- The structured data is in one file and easy to turn into your own skill (get permission first).

## Risks and limits

- **Not a skill**: there is no `SKILL.md`, so an agent cannot install it and you copy prompts by hand.
- **No LICENSE**: all rights are reserved by default, so do not republish or use the images and prompts commercially without asking the author.
- Very new: all 8 commits are from December 13, with one committer, so it is too early to tell whether it will be maintained.
- Prompts are mainly in Chinese, and results vary with the model and settings.

## Who it suits

People making AI shorts who are settling the look of the first frame. If you want an agent to produce the video, see lemo-opuscar or huashu-art-motion.

---
Sources: README, data files, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
