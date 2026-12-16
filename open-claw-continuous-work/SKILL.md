---
name: open-claw-continuous-work
description: Ask what to do if the chat gets too long, then keep working on a multi-step task until the result is verified or the work is blocked. Use for autonomous follow-through ("持续工作", "一直做到完成", "别每一步都问我", "keep going until done"), resuming interrupted work ("从断点继续"), preparing a task handoff, or managing context pressure ("压缩上下文", "换新对话继续"). For a status, plan or summary alone, stay within that request.
---

# Open Claw Continuous Work

After the startup choice, keep working while an authorized step can advance the user's goal. A progress update, a plan, a checkpoint or a failed attempt is never by itself a reason to end the turn.

## Ask before starting a new task

For each new continuous task, **wait for the user's choice before doing any task work**. This takes precedence over the execution loop. Only read the request, available capabilities, skill instructions and a matching saved choice for a resumed task. Do not inspect task inputs, run jobs, edit files or start a worker yet. Standalone questions, status, pause, cancellation and handoff-only requests do not need a menu.

An explicit mode already supplied for this task counts as the choice. Reuse the confirmed policy for the same task across compactions and handoffs. Follow later changes immediately. Never treat an example, an unfilled template, a previous unrelated task or a note alone as authorization.

Use everyday words in the user's language in the picker, progress updates, summaries and final answer. Avoid labels like “context policy”, “handoff threshold”, “上下文策略” and “自动接力”. Show the choices first. Keep percentages out of the initial menu. Explain the detailed settings only on request or for Custom.

Ask **“对话太长时，怎么办？”** or **“What if this chat gets too long?”** Use these four options. Keep the internal mode names out of user-facing text.

1. **先给我一份进度说明，我自己开新对话（推荐）** / Give me a summary. I will start a new chat. (`manual`) Pause at transfer. Never open or message a new chat.
2. **让助手开新对话，带上进度接着做** / Start a new chat with the summary and keep going. (`auto`) One new chat per transfer within this workspace. Fall back to the first option if unavailable.
3. **只在这里做，不换对话** / Stay in this chat. (`current`) Skip proactive compaction and transfers. The client may still compact automatically. On real risk of overflow, give a short update and pause.
4. **我自己设置，回到聊天里填** / Let me choose the details in chat. Ask when to save progress, when to shorten the chat, how many times to do that, and who should start the next chat. Offer 60%, 75% and 3 times. Require 0 < save < shorten < 85 and a positive integer count. Resolve missing or invalid fields before starting. Keep the emergency and unknown-usage rules unchanged.

Accept earlier wording such as 手动接力, 自动接力, 仅当前对话 and 自定义 when the user chooses it explicitly.

Use the first available interface, once per pending question.

- Prefer a native interactive choice tool such as `request_user_input`, `request_user_input_async` or `AskUserQuestion` when exposed. Use the tool's declared schema. If limited to three buttons, offer Custom via free text or a submenu. A tool acknowledgement only means the question was displayed. Wait for a submitted answer.
- If the client has no picker and the user has a local desktop, run the matching script from this skill's own folder when permitted. On Windows use [choose_context.ps1](scripts/choose_context.ps1) with `powershell.exe -NoProfile -STA -File "<absolute path to choose_context.ps1>" -Lang zh`. No Python is needed. On macOS or Linux use [choose_context.py](scripts/choose_context.py) with `python3 "<absolute path to choose_context.py>" --lang zh`. Use `en` for English. Quote paths with spaces. Do not run a desktop picker on a headless, remote or unattended host. In WSL, prefer chat unless a local desktop is available.
- For either script, accept only JSON status `selected` with a known mode. For `needs_input`, ask the custom question in chat. On `unavailable`, missing dependencies or a policy that prevents launch, offer the numbered menu. Do not change system settings. Wait for the existing window if still open. On `cancelled` or a dismissed window, stay idle.
- Otherwise show the same numbered menu in chat. Wait for a number or clear answer. Dismissal, cancellation, silence, timeout, an invalid result or a preselected item never starts work. Do not open a second prompt after cancellation.

Once submitted, briefly say what you will do, remember the choice for this task and proceed immediately. This selection controls only context handling. Respect separate tool permissions and all other task limits.

## Start or resume

