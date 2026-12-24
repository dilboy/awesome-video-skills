# zenstory-ai/drama-skills

[简体中文](../zenstory-ai__drama-skills.md) | English

> **The first choice for full short-drama and motion-comic production.** It goes from an idea to the finished cut.

[GitHub](https://github.com/zenstory-ai/drama-skills) · Category: AI generation, short drama and prompting · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 6,211 | 973 | 15.7% | 2 | 2026-07-16 | 2026-12-24 | 460 (29) | 6 | MIT |

## What it does

12 skills covering source analysis, scripts, visual design, storyboards, image and video prompts, generation, editing and review. It comes from a studio that says it has worked on more than a thousand projects.

## How it works

Five Markdown files record every creative decision: script, visual design, storyboard, image prompts and video prompts, plus an edit list when cutting. Before generating, it lists quantities, parameters and references, and calls paid APIs only after you confirm. Install with `npx skills add zenstory-ai/drama-skills -y -g`.

## Strengths

- Projects are plain text, so version control and hand edits are easy.
- Fixed phrases lock character looks, and scripts check references across documents.
- Not tied to a generation platform, and keys stay outside the project.
- Well maintained: 58 test-related files, 4 CI workflows, 34 tags, MIT.

## Risks and limits

- The automation scripts expect specific Chinese filenames and fields; projects in other languages can use only the method.
- Editing and breakdown need FFmpeg, and complex captions also need Node and Remotion.
- Outside platforms charge for generation, and the README promotes a sponsor.
- The process is long, and heavy for a single short video.

## Who it suits

Individuals and studios serious about serial short dramas or motion comics.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
