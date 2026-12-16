# Open Claw Continuous Work

同一套持续工作规则，可以粘贴到对话、加入项目指令，或作为 Skill 安装。适合批量处理文件、调试、调研和跨助手接力。保留原来的技能名，已有安装可以直接更新。

## 开工前先选一次

先发任务，助手会问 **“本次任务如何管理上下文？”**。有原生单选工具时优先弹出选项。没有时可以使用本地弹窗或在对话里回复编号。确认后直接开始，关闭弹窗、超时或未回复都会保持等待。

| 选项 | 到达交接条件后 |
| --- | --- |
| 1 · 手动接力（推荐） | 给出摘要和续做指令，暂停等你换对话 |
| 2 · 自动接力 | 允许在同一工作区新开一个对话并传入摘要继续。缺少接口时转为手动接力 |
| 3 · 仅当前对话 | 不主动压缩或换对话。遇到实际溢出风险时汇报并暂停 |
| 4 · 自定义 | 先设置保存百分比、压缩百分比、次数和手动或自动接力方式，再开始工作 |

手动和自动接力默认在 60% 时保存，75% 时尝试压缩，确认压缩 3 次或空间不足时交接。仅当前对话模式不影响客户端自身的自动压缩。你可以在任务里直接指定模式，例如“本次选手动接力”。同一任务中断后沿用选择，新任务会重新询问。

## 通用模板

1. 复制[持续工作通用指令](templates/continuous-work.md)到能接收文本指令的助手中。
2. 发送你的目标和限制。需要填写示例或更换助手时，使用[任务与交接模板](templates/task-and-handoff.md)。
3. 交接时一并提供必要材料。不同助手未必共享文件、授权或聊天记录。

只使用对话时可以直接粘贴下面的简版，把最后一行替换成自己的任务。

```text
开工前用单选弹窗让我选，无法弹窗就显示文字菜单。收到有效选择之前不执行，取消或超时不默认同意。
1 手动接力，生成摘要后暂停。2 自动接力，允许在同一工作区开新对话并传入摘要继续。
3 仅当前对话，不主动压缩或换对话。4 自定义，先问保存与压缩百分比、压缩次数和接力方式。
前两项默认窗口用到 60% 时保存，75% 时尝试原生压缩，成功 3 次或空间不足时交接。工具不支持时手动交接。
同一任务沿用已确认的选择。在已有授权和预算内持续推进，直到逐项验证通过或确实受阻。
遇到问题先换方法，能独立完成的部分先做。不要停在计划或进度汇报。
恢复时核对实际状态，避免重复提交。只报告实际做过和验证过的事。
无法继续时留下已完成项、证据、阻塞点和下一步。收到暂停要求立即停止新操作。
任务｜将我提供的三份会议记录整理成一张行动表，按原文核对负责人和截止日，缺失处标为待确认。
```

## 放进项目指令

经项目维护者同意，把通用指令合并进已有文件，保留原有规则。按实际使用的客户端选一处即可。无需同时加载多份相同内容。

