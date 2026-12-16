# 视频提示词

一个中文优先的 Codex Skill。可以从一句创意开始，也可以接手已有剧本、参考图、分镜或试片，输出能直接复制的视频提示词。

**个人模式**默认竖屏 9:16，把关键动作写到触发、变化和停稳，每个生成单元交一段完整提示词。**通用模式**可自定画幅、语言、精度和复制格式。明确指定的条件始终优先。

## 试一条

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

| 想调整的内容 | 阅读位置 |
| --- | --- |
| 任务入口、执行范围 | [SKILL.md](skills/video-generation-workflow/SKILL.md) |
| 默认偏好、细节层级 | [模式与精度](skills/video-generation-workflow/references/profiles.md) |
| 首尾帧、分镜、批量交付 | [参考与分镜](skills/video-generation-workflow/references/direction.md) |
| 材质、时间轴、声音、试片修订 | [编写与复核](skills/video-generation-workflow/references/review.md) |

采用 [MIT 许可证](LICENSE)。
