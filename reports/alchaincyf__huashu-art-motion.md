# alchaincyf/huashu-art-motion

简体中文 | [English](en/alchaincyf__huashu-art-motion.md)

> **中文创作者做艺术风格动画的优选。**

[GitHub](https://github.com/alchaincyf/huashu-art-motion) · 分类：代码生成视频与动效 · 研究日期：2026-12-24

| Star | Fork | Fork/Star | 开放 issue+PR | 首次提交 | 最近提交 | 提交数（近 30 天） | 提交者 | 许可证 |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 9,039 | 880 | 9.7% | 2 | 2026-10-06 | 2026-12-22 | 36（8） | 2 | MIT |

## 它做什么

让 Agent 用代码画会动的画：36 种艺术风格、9 种解说动画语法，也能拆解并复刻参考动画，支持口播整片。

## 怎么工作

Skill 会按模型能力分两档：强模型可自由组合，其他模型走固定流程，先写镜头表再动手。交付必须通过 `scripts/deliver.py` 检查。安装 `npx skills add alchaincyf/huashu-art-motion`。

## 优点

- Skill 正文就是中文，规则具体到每屏字数和镜头用法。
- 列出常见做坏方式并设交付门禁，对弱模型也有约束。
- MIT 协议，有测试和 CI，近期仍在更新。

## 风险与局限

- 人物建议用 AI 生图逐帧合成，需要另配图片工具。
- 主要由作者一人维护，共 36 次提交。
- 部分演示使用马里奥等知名 IP，仿作商用有风险。
- 作者提醒有同名仿冒，只从 `alchaincyf` 账号安装。

## 适合谁

做艺术、历史、知识类视频的中文创作者。产品宣传片用同作者的 huashu-motion。

---
依据：README、SKILL.md、LICENSE、目录结构与提交记录。未实际安装运行，功能描述来自项目自述。