| 客户端 | 项目指令入口 |
| --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Cursor](https://cursor.com/docs/context/rules) | `AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/memory) | `CLAUDE.md` |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | `GEMINI.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) | `.github/copilot-instructions.md` |

## 使用 Skill

支持 [Agent Skills](https://agentskills.io/specification) 的客户端可使用[技能目录](open-claw-continuous-work/)。其中包含可选的桌面选择器。按客户端支持的方式启用后，用下面的请求试跑。

```text
用 $open-claw-continuous-work 修复导出 CSV 后中文乱码的问题。
拿含中文和逗号的样例导出，在目标软件中打开核对，再跑相关测试。
用中文汇报，不要提交或推送代码。
```

目标清楚时，无需单独列出验收清单。助手会根据现有信息选择可验证的标准并开始工作。确定上下文策略后，只有不同选择会显著影响结果或权限时，才会追问。

## 安装

下载仓库后，复制**直接包含 `SKILL.md` 的内层文件夹** `open-claw-continuous-work` 到对应目录。不要复制外层 `open-claw-continuous-work-main`。如果客户端已经识别旧版，直接在原位置更新，避免出现同名副本。

| 客户端 | Windows 用户目录 | macOS、Linux 或 WSL 用户目录 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `%USERPROFILE%\.agents\skills\` | `~/.agents/skills/` |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `%USERPROFILE%\.openclaw\skills\` | `~/.openclaw/skills/` |

以实际运行客户端的系统和配置为准。已使用 `~/.codex/skills/` 的 Codex 用户可以保留已识别的安装位置。Windows 原生客户端和 WSL 中的客户端可能使用不同的用户目录。

安装后，检查文件夹结构是否与下图一致。

```text
open-claw-continuous-work/
├── SKILL.md
├── scripts/
│   └── choose_context.py
├── references/
│   └── runtime.md
└── agents/
    └── openai.yaml
```

在 Codex 中输入 `$open-claw-continuous-work` 查找技能。若未出现，重新加载或重启客户端。OpenClaw 用户可以运行以下命令检查识别状态。

```sh
openclaw skills info open-claw-continuous-work
```

### 可选的本地弹窗

客户端没有原生选项工具时，允许执行脚本的本地桌面助手可以运行 [choose_context.py](open-claw-continuous-work/scripts/choose_context.py)。macOS 使用系统选择框，其他桌面系统使用 Python 3 的 Tkinter。纯聊天、远程终端或缺少图形环境时直接使用文字菜单。

在仓库根目录可用以下命令预览。脚本只返回一次选择结果，不写偏好文件、不启动任务。选择“自定义”后，在对话里填写参数。

```sh
python3 open-claw-continuous-work/scripts/choose_context.py --lang zh
```

## 执行时会发生什么

| 场景 | 助手应当怎样处理 |
| --- | --- |
| 一项检查缺少访问权限 | 先完成其余独立工作，再说明具体缺什么。 |
| 测试连续报同一错误 | 缩小复现范围或换一种诊断方式，避免原样反复运行。 |
| 点击提交后超时 | 先查目标系统是否已有记录。结果不明时保留待核实状态，避免重复提交。 |
| 你问“进度怎么样” | 简短汇报后继续。说“先暂停，只汇报”则停止新操作，说明仍在运行的任务。 |
| 命令成功但文件为空 | 核对文件内容，继续排查，不能仅凭退出码宣告完成。 |

持续工作不会扩大授权范围。删除数据、系统级安装、付费、提交、推送、部署和对外发送等操作需要明确授权。已经授权且目标和影响没有变化的步骤无需反复确认。

## 长任务如何控制上下文

下面的规则适用于手动和自动接力。选择自定义时，以确认的设置替换相应默认值。窗口占用指当前上下文使用量占可用容量的比例。平台原生的自动压缩也会计入。

| 触发条件 | 处理方式 |
| --- | --- |
| 占用达到 60% | 保存进度、证据和下一步，大块输入先筛选 |
| 占用达到 75% | 保存后尝试一次原生压缩，复查结果。无接口时限制新增内容 |
| 同一会话第 3 次确认压缩成功 | 即使压缩后只占用 30%，仍为未完成的任务生成交接，并尝试换新对话 |
| 无法压缩且达到 85%，或压缩失败、压缩后仍达 75%、收到溢出警告 | 提前交接，避免反复压缩 |
| 无占用数据 | 每 10 次工作工具调用或 5 轮实质对话记录一次，先到为准。连续 3 个周期未观察到成功压缩则交接 |

选择自动接力或使用[自动交接授权示例](templates/task-and-handoff.md#启用自动交接)可以明确允许本任务在同一工作区换新对话。旧会话停止操作，新会话核对任务后接手。新会话重置自身计数，继承任务限制与剩余预算。已完成、暂停或超出预算的任务不会自动开新对话。

这些规则在助手运行时生效。聊天框里能使用的命令未必能由助手直接调用。没有压缩或新建对话接口时，助手会保留精简交接，必要时请你手动粘贴到新对话。写摘要不会缩小已经占用的窗口。参见[各客户端的上下文控制方式](open-claw-continuous-work/references/runtime.md#context-controls)。

## 断点续做

长任务需要交接时，助手可在任务目录维护一份 `OPENCLAW_CONTEXT.md`，记录目标、限制、验证结果、改动、待核实的操作以及接下来要做的事。若不适合写文件，则在对话中总结。不要把凭证或私密记录放进交接文件或提交到仓库。

```text
只整理这次任务的交接记录，保存到 OPENCLAW_CONTEXT.md 后暂停。
```

下次在同一工作目录开始会话时，可以这样继续。

```text
用 $open-claw-continuous-work 从 OPENCLAW_CONTEXT.md 接着做。
先核对当前文件和运行中的任务，再完成剩余检查，沿用之前的限制。
```

## 跨轮执行与定时任务

保存交接文件有助于恢复任务。自动开始下一轮或定时执行需要客户端提供相应功能。使用支持 Goal 的客户端时，可以在聊天输入框里尝试以下命令，先查看当前目标，避免重复创建。

- [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) 示例为 `/goal 修复 CSV 导出并用中文样例验证，保留全部现有测试，只做本地修改`。
- [OpenClaw Goals](https://docs.openclaw.ai/tools/goal) 示例为 `/goal start 修复 CSV 导出并用中文样例验证，保留全部现有测试，只做本地修改`。

目标显示为 active 时，仍要检查是否出现了新的执行记录。有些旧版 OpenClaw 能保存目标，却缺少后来合入的[回合结束后继续执行机制](https://github.com/openclaw/openclaw/pull/167897)。遇到停工时，先检查当前任务、权限、预算和已有进程，详见[运行时排查](open-claw-continuous-work/references/runtime.md)。

## English quick start

For any text-based agent, paste the [Chinese instructions](templates/continuous-work.md) and supply your task. For clients supporting skills, copy the inner `open-claw-continuous-work/` directory into your client's skills directory. Use `~/.agents/skills/` for Codex or `~/.openclaw/skills/` for OpenClaw with default settings. On native Windows, use `%USERPROFILE%` for the home directory. Update an existing recognized copy in place.

```text
Use $open-claw-continuous-work to fix the CSV export.
Verify that Chinese text and embedded commas survive a round trip.
Run the relevant tests. Keep changes local.
```

Before starting a new task, the agent waits for a context policy selection via a native picker, optional desktop dialog or chat. Choose manual handoff, automatic handoff, current chat only or custom settings. A confirmed choice carries over when resuming the same task.

The agent works through independent steps, checks uncertain submissions before retrying, and reports what it verified. Destructive, paid and externally visible actions need clear authorization. Ask for a handoff to save progress in `OPENCLAW_CONTEXT.md` where appropriate. Resume in the same workspace and verify live state before continuing. Scheduling future runs requires a separate scheduler.

## License

No license has been selected.
