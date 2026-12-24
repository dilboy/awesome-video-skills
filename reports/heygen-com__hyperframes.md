# heygen-com/hyperframes

简体中文 | [English](en/heygen-com__hyperframes.md)

> **首选底座。** 清单里工程投入最大的一个，多个热门 Skill 直接建在它上面。

[GitHub](https://github.com/heygen-com/hyperframes) · 分类：代码生成视频与动效 · 研究日期：2026-12-24

| Star | Fork | Fork/Star | 开放 issue+PR | 首次提交 | 最近提交 | 提交数（近 30 天） | 提交者 | 许可证 |
|--:|--:|--:|--:|---|---|--:|--:|---|
| 113,233 | 10,678 | 9.4% | 330 | 2026-03-10 | 2026-12-24 | 9650（1676） | 213 | Apache-2.0 |

## 它做什么

HeyGen 开源的视频框架：用 HTML、CSS、JavaScript 写画面，确定性地渲染成 MP4。可以从零生成，也可以剪自己的素材或仿制参考视频。除了命令行和 Agent Skill，还有浏览器版和桌面版 Studio。

## 怎么工作

渲染器用无头 Chrome 逐帧定位画面，再由 FFmpeg 编码，所以同样的输入得到同样的输出。安装 `npx skills add heygen-com/hyperframes`，需要 Node.js 22.19+ 和 FFmpeg。Skill 按用途拆开，例如 `/reverse-any-video` 仿制视频、`/style-sampling` 做系列解说。

## 优点

- 不要求 React，Agent 写 HTML 的门槛比写 Remotion 组件低。
- Apache-2.0，商用限制少。
- 213 位提交者，近 30 天 1,676 次提交，仓库里约 4,400 个测试相关文件。
- 已有生态：brag 直接基于它，video-use 用它做动画叠加。

## 风险与局限

- 迭代极快，已有 783 个 tag，正式项目应锁定版本。
- 背后是商业公司：Studio 有免费额度和每月 25 美元的 Pro 版，高级生成模型走付费额度。纯本地渲染不受影响。
- 文档提到隐私与遥测说明，介意的话先看一遍。

## 适合谁

想长期用代码做视频、需要稳定底座的人。只想要成品效果，可以先用建在它上面的 brag。

---
依据：README、SKILL.md、LICENSE、目录结构与提交记录。未实际安装运行，功能描述来自项目自述。
