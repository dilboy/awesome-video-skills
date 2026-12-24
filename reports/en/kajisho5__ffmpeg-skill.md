# kajisho5/ffmpeg-skill

[简体中文](../kajisho5__ffmpeg-skill.md) | English

> **The most dependable local toolbox.** No cloud and no keys, so it suits sensitive footage.

[GitHub](https://github.com/kajisho5/ffmpeg-skill) · Category: Editing and post-production · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 18,652 | 1,415 | 7.6% | 30 | 2026-09-03 | 2026-12-22 | 1205 (239) | 30 | MIT |

## What it does

41 FFmpeg-based tools: cut, join, remove silence, reframe, caption, overlay, HDR to SDR, denoise, multicam sync, loudness and platform delivery checks.

## How it works

The agent fills in typed options and the tool builds the FFmpeg command, so the model does not write filters by hand. The workflow is fixed: probe, edit losslessly where possible, check, verify. It also runs as an MCP server, listing 12 core tools by default to save context.

## Strengths

- It needs only FFmpeg 6.1+ and the Python standard library, and footage stays on your machine.
- It refuses to overwrite source files and supports `--dry-run`.
- Strong engineering: parameter schemas are derived from the CLI definitions, with 12 CI workflows and fuzz tests.
- 30 committers and 239 commits in the last 30 days.

## Risks and limits

- It executes; it does not supply taste or ideas.
- 357 tags means very frequent releases, so pin a version.
- The README is over 150,000 characters; do not let an agent read it whole.
- It has no motion design; animation needs another skill.

## Who it suits

People who need batch processing, delivery specs or private footage. It pairs with video-use: one decides how to cut, the other executes reliably.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
