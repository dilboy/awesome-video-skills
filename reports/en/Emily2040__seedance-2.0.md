# Emily2040/seedance-2.0

[简体中文](../Emily2040__seedance-2.0.md) | English

> **The most detailed prompting method for Seedance, but its showcase clips are not rendered yet.**

[GitHub](https://github.com/Emily2040/seedance-2.0) · Category: AI generation, short drama and prompting · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 8,697 | 1,259 | 14.5% | 15 | 2026-02-24 | 2026-09-27 | 618 (0) | 7 | MIT |

## What it does

Turns an idea into storyboard prompts for Seedance 2.0. It covers text, image and reference-to-video, first and last frames, dialogue and continuation, in languages including English, Chinese, Japanese, Korean, Spanish and Russian. It writes prompts only and does not generate video.

## How it works

A root skill routes to specialized sub-skills. Prompts follow fixed principles: one action per shot, and each shot ends by restating light, people and positions, because the model remembers nothing across a cut.

## Strengths

- Restating the scene across cuts is just as useful with other video models.
- It has schemas, tests and CI, plus a moderation pre-screen before publication.
- MIT, with full Chinese documentation.

## Risks and limits

- The README says seven clips were generated from the prompts shown, but **all seven are marked "not rendered yet"**, so results cannot be verified for now.
- It covers only Seedance 2.0. Other projects already support 2.5 and 2.6, so check version fit.
- No commits in the last 30 days; the latest was on September 27.
- The video platform charges separately for generation.

## Who it suits

People making short narrative films with Dreamina or Seedance. For lightweight prompts only, see songguoxs/seedance-prompt-skill.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
