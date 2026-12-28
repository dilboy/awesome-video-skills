# Analysis and recommendations

[简体中文](ANALYSIS.md) | English

Written 2026-12-28, based on the 140 projects listed at the time, 32 of them with in-depth reports. Judgements come from documentation, code structure and commit history, not from comparing rendered output.

## Recommendations

| What you want to make | First choice | Why | Alternative |
|---|---|---|---|
| Edit talking heads or interviews | [video-use](reports/en/browser-use__video-use.md) | Cuts by word and checks the result | [ffmpeg-skill](reports/en/kajisho5__ffmpeg-skill.md), no uploads |
| Product promo | [video-shotcraft](reports/en/Vincentwei1021__video-shotcraft.md) | Uses your real pages, exports JianYing drafts | [cinetic](reports/en/Leonxlnx__cinetic.md) |
| Launch video in minutes | [brag](reports/en/latent-spaces__brag.md) | One command | – |
| Short film with an art style | [huashu-art-motion](reports/en/alchaincyf__huashu-art-motion.md) | MIT; written in Chinese | [lemo-opuscar](reports/en/lemomo-ai__lemo-opuscar.md), more styles, but its docs bar commercial use |
| Short drama or motion comic | [drama-skills](reports/en/zenstory-ai__drama-skills.md) | From idea to finished cut | [shuohao-skills](reports/en/eternityspring__shuohao-skills.md), stricter pre-production |
| One-minute explainer | [video-explainer](reports/en/petergyang__video-explainer.md) | QA and review page, free by default | – |
| Clip long videos | [autoclip](reports/en/zhouxiaoka__autoclip.md) | Runs locally, works offline | [claude-shorts](reports/en/AgriciDaniel__claude-shorts.md), no longer updated |
| Faceless explainer channel | [stickman-video-director](reports/en/doorlessai__stickman-video-director.md) | Can work in pure code | video-talkcraft |
| Break down a viral video | [rea-video](reports/en/JuneYaooo__rea-video.md) | Judges how each shot was made | [claude-video](reports/en/bradautomates__claude-video.md), for general questions |
| Ad variants in bulk | [hypit](reports/en/hypit-ai__hypit.md) | Swap people and copy without starting over | – |
| Build your own video tool | [HyperFrames](reports/en/heygen-com__hyperframes.md) | Apache-2.0, large ecosystem | [Remotion skills](reports/en/remotion-dev__skills.md) |

**If you install only three**: video-use (edit footage), video-shotcraft (make motion pieces) and rea-video (break down references). Their jobs do not overlap.

## Settling on a look

| Need | Look at | Note |
|---|---|---|
| Pick an AI video style and copy prompts | [frame-atlas](reports/en/lhlGitHub__frame-atlas.md) | Not a skill; no license |
| Choose hand-drawn styles and layouts by number | [handraw-style](reports/en/yang0__handraw-style.md) | Mainly stills |
| Pick a style and get the film | [lemo-opuscar](reports/en/lemomo-ai__lemo-opuscar.md), [huashu-art-motion](reports/en/alchaincyf__huashu-art-motion.md) | The former's docs bar commercial use |
| See what code animation can look like | [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles), [animation-styles](https://github.com/deenukhan/animation-styles) | No in-depth report yet |

## Trends

1. **Drawing video with code is now mainstream.** The code-rendered and art-style categories hold 67 of the 140 projects, against 20 for AI generation and prompting. Text stays sharp, edits are easy and there are no generation fees. The trade-off is that it cannot do realistic footage.
2. **Foundations are converging on HyperFrames and Remotion.** The first uses HTML and is Apache-2.0; the second uses React, and companies may have to pay. Check which one a skill depends on.
3. **The contest has moved from producing a video to producing a good one.** The stronger projects have output checks, pace review or shot libraries, not just a prompt.
4. **Confirming before spending is common practice.** OpenMontage, drama-skills and video-use all ask for approval before they cut or pay.
5. **The field is very new.** 68 projects (49%) were created since September 2026, and the picture could look quite different in six months.

## Four things to check first

- **License.** 24 projects have custom licenses that GitHub cannot identify, 7 have none, and 4 are AGPL-3.0. hypit restricts SaaS use and lemo-opuscar's documentation and the whole of huobao-drama bar commercial use; neither is obvious at the top of the README.
- **Maintenance.** 31 projects have had no push in the last two months.
- **Real cost.** A free skill does not mean free video. Transcription, images, video and voice are often billed separately.
- **What the stars mean.** One repository has a single commit and more than ten thousand stars. Look at commits, tests and issue handling too.

Skills also let an agent run scripts on your computer. Read `SKILL.md` and `scripts/` before installing, and never commit API keys.
