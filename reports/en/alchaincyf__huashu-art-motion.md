# alchaincyf/huashu-art-motion

[简体中文](../alchaincyf__huashu-art-motion.md) | English

> **A top pick for Chinese-speaking creators making art-style animation.**

[GitHub](https://github.com/alchaincyf/huashu-art-motion) · Category: Code-rendered video and motion graphics · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 9,039 | 880 | 9.7% | 2 | 2026-10-06 | 2026-12-22 | 36 (8) | 2 | MIT |

## What it does

Has the agent paint moving pictures in code, with 36 art styles and 9 explainer animation grammars. It can also break down and recreate a reference animation, and supports full narrated films.

## How it works

The skill has two tracks by model strength: strong models combine freely, while others follow a fixed path that starts with a shot list. Every delivery must pass `scripts/deliver.py`. Install with `npx skills add alchaincyf/huashu-art-motion`.

## Strengths

- The skill itself is in Chinese, with rules as specific as on-screen character counts and camera use.
- It lists common failure modes and enforces a delivery gate, which keeps weaker models in check too.
- MIT, with tests and CI, and still being updated.

## Risks and limits

- Characters are best composited from AI-generated frames, which needs a separate image tool.
- Maintained mostly by one author, with 36 commits in total.
- Some demos use well-known IP such as Super Mario; imitating them commercially is risky.
- The author warns of copies under the same name; install only from the `alchaincyf` account.

## Who it suits

Chinese-speaking creators of art, history or knowledge videos; non-Chinese readers should note that the skill text is Chinese. For product films, use huashu-motion by the same author.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
