# bradautomates/claude-video

简体中文 | [English](en/bradautomates__claude-video.md)

> **让 Agent 看视频的通用入口。** 单一维护者，更新已放缓。

[GitHub](https://github.com/bradautomates/claude-video) · 分类：看懂与拆解视频 · 研究日期：2026-12-24

| Star | Fork | Fork/Star | 开放 issue+PR | 首次提交 | 最近提交 | 提交数（近 30 天） | 提交者 | 许可证 |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 24,284 | 2,708 | 11.2% | 241 | 2026-04-24 | 2026-09-25 | 33（0） | 1 | MIT |

## 它做什么

提供 `/watch`：给一个链接或本地文件，Agent 拿到带时间戳的画面和转录稿，据此回答问题。

## 怎么工作

yt-dlp 下载，FFmpeg 抽帧，优先使用原生字幕；没有字幕时用本地 WhisperX 或 Groq/OpenAI 转录。配置 Gemini key 后，可改由 Google 的视频模型看完整视频。

## 优点

- 有字幕的视频可以不用任何 API key。
- 安装说明覆盖主流 Agent，对非开发者友好。
- 文档写明只有转录稿时不能推断画面内容，能减少编造。
- MIT 协议，17 个测试相关文件。

## 风险与局限

- 只有 1 位提交者，最近提交是 9 月 25 日；开放 issue 和 PR 有 241 个。
- 不能在 Claude Chat 或 Cowork 里用。
- 依赖 yt-dlp，平台改版会导致下载失败，下载也需遵守平台条款。
- 本地模式靠抽帧，快速动作可能漏掉。

## 适合谁

要总结、检索或分析视频的人。想知道视频怎么做出来的，用 rea-video。

---
依据：README、SKILL.md、LICENSE、目录结构与提交记录。未实际安装运行，功能描述来自项目自述。
