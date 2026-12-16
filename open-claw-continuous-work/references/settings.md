# Work settings

Use these settings only for continuous execution. A question, review of the skill, status check, request to pause or request for notes alone does not start a new task.

## Check whether AI can change chats

Use the current host's live tool descriptions, permissions, target and workspace access. This is a read-only check. Never create a test chat, post anything, change a preference, launch another agent or spend resources to check. A saved mode, installed CLI, `/new` command for humans or ability to fork a conversation does not prove automatic transfer is possible.

- `available` — AI has a callable route to create a **fresh** chat and provide the first instruction and progress in the same trusted workspace. State any required user approval. This means the tools are present, not that a transfer has happened.
- `unavailable` — a required control is known to be absent or forbidden. Explain the missing step in a sentence. AI can prepare progress for the user to paste.
- `unknown` — capability, target access or delivery is uncertain. Say so and leave switching to the user. Never assume support from a product name.

Show the result next to the long-chat choice. Pass it to the panel as `--handoff available` (Python) or `-Handoff available` (PowerShell), substituting the actual value. Without this input standalone scripts show unknown. The panel only displays the agent's assessment. Never persist the assessment, and recheck before attempting an actual transfer.

If asked directly “AI 能换对话吗？” answer only the question, even if defaults are saved. If the panel returns `check_requested` or the user selects check only, run the read-only check again, report the result and **wait**. Preserve the other choices for the pending form. Do not treat check as permission to transfer, a work mode or a preference update. For a pending task, ask only who should open the chat or whether to stay, plus any remaining custom details. Do not persist anything until a concrete mode is confirmed. A settings-only request never starts work.

## Ask once

Use the user's language. For a permitted interactive desktop with the installed panel, open it once. Otherwise use a native multi-question form or one chat message. Do not run local UI on a remote, headless or unattended machine. A preselection or an “accepted” tool response does not count as submission. Wait for the actual answer.

| 问题 | 可选答案，第一项为建议值 |
| --- | --- |
| AI 怎么做？ | AI 遇到重要决定先问用户 / AI 自主完成 / AI 每做完一段等用户检查 |
| 对话太长时怎么办？ | 用户开新对话，AI 提供进度 / AI 开新对话并带上进度 / AI 只在当前对话工作 / 用户设置条件 / 只检查 AI 能否换对话，暂不开新对话 |
| AI 什么时候向用户汇报？ | 有重要进展时 / 每 10 分钟 / 每 30 分钟 / 只在结束时 |
| AI 最多工作多久？ | 做到完成或确实受阻 / 1 小时 / 用户填时长 |
| 下次直接用这组设置？ | 仅本次 / 记住 |

For a text-only host, accept “按推荐开始” or changes to individual fields with the stated defaults. An unambiguous old-style chat choice such as “用户开新对话” still works with the other defaults. Never infer consent to save. If the user only specifies a requirement such as “finish in 15 minutes”, preserve that requirement and offer the other choices. Never let a preset relax explicit task limits.

## Local panel and saved choices

For a new task where the user has not already chosen, invoke the helper in its default choose mode (omit the action argument). This checks saved settings before showing a panel. Run commands relative to the installed skill folder, using absolute quoted paths if the working directory differs. Use `en` for English. On Windows use Windows PowerShell directly. In WSL use the Linux path only with a local desktop.

| Platform | Read only | Open the panel even if saved |
| --- | --- | --- |
| Windows | `powershell.exe -NoProfile -STA -File ".\scripts\choose_context.ps1" -Action read` | `powershell.exe -NoProfile -STA -File ".\scripts\choose_context.ps1" -Action edit -Lang zh` |
| Mac / Linux | `python3 "scripts/choose_context.py" --action read` | `python3 "scripts/choose_context.py" --action edit --lang zh` |

- `choose` (default) returns saved settings or opens the form. `edit` shows existing choices for review. Previously customized time and thresholds show as custom. Offer to retain the saved numbers when confirming those fields. Leaving Remember unchecked uses this choice once and preserves any previous default. `preview` ignores saved data and never starts work or saves changes.
- For “忘记设置” use `reset` on the same helper and confirm `reset`. For “查看设置” use `read`. For “重新设置” use `edit`. These requests alone do not start a task.
- A `selected` result provides the choices. `unset` means no valid settings. For `cancelled`, dismissal, timeout or a missing answer, stay idle. If a form is still open, do not launch another one. If no UI can run (`unavailable`), show the text menu. Never change system policies. If saving fails (`saved: false`), tell the user the selection is valid only for now.
- `needs_input` means wait. Ask only for the missing custom details in one message. For a custom chat, ask when to save, when to shorten, after how many successful shortenings to switch, and who opens the next chat. Suggest 60%, 75%, 3 times, user opens it. Require integer percentages with 0 < save < shorten < 85, a positive integer count and manual or automatic transfer. For custom time ask for positive whole minutes, converting hours when unambiguous. Do not start or save an incomplete form.
- Settings are stored per local OS user at `~/.config/open-claw-continuous-work/preferences.json`, outside the project. Never put prompts, receipts, tasks, deadlines, account details or permissions there. If no preference store is available, keep the selection in this task only and disclose that limit.

## Saving a completed choice from chat

Use `save` only after explicit opt-in when a custom or chat form is complete. Ordinary desktop choices are already saved if requested. Use only validated enum values and integers, never raw chat text. A successful write returns `saved`. The examples save a 45-minute limit and custom chat settings.

```sh
python3 scripts/choose_context.py --action save --work important --mode manual --report milestones --time minutes --minutes 45 --save-at 50 --compact-at 70 --after 2
```

```powershell
powershell.exe -NoProfile -STA -File ".\scripts\choose_context.ps1" -Action save -Work important -Mode manual -Report milestones -Time minutes -Minutes 45 -SaveAt 50 -CompactAt 70 -After 2
```

Excluding check-only and custom entries, the codes are `work = important | auto | stages`, `mode = manual | auto | current`, `report = milestones | 10m | 30m | end`, `time = until_done | hour | minutes`. Use 0 minutes for until_done and 60 for hour. Default chat settings are 60, 75 and 3. Custom values replace the defaults. `custom` itself is never a saved value.
