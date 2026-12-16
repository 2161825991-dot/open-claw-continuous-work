# 用户手册

[返回首页](../README.md) · [安装或更新](#安装或更新) · [工作设置](#工作设置) · [换对话](#换对话) · [常见问题](#常见问题) · [English](#english-quick-start)

## 安装或更新

### 让 AI 安装

复制[首页的安装指令](../README.md#让-ai-安装或更新)发给 AI。AI 需要能下载仓库并访问本机文件。只有聊天功能时，直接复制[通用指令](../templates/continuous-work.md)即可。

### 手动安装

1. [下载最新版](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip)并解压。Windows 可右键点“全部解压”。
2. 打开外层 `open-claw-continuous-work-main`，找到内层 `open-claw-continuous-work`。确认内层直接包含 `SKILL.md`。
3. 首次安装时，按下表找到目标目录。如果目录不存在，先新建。Windows 把路径粘贴到文件资源管理器地址栏，Mac 在访达按 `Shift + Command + G` 后粘贴路径。
4. 更新时，先把现有技能备份到应用不会扫描的位置，保留用户改动。继续使用应用已经识别的位置，不用重复安装。
5. 复制**整个内层文件夹**到目标目录。确认打开 `open-claw-continuous-work` 就能看到 `SKILL.md`，再重新加载技能或重启应用。

| 使用的应用 | Windows | Mac、Linux 或 WSL |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `%USERPROFILE%\.agents\skills\` | `~/.agents/skills/` |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `%USERPROFILE%\.openclaw\skills\` | `~/.openclaw/skills/` |

如果 Codex 已经在 `~/.codex/skills/` 识别旧版，继续用这个位置。使用 WSL 时按实际运行 AI 的系统选目录。

安装后打开 `skills` 文件夹，应该看到下面的结构。

```text
skills/
└── open-claw-continuous-work/
    ├── SKILL.md
    ├── agents/
    ├── references/
    └── scripts/
```

### 检查安装结果

在 Codex 输入 `$open-claw-continuous-work`，看能否找到技能。OpenClaw 可以运行 `openclaw skills info open-claw-continuous-work`。再试一次[首页的小任务](../README.md#试一次)。

## 工作设置

新任务没有已保存的设置时，AI 会请用户选好四项。用户点 **确认选择** 后，AI 按选择工作。选择自定义时，AI 会先在聊天里问清楚具体条件。用户点取消、关掉窗口或没有回复时，AI 都会等待。

![Mac 工作设置窗口，显示四项推荐设置和默认未勾选的记住设置选项](settings-mac.png)

图中是 Mac 示例。Windows 和 Linux 的窗口样式可能不同。单独预览时，窗口无法自行查看 AI 的工具，所以会显示“暂不确定 AI 能否换对话”。

| 设置 | 怎么选 |
| --- | --- |
| AI 怎么做 | 默认遇到重要决定先问用户。选“AI 自主完成”，普通细节由 AI 决定。选分段检查，AI 每做完一段就等用户确认。 |
| 对话太长时怎么办 | 默认由 AI 整理进度、用户开新对话。也可以选择 AI 开、只在当前对话工作、自定义条件，或只检查能否换对话。 |
| AI 什么时候向用户汇报 | 默认有重要进展时汇报。可选每 10 分钟、每 30 分钟或只在结束时。需要用户决定或检查时，AI 仍会提示。 |
| AI 最多工作多久 | 默认做到完成或确实无法继续。也可选最多 1 小时，或在聊天里指定时长。暂停、等用户检查和换对话都不会重新计时。 |

没有弹窗时，AI 在聊天里提供同样的选项。用户可以回复“按推荐开始”，也可以直接描述希望 AI 怎么做。

```text
先整理订单，再检查重复项。每做完一段，等用户检查。
只在当前对话里做，有重要进展时汇报。最多做 30 分钟。
```

### 查看、修改和清除设置

勾选“记住本次设置，下次直接用”后，本机只保存四项选择和相关数字。保存在用户目录下的 `.config/open-claw-continuous-work/preferences.json`，不包含任务内容、密码、权限或换对话检查结果。

| 直接发给 AI | 结果 |
| --- | --- |
| 查看工作设置 | 列出已保存的偏好 |
| 重新设置 | 显示之前的选择。勾选“记住本次设置”后才会替换旧设置 |
| 忘记设置 | 清除本机的这份偏好，下次重新选择 |
| 这次最多做 20 分钟，其他不变 | 只对本次任务生效 |

### 只试弹窗

打开直接包含 `SKILL.md` 的文件夹。下面的预览命令只展示窗口，不改偏好，不启动任务。

**Windows** 在文件资源管理器地址栏输入 `powershell`，按回车后运行下面这行。无需 Python。若电脑不允许运行脚本，在聊天里选即可。

```powershell
powershell.exe -NoProfile -STA -File ".\scripts\choose_context.ps1" -Action preview -Lang zh
```

**Mac 或 Linux** 在该文件夹打开终端，运行下面这行。需要 Python 3.8 或更高版本，Linux 桌面还需要 Tkinter。

```sh
python3 scripts/choose_context.py --action preview --lang zh
```

## 换对话

### 先检查 AI 能不能开

直接说“检查 AI 能否换对话”。AI 会查看当前软件能否开新对话、带上进度、访问同一项目。检查不会真的开新对话、发消息或改设置。

- **用户同意后，AI 可开新对话继续**。软件提供了所需工具。正式切换时还要确认新对话已经接手。
- **当前需要用户开新对话**。AI 会说明缺少哪一步，并在需要时提供进度说明。
- **暂不确定 AI 能否换对话**。AI 无法确认工具、权限或新对话能否看到原来的材料。此时由用户开新对话。

### 什么时候换

选择由用户或 AI 开新对话时，默认按下面的规则处理。

| 条件 | AI 的动作 |
| --- | --- |
| 对话空间用到 60% | 保存进度 |
| 用到 75% | 先保存，再尝试用软件自带的功能精简旧消息 |
| 这段对话已成功精简 3 次 | 还有工作没做完就准备换对话 |
| 精简失败、精简后仍占至少 75%、无法精简且已占 85%，或提示空间不足 | 提前准备换对话 |
| 看不到占用比例 | 每调用 10 次工作工具或完成 5 轮实际讨论，先到哪个就记一次。连续 3 次都没看到成功精简，就准备换对话 |

写进度说明本身不会腾出对话空间。选“AI 只在当前对话工作”时，AI 不会主动精简或换对话，软件自己的自动整理仍可能运行。

### 从上次的进度继续

如果可以写文件，AI 会在任务目录更新 `OPENCLAW_CONTEXT.md` 或已有的进度记录。无法写入时，AI 会给用户一段可复制的说明。换对话时一并带上必要的文件。

```text
用 $open-claw-continuous-work 读取 OPENCLAW_CONTEXT.md，接着做。
先确认旧对话已停下，再核对文件和已经提交过的内容。沿用原来的截止时间。
```

[更多任务和交接示例](../templates/task-and-handoff.md)

## 常见问题

**为什么 AI 还会停下来问？** 用户选择分段检查、遇到重要决定、到达时间或费用上限，都会让 AI 暂停。付款、删除重要文件、发布和对外发送仍需明确授权。

**AI 怎么检查结果？** 比如 100 笔订单导出了 100 行，仍可能有重复和漏项。AI 应核对订单号、复算金额，修正后再检查。提交后没收到回复时先查原结果，避免重复操作。

**关掉软件还能继续吗？** 取决于客户端。保存进度方便下次继续，不能自动唤醒已关闭的软件。软件卡住或命令无法中止时，也无法保证准点汇报或强制停止。可进一步查看 [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)、[OpenClaw Goals](https://docs.openclaw.ai/tools/goal) 和[排查说明](../open-claw-continuous-work/references/runtime.md)。

**其他 AI 怎么用？** 将[通用指令](../templates/continuous-work.md)贴进聊天。需要长期使用时，可以合并到现有项目说明中，保留原有内容。

| 应用 | 项目说明文件 |
| --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Cursor](https://cursor.com/docs/context/rules) | `AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/memory) | `CLAUDE.md` |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | `GEMINI.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) | `.github/copilot-instructions.md` |

## English quick start

Download the [latest archive](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip). Copy the inner `open-claw-continuous-work` folder containing `SKILL.md` to `~/.agents/skills/` for Codex or `~/.openclaw/skills/` for OpenClaw. On Windows, use `%USERPROFILE%` for the home directory. Update an existing recognized copy in place.

```text
Use $open-claw-continuous-work to find missing or duplicate orders. Keep the original file unchanged.
```

Choose how the AI should work, who should open a new chat, when to report progress and when to stop. Select Remember to reuse the settings locally. If the desktop dialog is unavailable, choose in chat. Automatic continuation requires host support.
