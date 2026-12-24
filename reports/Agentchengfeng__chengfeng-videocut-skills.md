# Agentchengfeng/chengfeng-videocut-skills

简体中文 | [English](en/Agentchengfeng__chengfeng-videocut-skills.md)

> **中文口播剪辑思路很好，但目前安装门槛高，建议先观望。**

[GitHub](https://github.com/Agentchengfeng/chengfeng-videocut-skills) · 分类：剪辑与后期 · 研究日期：2026-12-24

| Star | Fork | Fork/Star | 开放 issue+PR | 首次提交 | 最近提交 | 提交数（近 30 天） | 提交者 | 许可证 |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 3,343 | 414 | 12.4% | 21 | 2026-01-30 | 2026-09-20 | 144（0） | 2 | Apache-2.0 |

## 它做什么

剪中文口播：逐词转录、词典修字、分五轮找口误和重复、人工复核，最后导出，另有字幕和画面能力。

## 怎么工作

Skill 只产出删词账本，不直接切文件；复核在配套的 Studio 里完成。用户改过的地方会沉淀为偏好和词典，下次沿用。

## 优点

- 先改账本、确认后再切，避免不可逆操作。
- 每轮只找一类问题，比一次性全找更稳。
- 针对中文口误和专有名词设计。

## 风险与局限

- **版本不匹配**：README 写明新增的工作台 Skill 要求 Runtime 0.5.9 以上，而公开下载仍是 0.4.11。
- 现在是 Codex 插件入口，核心 Runtime 和 Studio 在另一个仓库，Claude Code 用户不能直接照装。
- Runtime 的自动准备以 macOS arm64 为主。
- 转录走云端，仓库近 30 天没有提交。

## 适合谁

使用 Codex 和 Apple 芯片 Mac 的中文口播作者。其他人先用 video-use，或借鉴它的五轮扫描方法。

---
依据：README、SKILL.md、LICENSE、目录结构与提交记录。未实际安装运行，功能描述来自项目自述。
