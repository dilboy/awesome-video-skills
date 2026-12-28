# AgriciDaniel/claude-shorts

简体中文 | [English](en/AgriciDaniel__claude-shorts.md)

> **思路清楚，但已停更八个多月。** 要切竖屏短片，先看更活跃的方案。

[GitHub](https://github.com/AgriciDaniel/claude-shorts) · 分类：剪辑与后期 · 研究日期：2026-12-28

| Star | Fork | Fork/Star | 开放 issue+PR | 首次提交 | 最近提交 | 提交数（近 30 天） | 提交者 | 许可证 |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 1,026 | 185 | 18.0% | 9 | 2026-02-16 | 2026-04-10 | 27（0） | 3 | MIT |

## 它做什么

从长视频里挑片段，改成 1080×1920 竖屏，加动画字幕，按 YouTube Shorts、TikTok、Reels 导出。

## 怎么工作

faster-whisper 逐词转录，Claude 读全文给 8 到 12 个候选打分，你确认后按词和静音点对齐切口，用 Remotion 渲染。

## 优点

- 剪之前先给候选和评分，由你确认。
- 切口对齐到词和句子边界。
- 录屏素材会跟踪鼠标移动裁切画面。
- 转录在本机完成。

## 风险与局限

- 最近一次提交是 2026-04-10。
- 建议用 NVIDIA 显卡；依赖里有 PyTorch、MediaPipe、OpenCV，安装较重。
- 依赖 Remotion，较大的公司使用可能要购买授权。
- 没有找到测试文件，README 的演示视频仍写着待补。

## 适合谁

有英伟达显卡、愿意自己修环境问题的人。

---
依据：README、SKILL.md、LICENSE、目录结构与提交记录。未实际安装运行，功能描述来自项目自述。
