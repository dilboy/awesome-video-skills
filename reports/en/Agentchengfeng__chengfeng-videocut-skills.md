# Agentchengfeng/chengfeng-videocut-skills

[简体中文](../Agentchengfeng__chengfeng-videocut-skills.md) | English

> **A strong approach to editing Chinese talking heads, but installation is hard right now. Better to wait.**

[GitHub](https://github.com/Agentchengfeng/chengfeng-videocut-skills) · Category: Editing and post-production · Researched: 2026-12-24

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 3,343 | 414 | 12.4% | 21 | 2026-01-30 | 2026-09-20 | 144 (0) | 2 | Apache-2.0 |

## What it does

Edits Chinese talking-head video: word-level transcription, dictionary-based corrections, five passes for slips and repeats, human review, then export. Subtitle and visual features are included.

## How it works

The skill only produces a list of words to delete and does not cut files itself. Review happens in the companion Studio. Your corrections are saved as preferences and dictionary entries for next time.

## Strengths

- It edits a list first and cuts after approval, avoiding irreversible steps.
- Each pass looks for one kind of problem, which is steadier than finding everything at once.
- Designed for Chinese speech slips and proper nouns.

## Risks and limits

- **Version mismatch**: the README says the new workbench skill needs Runtime 0.5.9 or later, while the public download is still 0.4.11.
- It is now a Codex plugin entry point, with the core Runtime and Studio in another repository, so Claude Code users cannot install it as is.
- Automatic Runtime setup mainly targets macOS arm64.
- Transcription runs in the cloud, and the repository has had no commits in the last 30 days.

## Who it suits

Chinese-speaking presenters who use Codex on an Apple silicon Mac. Others should use video-use for now, or borrow its five-pass method.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
