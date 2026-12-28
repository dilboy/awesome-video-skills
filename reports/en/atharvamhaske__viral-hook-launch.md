# atharvamhaske/viral-hook-launch

[简体中文](../atharvamhaske__viral-hook-launch.md) | English

> **Good for one fixed kind of launch clip.** Only days old, and it makes just this one format.

[GitHub](https://github.com/atharvamhaske/viral-hook-launch) · Category: Code-rendered video and motion graphics · Researched: 2026-12-28

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 392 | 27 | 6.9% | 1 | 2026-12-23 | 2026-12-27 | 22 (22) | 3 | MIT |

## What it does

Takes a product URL and outputs a 7-second 1920×1080 60 fps film: the logo stays centred while 30 scenes cut around it.

## How it works

A script reads logo, colour, fonts and screenshots into `brand.json`, the agent rewrites the copy from the site, Remotion renders and a frame sheet is checked.

## Strengths

- Ships a runnable project that also works without an agent.
- Copy must come from the site, and site text is treated as material, not instructions.
- Includes a check step for the output.
- MIT licensed (brand assets in the examples excluded).

## Risks and limits

- The layout is fixed; only colours, words and screenshots change.
- Silent by default; you supply music you have rights to.
- The opening flashes quickly, which the author says may affect photosensitive viewers.
- Depends on Remotion, which larger companies must license; no test files.
- The README carries sponsor slots and promotes a gallery site.

## Who it suits

Indie developers who need a quick teaser for a product they own or work for.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
