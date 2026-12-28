# 总体分析与选型建议

简体中文 | [English](ANALYSIS.en.md)

写于 2026-12-28，基于当时收录的 140 个项目，其中 32 个有深度报告。判断来自文档、代码结构和提交记录，未实际出片对比。

## 直接给建议

| 你要做的事 | 首选 | 原因 | 备选 |
|---|---|---|---|
| 剪真人口播、访谈 | [video-use](reports/browser-use__video-use.md) | 按词剪切，成片自检 | [ffmpeg-skill](reports/kajisho5__ffmpeg-skill.md)，不上传素材 |
| 产品宣传片 | [video-shotcraft](reports/Vincentwei1021__video-shotcraft.md) | 用真实页面，可导出剪映草稿 | [cinetic](reports/Leonxlnx__cinetic.md) |
| 几分钟出一条发布视频 | [brag](reports/latent-spaces__brag.md) | 一条命令 | – |
| 有艺术风格的短片 | [huashu-art-motion](reports/alchaincyf__huashu-art-motion.md) | MIT，中文原生 | [lemo-opuscar](reports/lemomo-ai__lemo-opuscar.md)，风格更多但文档禁止商用 |
| 短剧、漫剧 | [drama-skills](reports/zenstory-ai__drama-skills.md) | 从点子到成片 | [shuohao-skills](reports/eternityspring__shuohao-skills.md)，前期设计更严 |
| 一分钟知识解说 | [video-explainer](reports/petergyang__video-explainer.md) | 有质检和审片页，默认免费可跑 | – |
| 长视频切片 | [autoclip](reports/zhouxiaoka__autoclip.md) | 本机运行，可离线 | [claude-shorts](reports/AgriciDaniel__claude-shorts.md)，已停更 |
| 不出镜的解说频道 | [stickman-video-director](reports/doorlessai__stickman-video-director.md) | 可纯代码出片 | video-talkcraft |
| 拆解爆款 | [rea-video](reports/JuneYaooo__rea-video.md) | 逐镜头判断制作方式 | [claude-video](reports/bradautomates__claude-video.md)，通用问答 |
| 批量做广告变体 | [hypit](reports/hypit-ai__hypit.md) | 换人换词不用重做 | – |
| 自己开发视频工具 | [HyperFrames](reports/heygen-com__hyperframes.md) | Apache-2.0，生态大 | [Remotion Skill](reports/remotion-dev__skills.md) |

**只想先装三个**：video-use（剪素材）、video-shotcraft（做动效片）、rea-video（拆解参考片）。三者分工不重叠。

## 怎么定画风

| 需求 | 看这个 | 注意 |
|---|---|---|
| 挑 AI 视频画风、抄提示词 | [frame-atlas](reports/lhlGitHub__frame-atlas.md) | 不是 Skill，没有授权声明 |
| 按编号定手绘画风和版式 | [handraw-style](reports/yang0__handraw-style.md) | 主要做静态图 |
| 选好风格直接出片 | [lemo-opuscar](reports/lemomo-ai__lemo-opuscar.md)、[huashu-art-motion](reports/alchaincyf__huashu-art-motion.md) | 前者文档禁止商用 |
| 看代码动画能做成什么样 | [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles)、[animation-styles](https://github.com/deenukhan/animation-styles) | 尚无深度报告 |

## 看到的趋势

1. **用代码画视频成了主流。** 140 个里代码生成与画风两类合计 67 个，超过 AI 生成与提示词类（20 个）。它的好处是文字清晰、可反复修改、没有生成费用；代价是写实画面做不了。
2. **底座向 HyperFrames 和 Remotion 集中。** 前者写 HTML、Apache-2.0；后者写 React、公司使用可能要付费。选 Skill 时先看它绑定哪个底座。
3. **竞争重点从能出片转到出好片。** 较强的项目都有成片自检、节奏检查或镜头库，而不只是一段提示词。
4. **花钱前先确认成为共识。** OpenMontage、drama-skills、video-use 都把人工确认放在动手或付费之前。
5. **这个领域非常新。** 68 个项目（49%）创建于 2026 年 9 月以后，半年后的格局很可能不同。

## 选之前要查的四件事

- **许可证。** 24 个项目是 GitHub 识别不出的自定义许可证，7 个仓库没有许可证，4 个是 AGPL-3.0。hypit 限制做 SaaS，lemo-opuscar 的文档和 huobao-drama 整个项目禁止商用，这些在 README 首屏都不显眼。
- **是否还在维护。** 31 个项目最近两个月没有推送。
- **真实费用。** Skill 免费，不代表出片免费。转录、生图、生视频、配音通常各收各的钱。
- **star 的含金量。** 有的仓库只有 1 次提交却有上万 star。请结合提交记录、测试和 issue 处理情况一起看。

另外，Skill 会让 Agent 在你的电脑上执行脚本。安装前看一遍 `SKILL.md` 和 `scripts/`，不要把 API key 写进仓库。
