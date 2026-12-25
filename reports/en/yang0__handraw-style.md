# yang0/handraw-style

[简体中文](../yang0__handraw-style.md) | English

> **A large numbered library of hand-drawn styles and layouts. It mainly makes stills, so use it for look and thumbnails in video work.**

[GitHub](https://github.com/yang0/handraw-style) · Category: Art styles and style libraries · Researched: 2026-12-25

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 9,005 | 1,046 | 11.6% | 21 | 2026-09-06 | 2026-12-17 | 212 (19) | 2 | MIT with an attribution requirement |

## What it does

It holds styles 001–365 (hand-drawn and realistic), 194 layouts and 36 theme colours. Pick numbers and give a topic to get image prompts in Chinese and English. It can also recommend combinations and design article and video covers.

## How it works

It installs as skills in Codex, Claude Code or Cursor, with 23 `SKILL.md` files and a local gallery. By default it only writes prompts and calls an image tool when you ask. There is also a hosted studio on the official site.

## Strengths

- Choosing styles by number makes briefs quick.
- Prompt generation works offline and needs no API key.
- Commercial use is allowed, there are tests and CI, and 19 commits landed in the last 30 days.

## Risks and limits

- **Built mainly for still images**: the project says video production, storyboards and rendering moved to a separate `handraw-video` project.
- The license adds attribution to MIT: derived work and products must clearly credit the author and the original repository.
- The hosted image service is separate from the open-source repository and uses credits.
- It includes modules unrelated to video, such as couple-photo orchestration.

## Who it suits

People who need to settle the look of first frames, covers and illustrations quickly.

---
Sources: README, data files, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