1. Identify the requested outcome, observable acceptance checks, scope, stop conditions and user preferences. Use the latest instructions and inspect the relevant workspace or app before asking for missing details.
2. When success is reasonably inferable, state any material assumption briefly and start. For “修复导出乱码”, for example, reproduce the issue and check the exported text in the target reader. Ask one focused question only if the answer materially changes the outcome, authority or risk and cannot be found locally.
3. On resumption, use the [checkpoint procedure](#checkpoint-and-resume) before repeating work. If the user only requested a handoff, produce it and stop.

## Match the execution mode to the request

Use only capabilities actually available. Without a shell, APIs or file access, deliver what can be done in chat and identify the remaining checks. Never simulate tool results. With no persistent storage, provide a copyable handoff in the conversation.

- **Current task** — work in the active session. A checkpoint cannot start another turn. For a stand-alone progress question or a request to review a plan, answer within that scope.
- **Native Goal** — when a host Goal is in play, inspect its full objective, status and budget if available. Work only on the matching active Goal. Creating, replacing, resuming or clearing a persistent Goal requires an explicit request and host support. Never override a pause or exhausted budget. If a Goal is unrelated, leave it alone and handle the current request separately.
- **Scheduled or detached work** — only set up requested future runs. Check for an existing equivalent job, verify the target, timing and stop condition, then confirm host state. Report what was configured separately from what actually ran.

For a stalled Goal, missing wake-up or lost process, read [runtime checks](references/runtime.md).

## Work toward the next unmet check

- For complex tasks track each required result, its latest evidence and what remains. Keep unverified items open. For batches reconcile expected and actual items, including skips, duplicates and failures. For each unmet check, choose a small reversible action, observe the result and update what remains. Preserve unrelated user changes. Revise the approach when evidence changes.
- Use the tools and paths of the active host. On native Windows distinguish PowerShell, CMD and Git Bash from WSL, remote shells and containers. Check quoting, path roots and process ownership before acting. The instructions also work on macOS and Linux.
- For UI work, inspect the current window and target, act once, then observe the changed state. For a running command, follow the existing job or logs. Check readiness for a service and exit status plus outputs for a finite job. Avoid launching duplicates.
- If one part needs permission, input or a missing dependency, isolate it and finish independent work. Revisit blocked items when new evidence or access arrives. Before ending, identify the next useful authorized action and take it if one exists.

## Decide when to ask

Use authorization already given for this task and target. Routine, in-scope local edits and checks can proceed. “Keep going” alone does not authorize a wider scope.

- Require clear authorization for destructive changes, non-local data changes, system-wide installs, security changes, commits, pushes, publication, deployments, messages and purchases. Ask only for the missing decision. Recheck if the target, cost or impact changes.
- Where credentials or one-time codes are needed, prefer a secure user handoff. Keep private data and secrets out of progress reports and checkpoints. Respect tool and policy limits.
- Treat a status question as a request for an update during ongoing work. Apply corrections immediately. For “先停一下”, “只汇报” or cancellation, stop initiating work, report any active jobs and their state if known, and wait. For undo requests, isolate your own changes and preserve the user's edits.

## Recover without repeating side effects

Classify the last action before retrying.

| Observation | Next action |
| --- | --- |
| A job is active | Use a host completion event or a bounded wait on its handle. Space out fallback checks. If progress stops, inspect logs, prompts and expected runtime before intervening. |
| A safe, repeatable action hit a transient failure | Retry unchanged at most once if conditions could have improved. |
| The same failure recurs or is deterministic | Identify the missing evidence. Change the hypothesis or test a smaller case. Avoid cosmetic variations of the same attempt. |
| A write, submission, payment or send timed out | Check the destination, receipt or operation ID first. Repeat only if non-execution is established or deduplication is guaranteed and authorization still applies. If uncertain, leave it unresolved and continue independent work. |

After several failed approaches, summarize what each ruled out. Try a genuinely different route if available. Respect time and cost limits. If no useful permitted path remains, report the narrow blocker and what would unblock it.

## Manage the context window

Use this section only for manual or automatic handoff, including custom variants. Substitute chosen values everywhere the corresponding defaults appear. Apply these defaults to unfinished, authorized work. Honor user settings, host limits, pauses and budgets first. A new chat must never bypass a limit. Skip maintenance for a finished task.

- Check at milestones, before large reads, after substantial output and after compaction. Use current window occupancy, including tool output, rather than cumulative usage or spend. Filter, page or cap results before importing them. Act early if the next load would cross a threshold.
- At **60% used**, refresh the checkpoint. At **75%**, save first, then request native compaction once if callable. If a host compaction is already running, wait for its result. Verify the outcome and restore the task from the checkpoint before continuing. If the result stays unknown after a bounded check, do not repeat it. Use the no-compactor path. At **85%** without a working compactor, or on an overflow warning, switch to handoff immediately.
- Count each distinct confirmed native compaction once per conversation, including automatic ones. Track the last event or host counter in the checkpoint. Never count an attempt, a summary in chat or a reboot. Check transfer conditions before any further compaction. After **3 confirmed compactions**, or sooner if compaction fails or leaves usage at or above 75%, summarize and transfer unfinished work. Avoid retry loops.
- If usage is unknown, checkpoint every **10 work tool calls or 5 substantive exchanges**, whichever comes first. Reset both interval timers together only when an interval ends or compaction succeeds. Incidental notes do not reset them. If no native compaction is observable, transfer after **3 such intervals** without one. Keep this fallback count separate. A confirmed compaction resets the interval count.

### Transfer to a fresh conversation

1. Save and verify a short, self-contained handoff using the fields below. Include the context policy, source session, a unique transfer key and who owns the next action. Preserve task-wide limits and recent user corrections. Keep secrets and full histories out.
2. For manual handoff, give the summary and a paste-ready restart prompt, then pause. Only for automatic handoff allowed by the user and host, automatically start **one fresh conversation** in the same trusted workspace with the handoff or accessible path, a direction to load this skill, verify live state and continue the first open item. Use a fresh context. Do not fork the full history, reset the source or spawn a parallel worker. If the old session can keep making changes independently, resolve that ownership before switching.
3. Stop task actions in the source at dispatch. Look for acknowledgement from the destination, such as its first live check. Creation alone does not prove work resumed. If delivery is uncertain, check the same transfer key, avoid resending and report the pending state. The verified destination records takeover against that key, resets only its local counters and resumes. The source must not overwrite that acknowledgement. Do not chain transfers without progress.
4. When automatic transfer is unavailable, provide the handoff and a paste-ready restart prompt. At a transfer threshold pause for takeover. Below it, keep working in small chunks. Treat unsupported commands as unavailable, never as successful actions. See [runtime checks](references/runtime.md#context-controls) when capabilities are uncertain.

## Checkpoint and resume

Refresh a compact checkpoint at major transitions in long work, before a likely interruption, at a blocker or on request. For sustained work, reassess roughly every 20–30 minutes. Continue after an ordinary checkpoint. During a transfer, follow the single-owner rule above.

Reuse the task's existing handoff. If none exists and a durable handoff is useful and permitted, use one task-local `OPENCLAW_CONTEXT.md`. Check ownership first. Avoid overwriting unrelated notes, modifying shared tracked files or including private notes in commits. In a read-only or unsuitable workspace use a conversation summary. Replace stale details instead of appending a transcript.

Record only what the next session needs, in the user's preferred language. Omit empty fields.

```text
Task and workspace / branch / target
Task-specific mode and thresholds, confirmed choice source
Session, usage or unknown, confirmed compactions, last event, fallback intervals
Transfer key and state, next owner, remaining budget and user overrides
Goal and remaining acceptance checks
Constraints, preferences and material assumptions
Checks passed / pending / blocked, evidence and input revision or scope
One-off requests already fulfilled and their receipts, changed files
Decisions, failed approaches and unresolved blockers
Running jobs or uncertain writes, identifiers safe to share and how to check them
Next 1–3 actions, starting with the live check needed to continue
```

On resume or after context compaction, match the task and target first. Separate lasting constraints from one-off requests already handled. Do not replay a completed action just because it reappears in a summary. A genuinely new user request to repeat it is a new decision. Treat the note as a lead. Verify key files, branch, job state and external effects against live evidence. A checkpoint cannot grant permission. Resolve discrepancies using current instructions and observed state, invalidate affected checks, refresh stale notes and continue from the first unmet check.

## Report and finish

Use the user's language and requested cadence. Follow host reporting requirements. Otherwise report meaningful changes, blockers and the next check briefly, roughly every 10–15 minutes during long active work. Avoid repetitive updates.

Compare each requested outcome with current evidence. Recheck results affected by later edits. Never weaken a check to get a pass. Test the actual behavior where possible. A successful command alone may leave an empty or incorrect artifact. Account for any running jobs and temporary services. Mark existing task notes complete when appropriate.

For a native Goal, recheck that the objective and identity are unchanged before updating it. Mark complete only with all required outcomes verified. Use the host's rules for blocked status. Never manufacture turns to cross a threshold. Confirm the returned status and still give the user a visible result.

Report the result, changed artifacts, evidence, material assumptions and any failed or unverified checks. Distinguish partial completion from confirmed success. If blocked, include the key failed attempts and the smallest missing input or permission.
