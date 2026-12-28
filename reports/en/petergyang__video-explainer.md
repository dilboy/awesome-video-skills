# petergyang/video-explainer

[简体中文](../petergyang__video-explainer.md) | English

> **Worth trying first for short explainers.** A complete pipeline that runs free by default, though the project is only about six weeks old.

[GitHub](https://github.com/petergyang/video-explainer) · Category: Code-rendered video and motion graphics · Researched: 2026-12-28

| Stars | Forks | Forks/Stars | Open issues+PRs | First commit | Latest commit | Commits (last 30 days) | Committers | License |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 1,023 | 125 | 12.2% | 2 | 2026-11-15 | 2026-12-26 | 9 (2) | 1 | MIT |

## What it does

Turns a topic, article, codebase or URL into a 60–75 second explainer (2 minutes at most) in motion-graphics, illustrated or 3D style, with optional voiceover and captions.

## How it works

The agent checks facts and writes `script.md`; scripts narrate, align words, render with HyperFrames, run automated QA and open a browser review page.

## Strengths

- Ten QA checks and a fresh-eyes review before delivery, not just a prompt.
- Voiceover can run on a local model; paid Gemini voice and music are optional.
- Web media must be attributed.
- The token cost of each style is documented.

## Risks and limits

- Needs about 400 MB of disk (about 1.4 GB with local voice), plus ffmpeg, Python 3.10+ and Node.js 22+.
- 3D mode uses about 7x the tokens of the default style.
- Only 9 commits by 1 committer, with a single test file.
- The Gemini signup link in the README carries promotion parameters.

## Who it suits

Educational creators who want to explain an idea quickly.

---
Sources: README, SKILL.md, LICENSE, directory structure and commit history. Not installed or run; feature descriptions are the project's own claims.
