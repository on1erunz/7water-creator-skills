---
name: cover-maker
description: 制作照片、概念意象、纯文字或拼贴封面，检查标题与缩略图。可直接从标题制作，也可用指定真图、原照或风格参考。
---

# Cover Maker

## 按内容选择画面

先确定画面，再用可用的出图工具制作。“只写标题”约束文字数量，“无人物”约束主体类型，两者都不等于无图。除明确要求纯排字、无图或已有版式限定外，默认设计与内容直接相关的可辨认图案。先用一句话说明主体在做什么、与标题有什么关系，再将主体、动作、图文位置、精确标题和禁用元素传给工具。遮住标题仍应看出主题线索，纸纹和色块不能代替主体。

以明确要求为先。没有指定时根据标题最值得让人记住的部分选一种，并直接制作。图片可作为主体、风格参考或文字参考，只使用被指定的部分。

- **真实照片**。身份或现场是重点时用原照。要求原图保真时保留原始主体像素，整体等比缩放，检查脸、手、姿势和抠图边缘。只让生成工具制作背景或装饰，再合成原照。工具做不到时明确说明，不将重绘称为原照。
- **概念意象**。用一个能承载情绪或冲突的具体物象。先确定它与标题的关系，留出文字位置。无人物要求下不加人脸或剪影。
- **纯文字**。用断行、字号与留白建立阅读顺序。仅明确要求无图时启用，不补结论、角标、署名或人物。
- **拼贴**。从参考图提取材质、配色和物件关系，按本题替换道具，不照抄原图文字。让物件形成一个动作，再明确哪些字需要强调，用纸张、描边、色块或剪报字组织层次。仅要求换字体时锁定原图和其余布局。

使用可用的图像制作工具输出成品。用户只要方案时交付构图即可。下文为可选的照片评论风格预设，仅在匹配时使用，人物、上下双标题和满版排字不跨模式套用。按指定比例分别构图，未指定且无平台规范时默认 3:4 和 4:3。
横竖版分别安排主体和标题，按已知平台裁切区避让，未知时留出四边余量。交付前逐张打开成品，核对尺寸、标题每个字、引号和标点，再缩到约 180 像素宽检查第一眼读到的词、裁切和对比度。图案缺失或被文字挤成小装饰时重新构图。错字优先改用独立文字层重排。无法预览时说明未验证部分，不声称通过。

需要强对比照片评论风格时再读[构图和提示词示例](references/photo-commentary.md)。交付实际文件和比例，保留旧版本。

Output folder rule:
- Save final cover files under the user's chosen output folder. If none is given, use a clearly named folder under the current workspace.
- At the first new visual output in a conversation/topic, create one folder for that conversation or topic.
- Reuse that same folder for every later cover, background, variant, or related visual produced in the same conversation/topic.
- Do not default to separate top-level `covers\` or `backgrounds\` folders.
- Name cover files by type and ratio, for example `<topic-slug>-cover-3x4.png` and `<topic-slug>-cover-4x3.png`, so they can sit beside background files in the same folder.
- If the user explicitly names an output folder, use that folder and keep all related assets there.
