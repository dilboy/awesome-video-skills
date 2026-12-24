# browser-use/video-use

[简体中文](../browser-use__video-use.md) | English

> **The first choice for talking heads and real footage, and the one most worth reading.** It has only 36 files, but the thinking is complete.

[GitHub](https://github.com/browser-use/video-use) · Category: Editing and post-production · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 32,716 | 3,746 | 11.5% | 169 | 2026-04-11 | 2026-10-08 | 23 (0) | 9 | MIT |

## What it does

Put raw footage in a folder and edit by chat: remove fillers and pauses, grade, fade, burn in subtitles, add animation, and get `final.mp4`.

## How it works

The key idea is that the model reads the video instead of watching it. ElevenLabs Scribe provides word-level timestamps, packed into about 12KB of text. A filmstrip with a waveform is made only where a decision needs it. The steps are transcribe, pack, reason, EDL, render and self-check, with at most three fixes if a check fails.

## Strengths

- Its token-saving approach carries over directly to other video agents.
- Its 12 hard rules each target real failures: subtitles go on last, every cut gets a 30ms fade, and no cut lands inside a word.
- It confirms the editing plan before cutting, and `project.md` keeps memory between sessions.
- MIT, with a small codebase that is easy to change.

## Risks and limits

- Transcription depends on an **ElevenLabs API key** by default, so it costs money and uploads your audio.
- 23 commits in total, the latest on October 8 and none in the last 30 days, with 169 open issues and PRs.
- No CI; reliability rests mainly on the written rules.
- A cloud version is on the way, so future investment in the open-source one is an open question.

## Who it suits

Anyone with real talking-head, interview or tutorial footage.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
