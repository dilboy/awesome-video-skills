# hypit-ai/hypit

[简体中文](../hypit-ai__hypit.md) | English

> **Excellent for batches of variants. Read the license before commercial use.**

[GitHub](https://github.com/hypit-ai/hypit) · Category: AI generation, short drama and prompting · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 33,432 | 4,018 | 12.0% | 145 | 2026-07-30 | 2026-12-09 | 1519 (10) | 29 | Custom (see below) |

## What it does

Give it a video and the agent rebuilds it as an editable workflow, with footage, captions, B-roll and effects anchored to words instead of seconds. You can then swap the person, script or product and produce variants in bulk.

## How it works

At its core are its own SVML description language and a TypeScript runtime. WhisperX aligns words, and many headless Chromium processes render in parallel. Install with `npx skills add hypit-ai/hypit -g`. Generation models are optional: use the official HypiHub, your own API or local models.

## Strengths

- Anchoring to words is practical: change the copy or language, and captions and visuals can follow.
- The README publishes example costs: about $1.07–1.15 per set for videos of 18–26 seconds.
- Only the changed parts are regenerated; other material is reused.

## Risks and limits

- **It is not standard Apache-2.0.** Added terms forbid unauthorized multi-tenant or SaaS services and commercial redistribution, and require keeping its branding. Using it yourself or for client work is allowed.
- Cloning other people's viral videos raises copyright, likeness and platform-policy questions that the tool does not solve.
- Only 10 commits in the last 30 days, the latest on December 9; clearly slower than before.

## Who it suits

Performance marketing teams making UGC ads who test many versions of one structure.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
