# 7water-creator-skills

一套给中文创作者使用的研究、选题、修稿和封面工作流。保留原版的理论研究、资料核查、语气约束与修稿细节；个人账号资料和私人保存路径由使用者自行配置。

| Skill | 用途 |
| --- | --- |
| [`topic-to-outline`](skills/topic-to-outline/README.md) | 从一句话题形成研究简报。按领域寻找理论、行业研报、学术研究、官方数据、政策或文本证据。 |
| [`writing-doctor`](skills/writing-doctor/README.md) | 按作者原声修稿，检查标题、正文和证据；按需调整论述顺序，或根据 SRT 整理目录与表达建议。 |
| [`podcast-prep`](skills/podcast-prep/SKILL.md) | 把议题、短视频选题或零散观点展开成半结构化播客准备卡，含时间分段、追问、材料提示和录制救援。 |
| [`cover-maker`](skills/cover-maker/README.md) | 用照片、意象、纯文字或拼贴制作封面，保留原标题与人物主体，处理构图、文字层级和成品比例。 |

## 用同一条想法试用

任选一句即可。根据你的材料替换引号内的内容，不需要依次运行。

| 你想完成什么 | 可以直接说 |
| --- | --- |
| 挑战观点 | 使用 $topic-to-outline，陪我想“搬到海边就更自由”，只找一个反例。 |
| 找证据或排提纲 | 使用 $topic-to-outline，帮我查当地通勤数据，注明年份和范围。再用我的经历搭三段结构。 |
| 挖故事 | 使用 $podcast-prep，采访我搬家后第一周的变化，一次一问，我说收束时出卡。 |
| 保留原话 | 使用 $writing-doctor，只移动下面的完整段落，校验后给我新顺序。 |
| 做成品 | 使用 $cover-maker，标题只写“搬到海边以后”，画一只搬家纸箱，箱口涌出海浪，做横竖两版。 |

调序校验可用 Python 3.9+ 运行 `python skills/writing-doctor/scripts/check_order.py before.txt after.txt`。输入为 UTF-8 空行分段文本或 JSON 字符串数组。返回 0 表示段落内容及次数一致，1 表示有差异，2 表示输入错误。它不判断表达质量或富文本格式。联网研究和图像制作依赖当前环境的工具，单独使用无需绑定特定账号或云文档。

## 使用

将所需的 `skills/<名称>/` 整个目录复制到 Agent 的 Skill 目录，保留 `SKILL.md`、`references/`、`scripts/` 和 `agents/` 的相对位置。四个 Skill 可以配合，也可单独使用。

```text
使用 $topic-to-outline：研究“留学生毕业后找工作”，比较学校官方数据和就业统计，再做内容简报。
使用 $writing-doctor：只修标题、开头和证据跳步，保留我原句与语气。
使用 $podcast-prep：把“为什么年轻人不想上班”做成一张20分钟单人播客提词卡。
使用 $cover-maker：用这张图片和我的原标题做 3:4 与 4:3 封面。
```

需要建立个人配置时，粗略说清：内容领域和读者、偏好的理论或意识形态视角、需要什么资料、希望保留的语气与表达习惯。不确定的项目可以写“待定”。[配置模板](skills/topic-to-outline/references/creator-profile.md)只作提示，不要求完整填表。按领域选择理论与来源可参考[研究地图](skills/topic-to-outline/references/domain-research-map.md)。

研究地图中的商业、小说、留学、女性成长等领域只是演示方法；遇到任何新领域，都按问题类型、理论视角和证据需求重新建立地图。

`writing-doctor` 保留原版较强的默认语气规则；作者可以在本轮说明自己的特例。固定频道介绍、CTA 四件套和归档位置须由作者提供或启用，不包含任何个人账号的私有配置。

研究时区分事实、理论解释与作者判断；不编造案例、数字和引语。许可协议：[MIT](LICENSE)。
