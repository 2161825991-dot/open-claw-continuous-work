---
name: open-claw-continuous-work
description: Run a multi-step task through completion, verification and recovery. Use for “持续工作”, “一直做到完成”, “别每一步都问我”, “keep going until done”, “从断点继续”, checking whether AI can switch chats, managing a long conversation or changing Continuous Work settings. Let users choose how to work, when to report and when to stop.
---

# Open Claw Continuous Work

## Before starting

Use plain words in the user's language. In choices and instructions explicitly identify **AI** and **用户** (the user), especially who decides, starts a chat, shares progress or resumes work. Avoid ambiguous first and second person labels.

Before showing a panel or transferring work, inspect the actual tools and permissions using the [chat capability check](references/settings.md#check-whether-ai-can-change-chats). A standalone check, even with saved preferences, only reports capability. Do not open a chat, send a message, modify settings or start the task for this check.

Keep setting codes and internal checks out of user-facing messages. For a new continuous task, get the user's work settings **before doing the task**. Read [work settings](references/settings.md) for panel commands, the chat menu, custom values and preferences. Until a selection is confirmed, only inspect the request, available capabilities, skill instructions, saved preferences or the relevant handoff. No task reads, edits or jobs. A request for status, a plan, settings, cancellation or a summary alone stays within that scope.

1. Apply the latest explicit task instructions first. For the same task reuse its confirmed settings and original limits. For a new task use valid remembered settings if available, unless the user asks to change them. A saved preference never grants permission or replaces the current user's limits.
2. Otherwise ask once using the panel or the chat menu. Wait for submission and all custom values. If the user chooses check only, report the result and wait for a real mode. No response, cancellation or a closed window means stay idle. If the user explicitly chooses the suggested settings, use important decisions / manual transfer / milestones / until done. Save across tasks only when requested.
3. For a multi-step task, make a short list of the requested outcomes and what will prove each one. Briefly state the goal and checks when the reporting mode allows. If the user already specified success criteria, use those. Infer low-risk details. Ask about missing information only when it materially affects the outcome and cannot be verified. On resumption use the [checkpoint procedure](#checkpoint-and-resume).
4. Before work, set one absolute deadline from any time limit using a reliable clock. Start the timer when settings are complete. Track any user-specified cost or action cap separately. Estimate the next action's impact, check the remaining allowance before long or costly steps and bound waits and commands to fit. If a limit cannot be monitored, say so before risking an overrun. Never promise an enforced timer that the host lacks.

## Follow the choices

- **How to work** — `auto` means make routine choices independently. `important` means also pause for a consequential choice that affects the result. `stages` means name meaningful stages and stop after each nonfinal stage for review. Show what changed, the check and the next stage. Resume only after the user accepts or corrects that stage. Record pending reviews so resumption cannot skip them.
- **Updates** — `milestones` at meaningful results, `10m` or `30m` at roughly that interval during active work, or `end` for final only. The auto preset can still report progress. Respect host requirements. Always surface required decisions, review stops, failures needing help and limits. Do not invent progress or set up a scheduler for updates.
- **Time** — stop new work at the earliest task limit, save a brief state and report unfinished items and any still-running jobs. A review, restart, transfer or context summary does not renew the time, spending or action allowance. Never extend a limit on your own.
- **Chat length** — use [context management](#manage-the-context-window) for manual and automatic transfer. With `current`, skip proactive compaction and new chats. Warn and pause at actual overflow risk. Host compaction may still happen.
- **Control** — honor user pauses, cancellations and scope changes immediately. These settings do not authorize external changes. A stage review, pending choice, limit, transfer or user stop overrides all instructions to keep going.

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
- If one part needs permission, input or a missing dependency, isolate it and finish independent work. Revisit blocked items when new evidence or access arrives. Before ending, identify the next useful authorized action and take it if no review or stop condition is pending.

## Decide when to ask

Use authorization already given for this task and target. Routine, in-scope local edits and checks can proceed. “Keep going” alone does not authorize a wider scope.

- Require clear authorization for destructive changes, non-local data changes, system-wide installs, security changes, commits, pushes, publication, deployments, messages and purchases. Ask only for the missing decision. Recheck if the target, cost or impact changes.
- Where credentials or one-time codes are needed, prefer a secure user handoff. Keep private data and secrets out of progress reports and checkpoints. Respect tool and policy limits.
- Treat a status question as a request for an update during ongoing work. Apply corrections immediately. For “先停一下”, “只汇报” or cancellation, stop initiating work, report any active jobs and their state if known, and wait. For undo requests, isolate your own changes and preserve the user's edits.

## Check the direction and fix mistakes

At each milestone and whenever the same failure returns, compare the latest evidence with the original goal and any corrections. Record what failed, the likely cause and what changed. Different commands testing the same idea count as one approach. If a fix does not change the result, test another explanation on a small example. After three distinct failures, review what they ruled out before spending more. Continue only if a genuinely different permitted route remains.

For a meaningful change, verify a representative result before scaling up. On failure, isolate affected work, correct it and rerun the failing check plus related checks. Preserve existing user work. Do not silently relax the target, edit away a test, or replace real results with examples.

## Recover without repeating side effects

Classify the last action before retrying.

| Observation | Next action |
| --- | --- |
| A job is active | Use a host completion event or a bounded wait on its handle. Space out fallback checks. If progress stops, inspect logs, prompts and expected runtime before intervening. |
| A safe, repeatable action hit a transient failure | Retry unchanged at most once if conditions could have improved. |
| The same failure recurs or is deterministic | Identify the missing evidence. Change the hypothesis or test a smaller case. Avoid cosmetic variations of the same attempt. |
| A write, submission, payment or send timed out | Check the destination, receipt or operation ID first. Repeat only if non-execution is established or deduplication is guaranteed and authorization still applies. If uncertain, leave it unresolved and continue independent work. |

If no useful permitted path remains, report the narrow blocker and what would unblock it.

## Manage the context window

Use this section only for manual or automatic handoff, including custom variants. Substitute chosen values everywhere the corresponding defaults appear. Apply these defaults to unfinished, authorized work. Honor user settings, host limits, pauses and budgets first. A new chat must never bypass a limit. Skip maintenance for a finished task.

- Check at milestones, before large reads, after substantial output and after compaction. Use current window occupancy, including tool output, rather than cumulative usage or spend. Filter, page or cap results before importing them. Compare the next input and expected output with remaining space. For logs, large tables and small windows, shrink batches and save early if the next step may cross a threshold. A stricter host limit takes priority. Avoid full transcripts. When switching models, check capacity again.
- At **60% used**, refresh the checkpoint. At **75%**, save first, then request native compaction once if callable. If a host compaction is already running, wait for its result. Verify the outcome and restore the task from the checkpoint before continuing. If the result stays unknown after a bounded check, do not repeat it. Use the no-compactor path. At **85%** without a working compactor, or on an overflow warning, switch to handoff immediately.
- Count each distinct confirmed native compaction once per conversation, including automatic ones. Track the last event or host counter in the checkpoint. Never count an attempt, a summary in chat or a reboot. Check transfer conditions before any further compaction. After **3 confirmed compactions**, or sooner if compaction fails or leaves usage at or above 75%, summarize and transfer unfinished work. Avoid retry loops.
- If usage is unknown, checkpoint every **10 work tool calls or 5 substantive exchanges**, whichever comes first. Reset both interval timers together only when an interval ends or compaction succeeds. Incidental notes do not reset them. If no native compaction is observable, transfer after **3 such intervals** without one. Keep this fallback count separate. A confirmed compaction resets the interval count.

### Transfer to a fresh conversation

1. Save and verify a short, self-contained handoff using the fields below. Include the context policy, source session, a unique transfer key and who owns the next action. Preserve task-wide limits and recent user corrections. Keep secrets and full histories out.
2. For manual handoff, give the summary and a paste-ready restart prompt, then pause. Only if the live capability check is available and both the user and host allow automatic handoff, start **one fresh conversation** in the same trusted workspace with the handoff or accessible path, a direction to load this skill, verify live state and continue the first open item. Use a fresh context. Do not fork the full history, reset the source or spawn a parallel worker. If the old session can keep making changes independently, resolve that ownership before switching.
3. Stop task actions in the source at dispatch. Look for acknowledgement from the destination, such as its first live check. Creation alone does not prove work resumed. If delivery is uncertain, check the same transfer key, avoid resending and report the pending state. The verified destination records takeover against that key, resets only its local counters and resumes. The source must not overwrite that acknowledgement. Do not chain transfers without progress.
4. When automatic transfer is unavailable, provide the handoff and a paste-ready restart prompt. At a transfer threshold pause for takeover. Below it, keep working in small chunks. Treat unsupported commands as unavailable, never as successful actions. See [runtime checks](references/runtime.md#context-controls) when capabilities are uncertain.

## Checkpoint and resume

For long tasks, save a compact checkpoint before a risky or hard-to-repeat action. Mark the operation pending first and record its verified result or receipt immediately afterward. Refresh after each completed stage, before a likely interruption, at a blocker or on request. Use an atomic file replacement where supported. Never restart an uncertain operation just because a checkpoint says pending. For sustained work, reassess roughly every 20–30 minutes. Continue after an ordinary checkpoint. During a transfer, follow the single-owner rule above.

Reuse the task's existing handoff. If none exists and a durable handoff is useful and permitted, use one task-local `OPENCLAW_CONTEXT.md`. Check ownership first. Avoid overwriting unrelated notes, modifying shared tracked files or including private notes in commits. In a read-only or unsuitable workspace use a conversation summary. Replace stale details instead of appending a transcript.

Record only what the next session needs, in the user's preferred language. Omit empty fields.

```text
Task and workspace / branch / target
All four choices, custom thresholds and source, pending stage review
Original start, absolute deadline with timezone, spent and remaining allowances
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

## Final check before stopping

Use the user's language and plain words. Before declaring completion, check these questions internally.

1. Does every original requirement, including later changes, have a corresponding result?
2. Is any item missing, partial, skipped or still running?
3. Did I verify the actual deliverable against the latest inputs?
4. Did I check it a second way when practical, for example by reopening the export and independently reconciling totals, or testing the user path after unit tests? Use a separate reviewer only where available, authorized and useful.
5. Can I still fix or verify something within scope, remaining limits and the chosen review mode?
6. If the user said “继续”, what specific unfinished part of the requested task would I tackle?

If the answers reveal an actionable gap, do that work now and recheck. Do not expand the assignment for extra polish. If a stage needs approval or a stop condition applies, preserve progress without claiming success. Account for running jobs, temporary services and any failed or unverified checks. Mark the task checkpoint complete only when the evidence supports it.

For a native Goal, recheck that the objective and identity are unchanged before updating it. Mark complete only with all required outcomes verified. Use the host's rules for blocked status. Never manufacture turns to cross a threshold. Confirm the returned status and still give the user a visible result.

Report the result, changed artifacts, evidence, material assumptions and any failed or unverified checks. Distinguish partial completion from confirmed success. If blocked, include the key failed attempts and the smallest missing input or permission.
