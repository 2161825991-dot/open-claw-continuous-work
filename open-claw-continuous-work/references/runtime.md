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
