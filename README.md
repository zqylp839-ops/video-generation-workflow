# 视频提示词

**v1.5.0** · [下载最新 ZIP](https://github.com/zqylp839-ops/video-generation-workflow/archive/refs/heads/main.zip) · [看五种平台写法](skills/video-generation-workflow/references/platforms.md)

新版可以按参考片中的真实时间点拆动作，为同一镜头选择构图和焦点，再适配目标入口。私人偏好只有在用户要求保存且宿主允许时才会写入安装目录之外的私有文件。更新技能无需把个人记录放进仓库。

可直接把下面一段发给 Codex。已安装旧版时先确认安装位置，避免同名冲突。

~~~text
请从 https://github.com/zqylp839-ops/video-generation-workflow 的 main 分支安装 skills/video-generation-workflow 到我的个人技能目录。若已有同名 Skill，请先备份并原位更新，保留其他配置。完成后验证入口与引用文件。
~~~

一个中文优先的 Codex Skill。可以从一句创意开始，也可以接手已有剧本、参考图、分镜或试片，输出能直接复制的视频提示词。

**个人模式**默认竖屏 9:16，把关键动作写到触发、变化和停稳，每个生成单元交一段完整提示词。**通用模式**可自定画幅、语言、精度和复制格式。明确指定的条件始终优先。

## 试一条

~~~text
$video-generation-workflow 参考视频只借开盖动作，产品按我的首图。改为 6 秒，留最后 1 秒展示瓶口。即梦里选了 Seedance 2.0，固定机位，只给一份中文提示词。
~~~

~~~text
$video-generation-workflow 固定俯拍，4 秒。把纸带拉到桌面的红线，手松开退出。全程不能越线。只给一段可复制提示词。
~~~

[看这条的完整写法和另外两个案例](skills/video-generation-workflow/references/examples.md)

~~~text
$video-generation-workflow 通用模式，横屏，按原剧本拆文字分镜。保留对白和剧情，标出每镜动作、声音、切点。不要出图。
~~~

~~~text
$video-generation-workflow 试片第 2 秒就碎了，应该第二次按压才裂。保留原来的镜头和时长，给我这一镜的完整修订稿。
~~~

## 安装与自定义

下载仓库后，将 [技能目录](skills/video-generation-workflow) 整个复制到项目的 `.agents/skills/` 下，确保入口位于 `.agents/skills/video-generation-workflow/SKILL.md`。已有同名版本时请先备份，避免同时启用两份。重新打开项目后用上面的调用语句测试。

无需 API 密钥即可编写文本。读取图片、听取音轨或实际生成视频取决于宿主工具和用户授权。本仓库不附带生成服务、第三方插件、私有素材或历史聊天。文中的时间点属于创作控制目标，模型执行效果需要试片确认。

## 工作流

写提示词无需运行代码。可选的 [本地视频取样脚本](skills/video-generation-workflow/scripts/inspect_clip.py) 使用 Python 3.9+ 和系统可用的 FFmpeg、ffprobe，生成缩略帧、相对时间码、候选切点和可选的音频选段。输出请放在私有工作目录。脚本不联网，画面和声音判断仍需实际查看。详见下表。

| 想调整的内容 | 阅读位置 |
| --- | --- |
| 任务入口、执行范围 | [SKILL.md](skills/video-generation-workflow/SKILL.md) |
| 默认偏好、细节层级 | [模式与精度](skills/video-generation-workflow/references/profiles.md) |
| 首尾帧、分镜、批量交付 | [参考与分镜](skills/video-generation-workflow/references/direction.md) |
| 材质、时间轴、声音、试片修订 | [编写与复核](skills/video-generation-workflow/references/review.md) |
| 图生视频、跨镜续写、口型与卡点 | [动作与接续](skills/video-generation-workflow/references/motion.md) |
| 手部遮挡、包装一致性、循环接缝 | [产品与循环](skills/video-generation-workflow/references/product-loop.md) |
| 即梦、Seedance、可灵、Veo、Runway | [平台写法与官方资料](skills/video-generation-workflow/references/platforms.md) |
| 参考片取样、动作分析、节奏换算 | [参考片拆解](skills/video-generation-workflow/references/analysis.md) |
| 调度、构图、焦点与灯光 | [导演与摄影](skills/video-generation-workflow/references/directing.md) |
| 保存、限定范围、停用和删除偏好 | [私人经验](skills/video-generation-workflow/references/lessons.md) |

## 方法参考

以下资料启发了新版的检查方法。中文规则和示例独立编写，无需安装这些项目。

- [reav](https://github.com/kunchenguid/reav)（[MIT](https://github.com/kunchenguid/reav/blob/main/LICENSE)）启发了按时间点记录画面证据的方式。取样工具为独立实现。
- [DirectorSKILL](https://github.com/wuwangzhang1216/DirectorSKILL/blob/main/SKILL.md)（[MIT](https://github.com/wuwangzhang1216/DirectorSKILL/blob/main/LICENSE)）启发了先安排角色动作、再选择机位的流程。

- [Scenario Inc. · Scenario Video Ads](https://github.com/scenario-labs/skills/blob/main/skills/scenario-video-ads/SKILL.md)（[MIT](https://github.com/scenario-labs/skills/blob/main/LICENSE)）启发了产品特征与原图的逐项对照。
- [Google · Gemini Omni Flash API](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-omni-flash-api/SKILL.md)（[Apache 2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE)）提供了循环使用相同首尾参考的思路。具体功能以使用的模型入口为准。

- [Scenario Inc. · Scenario Seedance Storyboard](https://github.com/scenario-labs/skills/blob/main/skills/scenario-seedance-storyboard/SKILL.md)（[MIT](https://github.com/scenario-labs/skills/blob/main/LICENSE)）帮助梳理跨镜姿态和支撑关系。
- [vargai Inc. · Varg Video Prompting](https://github.com/vargHQ/skills/blob/main/varg-video-prompting/SKILL.md)（[MIT](https://github.com/vargHQ/skills/blob/main/LICENSE)）启发了原图纠偏和对白检查。
- [Serge Shima · Visual Skills / Video](https://github.com/smixs/visual-skills/blob/main/video/SKILL.md)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）启发了镜头信息变化与高潮、尾帧的区分。这里结合产品展示和保留原稿的需要重新设计。
- [Runway 图生视频指南](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) 与 [Google 视频生成建议](https://docs.cloud.google.com/gemini/platform/models/video/best-practice) 用于核对首图运动线索与动作描述方式。

本仓库原创内容采用 [MIT 许可证](LICENSE)。外部资料遵循各自许可。
