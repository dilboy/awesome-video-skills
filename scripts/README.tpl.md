# 视频制作 Skill 雷达

简体中文 | [English](README.en.md)

收录 GitHub 上 star 较多、能装进 Claude Code / Codex 等 Agent 的视频制作 Skill，每周扫描新项目，并附研究报告。

当前 **{{count}}** 个项目，更新于 {{date}}。

- 想直接选用：看[总体分析与选型建议](ANALYSIS.md)
- 想了解单个项目：点表格最后一列的报告
- 想知道每周有什么变化：看[更新日志](CHANGELOG.md)

## 最近收录

{{recent}}

## 项目清单

{{tables}}

## 收录规则

1. 仓库里确实有 `SKILL.md`，用途是制作、剪辑、分析视频，或直接服务于这些工作。索引合集不要求有 `SKILL.md`。
2. star 不少于 1000；创建 30 天内的新项目和风格类项目满 300 即进入候选。风格图鉴、提示词库这类资料仓库可以没有 `SKILL.md`。
3. 扫描脚本只找候选。是否收录、分类和报告由 Claude 阅读仓库内容后决定，未收录的记在 `data/ignored.json`。

star 数反映热度，不代表质量，也无法排除刷量。报告基于阅读仓库文档、结构和提交记录写成，除非注明，均未实际安装运行。装第三方 Skill 前请先看它的脚本。

## 自己运行

```bash
python3 scripts/scan.py            # 扫描、刷新 star、重新生成本页（需要已登录的 gh）
python3 scripts/scan.py --render   # 只重新生成本页
```

关键词和门槛在 `config.json`，每周流程在 [WEEKLY.md](WEEKLY.md)。本页由脚本生成，请改 `scripts/README.tpl.md` 和 `scripts/README.en.tpl.md`。
