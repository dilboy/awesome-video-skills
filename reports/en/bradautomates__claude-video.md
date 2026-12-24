# bradautomates/claude-video

[简体中文](../bradautomates__claude-video.md) | English

> **A general way to let agents watch video.** It has a single maintainer, and updates have slowed.

[GitHub](https://github.com/bradautomates/claude-video) · Category: Watching and reverse-engineering video · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 24,284 | 2,708 | 11.2% | 241 | 2026-04-24 | 2026-09-25 | 33 (0) | 1 | MIT |

## What it does

Adds `/watch`: give it a link or local file, and the agent gets timestamped frames and a transcript to answer from.

## How it works

It downloads with yt-dlp and extracts frames with FFmpeg. Native captions come first; without them it transcribes with local WhisperX or Groq/OpenAI. With a Gemini key, Google's video model can watch the full video instead.

## Strengths

- Videos with captions need no API key.
- Setup guides cover the main agents and suit non-developers.
- The docs say a transcript alone cannot establish what was on screen, which reduces invented answers.
- MIT, with 17 test-related files.

## Risks and limits

- Only one committer, with the latest commit on September 25 and 241 open issues and PRs.
- It does not work in Claude Chat or Cowork.
- It relies on yt-dlp, so platform changes can break downloads, and downloads must follow each platform's terms.
- Local mode samples frames, so it can miss fast action.

## Who it suits

People who summarize, search or analyse videos. To learn how a video was made, use rea-video.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
