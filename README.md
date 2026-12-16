# Open Claw Continuous Work

AI 接到任务后会继续做、检查结果、记下进度。用户可以选择由谁开新对话，也可以先检查 AI 有没有这个能力。

**[下载最新版](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip)** · [不安装，直接复制到聊天里](templates/continuous-work.md) · [看看怎么下达任务](templates/task-and-handoff.md)

## AI 工作设置

用户选好四项，点 **确认选择**。关闭弹窗或点取消，AI 不会开始任务。

| 设置 | 推荐选项 | 其他选项 |
| --- | --- | --- |
| AI 怎么做 | AI 遇到重要决定时先问用户 | AI 自主完成 / 每完成一段等用户检查 |
| 对话太长怎么办 | AI 整理进度，用户开新对话 | AI 开新对话并继续 / 只在当前对话工作 / 用户设置条件 / 只检查 AI 能否换对话 |
| AI 什么时候向用户汇报 | 有重要进展时 | 每 10 分钟 / 每 30 分钟 / 只在结束时 |
| AI 最多工作多久 | 做到完成或确实受阻 | 最多 1 小时 / 用户填时长 |

用户选择自定义条件后，AI 会在聊天里问清楚再动手。没有弹窗时，用户可以直接回复“按推荐开始”。

## 先看看 AI 能不能换对话

在第二栏选 **“只检查 AI 能否换对话，暂不开新对话”**，或直接发一句 **“检查 AI 能否换对话”**。即使已保存偏好，也可以单独检查。

- **用户同意后，AI 可开新对话继续**。当前软件提供了新建对话、传入进度和继续工作的工具。
- **当前需要用户开新对话**。缺少必要功能，AI 会说明缺哪一步。需要换对话时，AI 可以整理一份可复制的进度说明。
- **暂不确定 AI 能否换对话**。AI 无法确认新对话能否收到进度或访问原来的材料。单独预览弹窗时也会显示这一项。

检查只查看当前可用的功能。不会真的开新对话、发送消息、开始任务或覆盖已保存的设置。正式换对话前，AI 会再检查一次。

## 记住设置

勾选“记住本次设置，下次直接用”后，本机只保存四项选择及相关数字，不保存任务内容、账号或操作权限。同一件事中途换对话会沿用原来的选择。

| 用户可以说 | AI 会怎么做 |
| --- | --- |
| 查看工作设置 | 列出已保存的选择 |
| 重新设置 | 打开窗口并显示上次的选择。再次勾选“记住本次设置”才会替换旧设置 |
| 忘记设置 | 删除保存的偏好，下次重新问 |
| 这次只做 20 分钟 | 只改这一次，保留之前的默认值 |

选择“AI 自主完成”仍然要遵守用户的限制。即使选了“只在结束时”，重要的授权或检查仍需用户确认。换对话不会重新计算任务时长。

## 三种用法

- **只用聊天**。复制[通用指令](templates/continuous-work.md)，再说明任务。聊天软件不能保存偏好时，只在当前任务里记住。
- **在电脑上用**。安装下面的技能。可以用设置窗口、记住偏好和保存进度。
- **长时间工作**。如果当前软件支持自动继续、打开新对话或定时运行，可以结合这些功能使用。先确认它们已实际启动。安装这个技能本身不会让关掉的软件自动运行。

## 在 Windows 上安装

1. [下载压缩包](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip)，右键点“全部解压”。
2. 打开解压后的文件夹，找到里面的 `open-claw-continuous-work`。打开它应该能直接看到 `SKILL.md`。复制这个文件夹。
3. 打开文件资源管理器，在地址栏粘贴下表中对应的路径，按回车。没有 `skills` 文件夹就新建一个。
4. 粘贴刚才复制的文件夹，重新打开 AI。已经装过的，在原位置更新即可，不用装两份。

