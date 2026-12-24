# JuneYaooo/rea-video

[简体中文](../JuneYaooo__rea-video.md) | English

> **The first choice for breaking down viral videos.** It judges whether each shot was filmed, AI-generated or coded.

[GitHub](https://github.com/JuneYaooo/rea-video) · Category: Watching and reverse-engineering video · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 21,573 | 3,020 | 14.0% | 7 | 2026-10-30 | 2026-12-23 | 316 (109) | 41 | Apache-2.0 |

## What it does

Reverse-engineers a video shot by shot: source of the picture, camera position, lighting, captions and styled text, editing pace, voice, music and sound effects. It ends with a workable remake plan.

## How it works

Python tools take the measurements, and the agent reviews uncertain shots by eye. Shots fall into 11 source types, including live footage, AI video, avatars, 3D, code templates and screen recordings. There are two outputs: `report.html` for people and `VIDEO.md`, which agents read in layers. It needs FFmpeg and Python 3.10+.

## Strengths

- The layered `VIDEO.md` format saves tokens and is easy to hand to another skill for a remake.
- It works without a video model, and is more accurate with Gemini or Doubao connected.
- The skill is written mainly in Chinese; reports can be in Chinese or English.
- Active: 109 commits in the last 30 days, 41 committers, Apache-2.0.

## Risks and limits

- The project says its benchmark has only 17 videos, with reference answers written by AI and not reviewed by a person. **Do not treat its AI verdicts as evidence.**
- We found no test directory or CI in the repository.
- The first commit was on October 30, so formats may still change.
- You must judge the copyright limits of remaking others' work yourself.

## Who it suits

People who study and benchmark short videos. Break a video down here, then build with hypit or HyperFrames.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
