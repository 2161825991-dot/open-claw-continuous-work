# Open Claw Continuous Work

让助手把一件事接着做完，不用你每做一步就说一次“继续”。对话太长时，助手会按你的选择记下进度，方便换个对话接着做。

**[下载最新版](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip)** · [不安装，直接复制到聊天里](templates/continuous-work.md) · [看看怎么下达任务](templates/task-and-handoff.md)

## 先选一次，再开始

每次开始新任务，助手先问你 **“对话太长时，怎么办？”**

| 你选哪一项 | 助手会怎么做 |
| --- | --- |
| 1. 我自己开新对话（推荐） | 先给你一份进度说明。你把它粘贴到新对话里，就能接着做。 |
| 2. 让助手开新对话 | 允许助手在同一个项目里开新对话，带上必要信息继续做。做不到时，把进度说明交给你。 |
| 3. 只在这里做 | 助手不主动缩短记录，也不开新对话。快放不下时会提醒你并暂停。 |
| 4. 我自己设置 | 你来定什么时候保存、什么时候精简记录、精简几次后换对话，以及谁来开。 |

没弹窗时，直接在聊天里回复编号。没选、关掉弹窗或点了取消，助手都会等你。已选过的同一件事不用再选，随时可以改。

## 在 Windows 上安装

1. [下载压缩包](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip)，右键点“全部解压”。
2. 打开解压后的文件夹，找到里面的 `open-claw-continuous-work`。打开它应该能直接看到 `SKILL.md`。复制这个文件夹。
3. 打开文件资源管理器，在地址栏粘贴下表中对应的路径，按回车。没有 `skills` 文件夹就新建一个。
4. 粘贴刚才复制的文件夹，重新打开助手。已经装过的，在原位置更新即可，不用装两份。

| 使用的助手 | Windows 地址栏里填这个 | Mac 或 Linux 的安装位置 |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `%USERPROFILE%\.agents\skills\` | `~/.agents/skills/` |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `%USERPROFILE%\.openclaw\skills\` | `~/.openclaw/skills/` |

Mac 和 Linux 用户把同一个文件夹复制到表中对应的位置。如果你在 Windows 的 Linux 环境（WSL）里运行助手，按 Linux 路径安装。

### 试一下

把这句话发给助手。

```text
用 $open-claw-continuous-work 帮我把 1、7、10、9、3 从小到大排列，再算出总和。
```

助手应该先等你选。选完后，正确结果是 **1、3、7、9、10，合计 30**。

助手优先用聊天软件自己的选项。没有选项时，Windows 桌面版可以用系统自带的 PowerShell 弹窗，**不用安装 Python**。如果电脑不允许运行脚本，直接在聊天里选就行，不用改电脑的安全设置。

<details>
<summary>只想试弹窗，不想启动任务？</summary>

打开能看到 `SKILL.md` 的文件夹。在 Windows 文件资源管理器地址栏输入 `powershell` 并按回车，再粘贴这一行。

```powershell
powershell.exe -NoProfile -STA -File ".\scripts\choose_context.ps1" -Lang zh
```

在 Mac 或有桌面的 Linux 上，可以在同一个文件夹打开终端，运行下面的命令。需要 Python 3，Linux 还需要 Tkinter。

```sh
python3 scripts/choose_context.py --lang zh
```

这两条命令只打开选择框。选完会显示结果，不会开始工作，也不会记住偏好。选择“我自己设置”后，实际使用时由助手在聊天里继续询问。

</details>

## 不想安装也能用

把[通用指令](templates/continuous-work.md)复制到聊天里，再说你想做什么。也可以直接试这段简版。

```text
开始前先问我“对话太长时，怎么办？”，有弹窗就用弹窗，没有就让我回复编号。
1 我自己开新对话。2 允许助手在同一项目里开新对话，带上进度继续。
3 只在这里做。4 我自己设置，先问清楚再开始。
没选就等我。选完后，能做的事接着做，做完要核对。遇到困难先试别的办法。
选 1 或 2 时，对话空间用到 60% 就记下进度，75% 时尝试精简记录。
精简成功 3 次或快放不下时，按我选的方式换对话。不能自动换就给我可复制的进度说明。
任务是把我提供的三份会议记录整理成待办清单。写清负责人和截止日，没说的标成“待确认”。
```

想让同一项目里的助手一直遵守这些规则，可以把通用指令加到它已有的说明文件中，保留原有内容。

| 助手 | 说明文件 |
| --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Cursor](https://cursor.com/docs/context/rules) | `AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/memory) | `CLAUDE.md` |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | `GEMINI.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) | `.github/copilot-instructions.md` |

## 换对话后怎么继续？

助手会把做完的事、还差什么和下一步记在任务文件夹的 `OPENCLAW_CONTEXT.md` 里。不能写文件时，直接给你一段可复制的文字。开新对话后，可以这样说。

```text
用 $open-claw-continuous-work 读一下 OPENCLAW_CONTEXT.md，接着上次的任务做。
先看看文件有没有变化，已经提交过的内容别再提交。
```

如果换了助手，记得把需要的材料一起带过去。新助手不一定能看到原来的文件。发消息、付款、删除重要数据、对外发布等操作仍需你明确同意。

## 什么时候会换对话？

一段对话能放下的内容有限。选前两项时，助手按下面的规则处理。你也可以[自己设置](templates/task-and-handoff.md)。

- **用到 60%** 就记下进度。
- **用到 75%** 就尝试把旧消息缩短，腾出空间。
- **成功缩短 3 次**，还有活没做完，就按你的选择换对话。
- 缩短失败、缩短后仍占 75% 以上、无法缩短且已占 85%，或者软件提示空间不够，都会提前换。
- 看不到剩余空间时，每使用 10 次工具或聊满 5 轮，先到哪个就记一次。连续 3 次都没看到记录成功缩短，就准备换对话。

能否缩短记录、自动开新对话，取决于你用的软件。写一段总结本身腾不出空间。关掉软件后，这个技能也不能自行唤醒助手。想了解更多，可以看 [Codex 的长期任务](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)、[OpenClaw 的长期任务](https://docs.openclaw.ai/tools/goal)或[排查说明](open-claw-continuous-work/references/runtime.md)。

## English quick start

Copy the inner `open-claw-continuous-work` folder containing `SKILL.md` to your assistant's skills directory. For Codex use `~/.agents/skills/`. For OpenClaw use `~/.openclaw/skills/`. On Windows, replace `~` with `%USERPROFILE%`. Update an existing copy in place.

```text
Use $open-claw-continuous-work to check this order list for missing or duplicate orders. Keep the original unchanged.
```

Choose who opens the next chat, stay in this chat, or set your own limits. The assistant waits for your choice. On Windows the optional desktop dialog uses Windows PowerShell without Python. If a dialog is unavailable, reply in chat.

## License

No license has been selected.