| 使用的 AI | Windows 地址栏里填这个 | Mac 或 Linux 的安装位置 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `%USERPROFILE%\.agents\skills\` | `~/.agents/skills/` |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `%USERPROFILE%\.openclaw\skills\` | `~/.openclaw/skills/` |

Mac 和 Linux 用户把同一个文件夹复制到表中对应的位置。如果用户在 Windows 的 Linux 环境（WSL）里运行 AI，按 Linux 路径安装。

设置保存在本机用户目录下，文件名是 `.config/open-claw-continuous-work/preferences.json`。更新技能时可以保留它。

### 试一下

把这句话发给 AI。

```text
用 $open-claw-continuous-work 把 1、7、10、9、3 从小到大排列，再算出总和。
```

没有保存过设置时，AI 应先等用户选。选完后，正确结果是 **1、3、7、9、10，合计 30**。

Windows 桌面版可以用系统自带的 PowerShell 弹窗，**不用安装 Python**。如果电脑不允许运行脚本，直接在聊天里选就行，不用改电脑的安全设置。

<details>
<summary>只想试弹窗，不想启动任务？</summary>

打开能看到 `SKILL.md` 的文件夹。在 Windows 文件资源管理器地址栏输入 `powershell` 并按回车，再粘贴这一行。

```powershell
powershell.exe -NoProfile -STA -File ".\scripts\choose_context.ps1" -Action preview -Lang zh
```

在 Mac 或有桌面的 Linux 上，可以在同一个文件夹打开终端，运行下面的命令。需要 Python 3.8 或更高版本，Linux 还需要 Tkinter。

```sh
python3 scripts/choose_context.py --action preview --lang zh
```

这两条命令只打开选择框。选完会显示结果，不会开始工作，也不会记住偏好。选择自定义设置后，实际使用时由 AI 在聊天里继续询问。

</details>

## 不想安装也能用

把[通用指令](templates/continuous-work.md)复制到聊天里，再说明任务。也可以直接试这段简版。

```text
开始前先让用户选择怎么做、对话太长怎么办、多久汇报、最多做多久。选完再开始。
用户说“按推荐开始”时，重要的事由 AI 先问用户，有进展时汇报，做到完成或确实受阻。
对话太长时，AI 记下进度，用户开新对话。用户可先检查 AI 是否支持自动换对话。仅在用户要求时保存选择。
发现结果不对先找原因，换个办法修好再核对。不要重复提交同一件事。
结束前对照用户的原话查漏补缺，能做的接着做。时间到了或用户要求暂停就停下。
任务是把三份会议记录整理成待办清单，列出负责人和截止日，没提到的写“待确认”。
```

想让同一项目里的 AI 一直遵守这些规则，可以把通用指令加到它已有的说明文件中，保留原有内容。

| AI | 说明文件 |
| --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Cursor](https://cursor.com/docs/context/rules) | `AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/memory) | `CLAUDE.md` |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | `GEMINI.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) | `.github/copilot-instructions.md` |

## 换对话后怎么继续？

AI 会把做完的事、还差什么和下一步记在任务文件夹的 `OPENCLAW_CONTEXT.md` 里。不能写文件时，直接给用户一段可复制的文字。开新对话后，可以这样说。

```text
用 $open-claw-continuous-work 读一下 OPENCLAW_CONTEXT.md，接着上次的任务做。
先看看文件有没有变化，已经提交过的内容别再提交。
```

如果换了 AI，记得把需要的材料一起带过去。新 AI 不一定能看到原来的文件。发消息、付款、删除重要数据、对外发布等操作仍需用户明确同意。

## AI 怎么知道做完了？

比如用户让 AI 整理 100 笔订单，表里正好 100 行，还可能漏了一笔、重复了一笔。AI 会对照原表核对订单号，再独立复算金额。发现不对就找原因、改完重查。提交后没收到回复，会先查原来的结果，避免重复提交。

长任务里，AI 会在关键操作前记下准备做什么，完成后记录结果。重新开始时先核对文件和任务进度。做完前还会问自己“如果用户现在说继续，原任务还有哪一步没完成？”有能做的就接着做。

汇报时间和工作时长由 AI 在执行过程中检查。软件卡住、关闭或正在运行无法中止的命令时，不能保证准点提醒或强制停止。用户可以另外说明最多花多少钱、最多试几次。AI 不会因为有预算就直接付款。

## 什么时候会换对话？

一段对话能放下的内容有限。如果选了用户或 AI 开新对话，按下面的规则处理。用户也可以[设置换对话的条件](templates/task-and-handoff.md)。

- **用到 60%** 就记下进度。
- **用到 75%** 就尝试把旧消息缩短，腾出空间。
- **成功缩短 3 次**，还有活没做完，就按用户的选择换对话。
- 缩短失败、缩短后仍占 75% 以上、无法缩短且已占 85%，或者软件提示空间不够，都会提前换。
- 看不到剩余空间时，每使用 10 次工具或聊满 5 轮，先到哪个就记一次。连续 3 次都没看到记录成功缩短，就准备换对话。

能否缩短记录、自动开新对话，取决于当前软件。写一段总结本身腾不出空间。关掉软件后，这个技能也不能自行唤醒 AI。想了解更多，可以看 [Codex 的长期任务](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)、[OpenClaw 的长期任务](https://docs.openclaw.ai/tools/goal)或[排查说明](open-claw-continuous-work/references/runtime.md)。

## English quick start

Copy the inner `open-claw-continuous-work` folder containing `SKILL.md` to your assistant's skills directory. For Codex use `~/.agents/skills/`. For OpenClaw use `~/.openclaw/skills/`. On Windows, replace `~` with `%USERPROFILE%`. Update an existing copy in place.

```text
Use $open-claw-continuous-work to check this order list for missing or duplicate orders. Keep the original unchanged.
```

Choose whether the user or AI should open a new chat, or check support without creating one. Choose how to work, when to change chats, how often to report and when to stop. Select Remember to reuse the choices locally. Ask to change or forget them at any time. On Windows the optional desktop dialog uses Windows PowerShell without Python. If a dialog is unavailable, reply in chat.

## License

No license has been selected.
