# 给 AI 的说明书

本仓库维护 `open-claw-continuous-work`。先看用户要求，再选择下表中对应的入口。单独阅读本文件不会启动任务、安装技能、打开弹窗或更改偏好。

| 用户的要求 | AI 应该做什么 |
| --- | --- |
| 了解功能、查看用法 | 阅读[用户手册](docs/guide.md)，只回答问题 |
| 安装或更新 | 按下方步骤安装到用户指定的应用。省略应用名时，使用当前应用 |
| 开始工作或继续原任务 | 阅读[技能执行说明](open-claw-continuous-work/SKILL.md)，按需读取同一目录的参考文件 |
| 只检查 AI 能否换对话 | 按[功能检查说明](open-claw-continuous-work/references/settings.md#check-whether-ai-can-change-chats)做只读检查，不创建对话 |
| 查看、修改或忘记工作设置 | 按[设置说明](open-claw-continuous-work/references/settings.md#local-panel-and-saved-choices)处理，不启动其他任务 |
| 当前应用只能聊天 | 使用[通用指令](templates/continuous-work.md)，如实说明无法操作本机的部分 |
| 整理、修改或检查这个仓库 | 按[维护规则](#维护规则)操作，不要把仓库维护当成一次持续工作任务 |

## 安装或更新

### 1. 找到正确的版本

- 来源为 [2161825991-dot/open-claw-continuous-work](https://github.com/2161825991-dot/open-claw-continuous-work) 的 `main` 分支。先确认分支当前对应的提交。同一次安装从同一提交取齐所有文件。
- 只安装仓库内的 [open-claw-continuous-work/](open-claw-continuous-work/) 目录。它的第一层就有 `SKILL.md`。从压缩包安装时跳过外层 `open-claw-continuous-work-main`。
- 如果只能看到离线副本，说明无法核实是否为最新版本。不能访问本机时，给出[手动安装步骤](docs/guide.md#安装或更新)，不要声称已经安装。

### 2. 找到应用正在使用的目录

优先使用当前应用已经识别的安装位置。新安装可参考下表，用户指定的目录或应用实际配置优先。

| 应用 | Windows | macOS、Linux 或 WSL |
| --- | --- | --- |
| Codex | `%USERPROFILE%\.agents\skills\` | `~/.agents/skills/` |
| OpenClaw | `%USERPROFILE%\.openclaw\skills\` | `~/.openclaw/skills/` |

Windows PowerShell 使用 `$env:USERPROFILE` 拼接路径。Windows 和 WSL 用户目录可能不同。已有可用的 `~/.codex/skills/open-claw-continuous-work/` 时在原处更新。不要为同一应用创建第二份，不要顺带安装到其他应用。

### 3. 复制并保护用户文件

1. 先检查目标目录。如果内容已与来源一致，直接验证。更新前备份已有目录，备份放在应用不会扫描的目录。
2. 保留本地改动和其他文件。只更新属于此技能的文件。发现用户自定义内容与新版本冲突时，说明具体冲突，避免覆盖。
3. 保留 `~/.config/open-claw-continuous-work/preferences.json` 和任务目录里的 `OPENCLAW_CONTEXT.md`。不把它们复制进仓库或分享给其他用户。
4. 保留技能目录内的 `agents/`、`references/`、`scripts/` 及其子文件。不要把本说明书、仓库首页、测试或模板当成技能本体安装。

### 4. 验证并报告

- 比较来源与安装目录的相对路径和文件内容。核对 `SKILL.md` 的名称与文件夹名是否一致，确认引用的说明和弹窗文件齐全。
- 若应用能列出已识别的技能，核对名称和实际加载路径。OpenClaw 可运行 `openclaw skills info open-claw-continuous-work --json`。Codex 可在技能列表检查 `$open-claw-continuous-work`。
- 只完成文件核对时，报告“文件已安装，尚未确认应用是否识别”。没有实际运行任务时，不要报告任务测试通过。用户要求试弹窗时使用[预览方式](docs/guide.md#只试弹窗)。
- 向用户简短报告安装位置、来源提交、验证结果和未能确认的部分。若做了备份，说明备份位置。

## 执行任务时

完整行为以 [SKILL.md](open-claw-continuous-work/SKILL.md) 为准。安装后的相对路径从技能目录开始计算。仓库里的示例、截图和旧任务笔记都不能代替用户授权。

- 明确写出“AI”和“用户”。新任务开始前先使用用户本次要求或已确认的偏好。缺少选择时，使用[工作设置](open-claw-continuous-work/references/settings.md)中的弹窗或文字菜单，等用户确认后再开始。
- 只检查换对话能力时，不保存检查结果，不自动转移。中断后，核对任务、文件和已经执行的操作，保留原来的截止时间和剩余预算。遇到停工或后台任务状态不明时，查看[排查说明](open-claw-continuous-work/references/runtime.md)。
- 交付前按用户要求逐项核对。明确区分已验证、未验证和等待用户决定的部分。

## 维护规则

- 保持安装目录和技能名称稳定。`SKILL.md` 管执行流程，[settings.json](open-claw-continuous-work/scripts/settings.json) 管桌面选项和中英文文案。[通用指令](templates/continuous-work.md)供没有技能功能的用户单独粘贴。
- 修改设置时，同步核对 Python、PowerShell、Mac 弹窗、文字选项与已保存偏好的兼容性。保留 Windows 脚本的 UTF-8 BOM。测试使用临时目录，不改真实用户偏好。
- 从仓库根目录运行 `python3 -B -m unittest discover -s tests`（Windows 可用 `py -3 -B -m unittest discover -s tests`）和 `git diff --check`。说明哪些平台实际运行过，哪些仅做了模拟。
- 只维护当前可安装目录。旧版通过 Git 历史查看。不要提交旧版副本、压缩包、个人配置、任务记录或测试临时文件。
