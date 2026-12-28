# AgriciDaniel/claude-shorts

[简体中文](../AgriciDaniel__claude-shorts.md) | English

> **A clear design, but no commits for over eight months.** For vertical clips, look at more active options first.

[GitHub](https://github.com/AgriciDaniel/claude-shorts) · Category: Editing and post-production · Researched: 2026-12-28

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 1,026 | 185 | 18.0% | 9 | 2026-02-16 | 2026-04-10 | 27 (0) | 3 | MIT |

## What it does

Picks segments from long videos, reframes them to 1080×1920, adds animated captions and exports for YouTube Shorts, TikTok and Reels.

## How it works

faster-whisper transcribes word by word, Claude scores 8–12 candidates, you approve, cuts snap to words and silences, and Remotion renders.

## Strengths

- Candidates and scores are shown for approval before cutting.
- Cuts align to word and sentence boundaries.
- For screen recordings the crop follows the cursor.
- Transcription runs locally.

## Risks and limits

- The latest commit is from 2026-04-10.
- An NVIDIA GPU is recommended; PyTorch, MediaPipe and OpenCV make setup heavy.
- Depends on Remotion, which larger companies may need to license.
- No test files found, and the README demo is still marked as coming soon.

## Who it suits

People with an NVIDIA GPU who are willing to fix setup issues themselves.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
