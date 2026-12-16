# Runtime checks for interrupted work

Use the controls exposed by the installed client. Chat commands such as `/goal` belong in a supported composer. A CLI on the same machine may use a different session, profile or Gateway.

## The assistant went quiet

1. Match the thread or session, workspace and task. Inspect the current Goal if supported, the last completed action, pending approvals and any live job. Distinguish an agent turn ending from its command finishing.
2. Check the most recent run, time, progress event or changed artifact. An active flag by itself proves neither execution nor a future wake-up. If user input, an approval, a tool result or delivery is pending, resolve or await that dependency instead of creating a second worker.
3. If the turn ended with an error, interruption, timeout or budget limit, preserve the verified state and identify the specific recovery condition. Honor cancellation and pause. Never reset a session, renew a budget or install an automation as a workaround.
4. If still in an authorized active turn, continue independent work or the next unmet check. If future continuation cannot be verified, give the last confirmed result, unresolved step and exact way to resume in the same workspace.

## A process handle is missing

Look for the original job ID, logs, output modification time or destination receipt. A process handle may expire after a restart even when work reached its destination. Match the job to its target and inputs. Check whether another worker owns it. For an uncertain write, keep it pending until reconciled. Relaunch repeatable work only after ruling out a conflicting active job.

## A native Goal is available

- In Codex, inspect the current thread Goal. In OpenClaw, inspect the session Goal on the actual Gateway. A goal in one does not establish an independent goal in the other. Avoid overlapping loops for the same work.
- Use the current tool contract for lifecycle operations. Hosts differ on blocking thresholds, resume permissions and whether an ordinary Stop pauses the persistent objective. Report the observed state if a user asks to pause and the host cannot confirm it.
- Verify automatic continuation from a subsequent run, continuation count or tool event. Older clients may retain an objective across messages without starting new turns. Never create dummy tool calls to force continuation.
- For a scheduled run, verify the scheduler's enabled state, next run and timezone, then use run history and output to distinguish execution from delivery when due. Do not poll indefinitely for a future appointment.

Host references when version-specific behavior matters include [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), [OpenClaw Goals](https://docs.openclaw.ai/tools/goal) and [OpenClaw background processes](https://docs.openclaw.ai/gateway/background-process).

## Context controls

Use the confirmed task policy from the skill. The thresholds below refer to manual and automatic presets. Apply custom thresholds in their place. Skip proactive management in current-chat mode.

Check what the agent can actually invoke. A command available to a human in the chat composer may have no corresponding model tool. Never type slash commands into a shell or send them as plain text expecting a state change.

| Client | User-facing controls to check |
| --- | --- |
| [Codex CLI](https://developers.openai.com/codex/cli/slash-commands/) | `/status`, `/compact`, `/new` |
| [OpenClaw](https://docs.openclaw.ai/concepts/compaction) | `/status`, `/compact`, `/new` |
| [Claude Code](https://code.claude.com/docs/en/commands) | `/context`, `/compact` |
| [Gemini CLI](https://geminicli.com/docs/reference/commands/) | `/compress` |

- If the host shows remaining space, subtract that percentage from 100. Use a projected load only to prepare early. Recheck actual usage after limiting input. Do not assume a fixed window from a model name.
- Prefer a session-scoped completion counter or distinct event IDs. Reconcile a host counter as an absolute value, never add it on each read. If starting mid-session with no reliable history, count observed completions from then on. A missing reading is unknown. Persist the last confirmed event across summaries.
- If native compaction is unavailable at 75%, update the handoff, stop bulk input and use only small, necessary reads until the transfer threshold. A text summary cannot free window space. If there is no reliable measurement and no confirmed compression, follow the interval fallback in the skill.
- Before transfer, finish or identify in-flight operations and preserve receipts. Use one key per task and source session. Mark the transfer pending before dispatch. After an uncertain response, look up that destination and key. Never start a second conversation as a retry. If the destination cannot read the file, use the minimal redacted summary in the same trusted scope.
- On arrival, confirm the destination is fresh, the task matches, and no other session is acting on it. Acknowledge the key, check live state and perform the first outstanding action. If the same input overwhelms a fresh window before any progress, split or filter it. If that fails, report the specific obstacle instead of opening another chat.

Suggested restart prompt, with the actual handoff included or linked:

```text
Continue the unfinished task using open-claw-continuous-work. Read the attached handoff.
Verify the transfer key, workspace, limits, running jobs and completed writes.
Acknowledge takeover, then perform the first unmet check. Keep the same confirmed context policy and remaining task budget.
```
