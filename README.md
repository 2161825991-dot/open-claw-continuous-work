# Open Claw Continuous Work · AI 持续工作

让 AI 把一件事接着做完，检查结果，记下进度。用户可以决定哪些步骤需要确认、多久汇报一次，以及对话太长时由谁开新对话。

**[下载最新版](https://github.com/2161825991-dot/open-claw-continuous-work/archive/refs/heads/main.zip)** · [用户手册](docs/guide.md) · [给 AI 的说明书](AGENTS.md) · [直接复制到聊天里](templates/continuous-work.md)

## 让 AI 安装或更新

把下面这段话发给能访问 GitHub 和本机文件的 AI。

```text
请为当前使用的 AI 安装或更新 open-claw-continuous-work。
先阅读 https://raw.githubusercontent.com/2161825991-dot/open-claw-continuous-work/main/AGENTS.md
按说明使用 main 最新版。保留已有设置，不要重复安装。
完成后检查 AI 是否能识别这个技能，告诉用户安装位置和检查结果。先不要启动其他任务。
```

想手动安装？解压后只复制**打开就能看到 `SKILL.md` 的内层文件夹**。详见 [Windows、Mac 和 Linux 安装步骤](docs/guide.md#安装或更新)。

只有聊天窗口？把[通用指令](templates/continuous-work.md)贴进对话，再发任务即可。

## 试一次

```text
用 $open-claw-continuous-work 把 1、7、10、9、3 从小到大排列，再算出总和。
```

没有保存过设置时，AI 会先弹窗或在聊天里让用户选择。确认后，正确结果是 **1、3、7、9、10，合计 30**。

| 用户可以决定 | 可选方式 |
| --- | --- |
| AI 怎么做 | 重要决定先问用户、AI 自主完成、每完成一段等用户检查 |
| 对话太长怎么办 | 用户开新对话、AI 开新对话、留在当前对话、自定义、只检查能否换对话 |
| 多久汇报一次 | 有重要进展时、每 10 分钟、每 30 分钟、只在结束时 |
| 最多做多久 | 做到完成或确实受阻、最多 1 小时、用户指定时长 |

[查看弹窗和设置说明](docs/guide.md#工作设置) · [复制任务和续做示例](templates/task-and-handoff.md)

## 能自动换对话吗？

向 AI 发送 **“检查 AI 能否换对话”**。AI 只检查当前软件提供的功能，不开新对话、不改偏好。软件不支持自动换对话时，AI 会提供一份进度说明，用户粘贴到新对话就能继续。

本技能不能单独唤醒已关闭的软件。自动继续、定时执行和准点提醒取决于所在的应用。

## 仓库说明

`main` 是最新版本。安装时只用 [open-claw-continuous-work/](open-claw-continuous-work/)，无需复制整个仓库。AI 执行任务时使用 [SKILL.md](open-claw-continuous-work/SKILL.md)，安装、更新和维护时阅读 [AGENTS.md](AGENTS.md)。

[English quick start](docs/guide.md#english-quick-start)
