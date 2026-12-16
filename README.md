# Open Claw Continuous Work

让助手把一件事接着做完，不用你每做一步就说一次“继续”。对话太长时，助手会按你的选择记下进度，方便换个对话接着做。

**[下载最新版](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip)** · [不安装，直接复制到聊天里](templates/continuous-work.md) · [看看怎么下达任务](templates/task-and-handoff.md)

## 这次你希望我怎么工作？

第一次把任务交给助手时，选好下面四项，点 **开始工作**。没想好就用推荐设置。点取消或关掉窗口，任务不会开始。

| 你来选 | 推荐设置 | 也可以选 |
| --- | --- | --- |
| 怎么做 | 重要的事先问我 | 自己做完 / 每做完一段，等我检查 |
| 对话太长怎么办 | 给我一份进度说明，我开新对话 | 让助手开新对话接着做 / 只在这里做 / 自己设置 |
| 什么时候告诉我进度 | 有重要进展时 | 每 10 分钟 / 每 30 分钟 / 只在结束时 |
| 最多做多久 | 做到完成或确实做不下去 | 最多 1 小时 / 自己填时间 |

选“自己设置”后，助手会回到聊天里问清楚再动手。没有弹窗时，直接在聊天里选，或者回复“按推荐开始”。

**想省去下次选择？** 勾选“记住我的选择，下次直接用”。本机只保存上面四项及相关数字，不保存任务内容、账号或操作权限。没有勾选就只对这次生效。同一件事中途换对话会沿用原来的选择。

| 你可以直接说 | 会发生什么 |
| --- | --- |
| 查看工作设置 | 看看之前记住了什么 |
| 重新设置 | 再选一次。想替换旧设置，就再次勾选“记住我的选择” |
| 忘记设置 | 删除保存的偏好，下次重新问 |
| 这次只做 20 分钟 | 只改这一次，保留之前的默认值 |

选择“自己做完”仍然要遵守你的限制。需要你检查、授权或决定时，即使选了“只在结束时”，助手也会停下告诉你。换对话不会把剩余时间重新算一遍。

## 按你的用法选一种

- **只用聊天**。复制[通用指令](templates/continuous-work.md)，再说你要做什么。聊天软件不能保存偏好时，只在当前任务里记住。
- **在电脑上用**。安装下面的技能。可以用设置窗口、记住偏好和保存进度。
- **长时间工作**。如果你的助手支持自动继续、打开新对话或定时运行，可以结合这些功能使用。先确认它们已实际启动。安装这个技能本身不会让关掉的软件自动运行。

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

设置保存在你电脑的用户目录下，文件名是 `.config/open-claw-continuous-work/preferences.json`。更新技能时可以保留它。

### 试一下

把这句话发给助手。

```text
用 $open-claw-continuous-work 帮我把 1、7、10、9、3 从小到大排列，再算出总和。
```

没有保存过设置时，助手应该先等你选。选完后，正确结果是 **1、3、7、9、10，合计 30**。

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

这两条命令只打开选择框。选完会显示结果，不会开始工作，也不会记住偏好。选择“自己设置”后，实际使用时由助手在聊天里继续询问。

</details>

## 不想安装也能用

把[通用指令](templates/continuous-work.md)复制到聊天里，再说你想做什么。也可以直接试这段简版。

```text
开始前让我选怎么做、对话太长怎么办、多久汇报、最多做多久。选完再开始。
我说“按推荐开始”时，重要的事先问我，有进展时汇报，做到完成或确实受阻。
对话太长就记下进度，我自己开新对话。只有我要求时才记住这些选择。
发现结果不对先找原因，换个办法修好再核对。不要重复提交同一件事。
结束前对照我的原话查漏补缺，能做的接着做。时间到了或我要求暂停就停下。
任务是把三份会议记录整理成待办清单，列出负责人和截止日，没提到的写“待确认”。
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

## 助手怎么知道做完了？

比如你让助手整理 100 笔订单，表里正好 100 行，还可能漏了一笔、重复了一笔。助手会对照原表核对订单号，再独立复算金额。发现不对就找原因、改完重查。提交后没收到回复，会先查原来的结果，避免重复提交。

长任务里，助手会在关键操作前记下准备做什么，完成后记录结果。重新开始时先核对文件和任务进度。做完前还会问自己“如果用户现在说继续，原任务还有哪一步没完成？”有能做的就接着做。

汇报时间和工作时长由助手在执行过程中检查。软件卡住、关闭或正在运行无法中止的命令时，不能保证准点提醒或强制停止。你可以另外说明最多花多少钱、最多试几次。助手不会因为有预算就直接付款。

## 什么时候会换对话？

一段对话能放下的内容有限。如果选了自己或助手开新对话，按下面的规则处理。你也可以[自己设置](templates/task-and-handoff.md)。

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

Choose how to work, when to change chats, how often to report and when to stop. Select Remember to reuse the choices locally. Ask to change or forget them at any time. On Windows the optional desktop dialog uses Windows PowerShell without Python. If a dialog is unavailable, reply in chat.

## License

No license has been selected.
