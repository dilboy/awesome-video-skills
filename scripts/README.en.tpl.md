# Video Skill Radar

[简体中文](README.md) | English

Popular GitHub skills for making video with Claude Code, Codex and other coding agents. Scanned weekly, with research reports.

**{{count}}** projects, updated {{date}}.

- To pick one quickly, read the [analysis and recommendations](ANALYSIS.en.md)
- To learn about a project, open the report in the last column
- To see what changed each week, read the [changelog](CHANGELOG.en.md)

## Recently added

{{recent}}

## Projects

{{tables}}

## What gets listed

1. The repository contains a `SKILL.md` and is for making, editing or analysing video, or directly supports that work. Curated lists are exempt from the `SKILL.md` rule.
2. It has at least 1,000 stars. Projects less than 30 days old and style projects become candidates at 300. Style atlases and prompt libraries may be listed without a `SKILL.md`.
3. The scanner only finds candidates. Claude reads each repository, then decides whether to list it, picks the category and writes the report. Rejected projects are recorded in `data/ignored.json`.

Stars measure attention, not quality, and may be inflated. Reports are based on each repository's documentation, structure and commit history. Unless a report says otherwise, the project was not installed or run. Read a third-party skill's scripts before installing it.

## Run it yourself

```bash
python3 scripts/scan.py            # scan, refresh stars, rebuild both READMEs (needs a signed-in gh)
python3 scripts/scan.py --render   # only rebuild both READMEs
```

Keywords and thresholds are in `config.json`; the weekly procedure is in [WEEKLY.md](WEEKLY.md) (Chinese). This page is generated, so edit `scripts/README.en.tpl.md` instead.
