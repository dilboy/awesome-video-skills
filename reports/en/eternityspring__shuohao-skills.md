# eternityspring/shuohao-skills

[简体中文](../eternityspring__shuohao-skills.md) | English

> **The most rigorous short-drama pre-production set.** It does not generate or edit video.

[GitHub](https://github.com/eternityspring/shuohao-skills) · Category: AI generation, short drama and prompting · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 7,977 | 1,131 | 14.2% | 1 | 2026-08-06 | 2026-12-21 | 132 (10) | 13 | Apache-2.0 |

## What it does

Turns a novel into production-ready material for an AI short drama: adaptation outline, characters, character reference images, art design, screenplay, opening staging and storyboard, across 7 skills.

## How it works

The skills hand over through JSON. The outline is settled first, then characters, art and script iterate together. Scripts check the quality gates deterministically, for example 14 for the outline and 10 for art. The text skills need only the Node standard library.

## Strengths

- Script-based checks of format and consistency are more reliable than model self-review.
- Each scene has 3–5 consistency anchors, aimed squarely at continuity errors between episodes.
- Written natively in Chinese, Apache-2.0, and each skill works alone.

## Risks and limits

- It stops at storyboards and prompts, so you need another tool for the video. The author also sells Reelbench Studio.
- It is built around adapting novels; an original idea must first be written up as a story.
- No separate test directory or CI.
- The README contains sponsor and referral links.

## Who it suits

Short-drama teams with novel IP who care about character and scene consistency. To go all the way to a finished cut, see drama-skills.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
