# Vincentwei1021/video-shotcraft

[简体中文](../Vincentwei1021__video-shotcraft.md) | English

> **The first choice for product promos, and especially friendly to creators in China.**

[GitHub](https://github.com/Vincentwei1021/video-shotcraft) · Category: Code-rendered video and motion graphics · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 28,766 | 2,619 | 9.1% | 10 | 2026-07-19 | 2026-12-24 | 190 (49) | 23 | Apache-2.0 |

## What it does

Makes a promo for your product: it captures your real pages, picks motion from a shot library, writes a storyboard, animates in Remotion, cuts to the beat, adds sound effects and checks frames before delivery.

## How it works

The library has 124 recipe cards and 150 shots, each card with a Remotion implementation. After delivery you can keep editing in the browser-based Motion Workbench. Install with `npx skills add Vincentwei1021/video-shotcraft`; an AtomGit mirror is available in China.

## Strengths

- The visuals come from your real screenshots and copy, not a generation model's guess.
- **It exports JianYing (CapCut CN) drafts** with separate tracks for shots, captions, sound effects and music. The project says this was verified on JianYing Pro 11.2 for macOS.
- Recipe cards work alone too, for example to add one shot to another video.
- Actively maintained: 49 commits in the last 30 days and only 10 open issues and PRs.

## Risks and limits

- Rendering depends on Remotion, which has its own license; companies above a certain size must pay. Check the Remotion site for the terms.
- Output defaults to landscape 1920×1080 at 30 fps; ask about vertical video separately.
- It is aimed at web and desktop products, not physical goods.

## Who it suits

Indie developers and SaaS teams, and anyone who finishes edits in JianYing. For narrated explainers, see video-talkcraft by the same author.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
