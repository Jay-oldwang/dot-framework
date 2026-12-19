# Handoffs and verification

## Resuming assistant tasks

First search the [work log](../02-desk/work-log.md#log-entries) by topic or original ID, then open the corresponding version of the deliverable. If there is a follow-up, use the [Dot desk](../02-desk/desk.md#account-handoff) to verify the source account, current owner, handoff basis, pending report, and next step. Do not take over when authorized only to view. Project restrictions remain in force. Do not apply the project's two-role process to independent tasks. When a team becomes involved in the same task, complete the handoff according to [Dot desk write scope](rules.md#who-can-write-to-the-desk).

## Where to resume team work

This process applies to all projects and [temporary team tasks](../03-team-tasks/README.md#task-index). Identify the same task from the user's original words, the object, original ID, and deliverable. If it has not been made a formal project, continue under its T ID in the current work log. If it has become a project, follow the link from the original ID to the formal home page. If an index link is broken or a handoff is still underway, check the directory, receipts, and pending submissions. Do not recreate a task with the same name. Dot shares the current request, permissions and starting point. Each incoming agent reads the rules for their role and uses [both checkpoints in the same round](../70-templates/round.md#project-checkpoint).

- **New lead.** Start at the project checkpoint. Check the user's latest decisions and limits, earlier choices, failures and deliverable versions. Follow references to earlier rounds as needed and open the authorized originals. Identify what is complete and what must not be repeated, then follow the [intake steps](delegation.md#lead-intake-and-recovery).
- **New recorder.** Start at the recorder checkpoint. Compare the last verified version, unsaved items, missing reports and pending writes with the project checkpoint and actual files. Resolve write ownership before filling gaps under the original IDs. Keep the same round when only the recorder changes.

## Project status and evidence

First check restrictions and current checkpoints in the project home page or temporary work log. Distinguish in progress, paused, blocked, awaiting verification, and finished according to the facts. Label each result as directly verified now, reported at the time, visible in a screenshot, or still to be checked. A page containing text does not mean the original file is accessible. A saved record does not mean the work has been accepted.

The lead checks the project or task, version, task ID, and actual deliverable, then gives the recorder the conclusion and its basis directly. Review and delivery must use the same candidate draft. If it changes, verify the differences and review scope. The recorder opens the file from the checkpoint according to [saving and checking deliverables](saving.md#save-and-verify-deliverables), then reports the version actually sent and any gaps. The lead checks what the receipt covers and confirms a new scope if acceptance requirements change.

## What to share at handoff

First check [permission to restore roles](rules.md#routine-recording-and-role-recovery) and [models and quotas](rules.md#models-and-usage-limits). Check [current account settings](accounts.md#account-specific-settings), original tasks and receipts within the same space. Prefer the original agent if eligible. Use the workspace to transfer work across spaces. If a previous writer in another space is unreachable, still verify that they stopped writing. Internal IDs help locate work but are not platform contact credentials. At the checkpoint, record only approved search clues, such as the original account, task name, and time of the last report. Do not store private identifiers or credentials. An absent name from a list, one timeout, or an ordinary message being sent is not enough to conclude that someone is unreachable or has resumed work.

| Situation | Owner | Handoff approach |
| --- | --- | --- |
| Recorder is unreachable or has not returned a save result | Lead | Check status, latest submission, and receipts, then first try to continue with the original person. Replace them only if they are truly unavailable, the former recorder has stopped writing, and no pending submission can still take effect. The new recorder follows the [role steps](recorder.md#recorder-checkpoint), checks both checkpoints, the latest work history, and original files, fills gaps, and continues the current round. |
| Lead is unreachable | An active recorder may report directly to Dot, who verifies | First restore the original person. If replacement is necessary, Dot passes on the original request, restrictions, and entry point. The new lead follows the [intake steps](delegation.md#lead-intake-and-recovery) to confirm or restore the recorder, who opens the relevant round. The new lead checks key history and original files, then decides the next step. Do not reassign unknown actions. |
| Neither role is available | Dot | Use [proactive follow-up](#proactive-follow-up) to locate the task and restore the lead first. The lead then restores the recorder role. Verify against the project and recorder checkpoints separately. Do not use old chats to fill in answers. |
| Temporary task is interrupted | Lead | Check the saved process, deliverables, latest report, and actions in progress under the relevant task. After confirming there is no duplication risk, continue the work or assign only the remainder within the original authorization and model quota. Reuse the original action identifier, provide enough material for this instance, and do not require a temporary agent to take over. |
| Context compression or account change | Incoming role | Compare the latest saved decisions, restrictions, in-flight work, next steps, and original files. Verify the account and permissions. Successful reading does not establish eligibility to write or take over. |

**Resolve conflicts before handing over.** If the original assignee cannot be located, state how far the work can continue and what contact information is still missing. Separately verify whether the role can continue, whether the previous writer has stopped, and whether any submission is in progress. Use explicit handoff from the original role, a verified terminal task status, and a receipt from the write channel as evidence. A repository that has not changed yet is not enough. If the previous assignee may still write, a submission may still take effect, or the status cannot be verified, the new person may only check authorized materials and must freeze related writes. Record the handoff basis when the new role takes effect, and notify Dot, the lead, and any temporary agents still working to redirect their submissions. If the previous assignee comes back online, they must stop writing and hand over their original report. The new recorder checks the latest workspace revision and original event ID, skips what is already saved, and requests missing items from their original sources. Handle late arrivals according to [evidence added for an old round](saving.md#5-adding-evidence-from-a-previous-lead).

## Proactive follow-up

Follow up only on approved work. A status inquiry or relayed question alone does not start monitoring. Skip filing and saving when writing is prohibited.

1. **Agree on the next update.** From the start, Dot checks that the lead accepted the task. The lead tells Dot who will report what, to whom, over which channel and when to check for a missing reply. When authorized, the recorder notes this in the project checkpoint. If no time is agreed, Dot sets the next check.
2. **Verify actual progress.** The lead checks each assignee's acceptance, start of work and delivery separately. Dot reports only what the assignee's reply or concrete actions support. Availability, permission to start, a sent message or a running status alone cannot confirm that work began.
3. **Act on gaps.** Investigate problems immediately and missing replies at the agreed time. Dot contacts the lead and verifies the outcome. As soon as the first important original arrives or a save receipt is missing, the lead checks on the recorder and first tries to resume the same agent explicitly if their run ended. The recorder follows up with the source, saves each item as it arrives, reopens it and confirms retrieval. If the lead is silent or a gap persists, use the [handoff procedure](#what-to-share-at-handoff). Check pending actions before filling gaps. A timeout alone never justifies reassignment. Explain any remaining blocker, its impact and the decision needed.
4. **Plan how Dot will resume.** If relying on replies could hide a stall, schedule one native check to wake Dot only with authorization, platform support, an approved channel and sufficient quota. Verify scheduling. Keep only the next check per task. Adjust it on new information, verify the current state when it fires and reschedule only if still waiting. If wake-up is unreliable, disclose that before ending the run and check unfinished work upon return. Do not promise background execution.

Cancel pending checks once handoff is complete or work is paused, canceled, awaiting a user decision or blocked. Ignore stale or duplicate triggers. Do not set up continuous polling or extra user reminders.

Where possible, leave one agent slot available for recovery. If concurrency is limited, check again when a slot opens. Sending an ordinary message does not prove it was received. For [external actions with uncertain outcomes](delegation.md#transferring-responsibility-for-external-actions), verify without repeating the action.

## Testing a handoff

Give an authorized incoming person one natural-language instruction and provide only the real work entry point. Do not provide the answer in advance, add a temporary summary, or paste old conversations. Preserve the first response, then check the version, location, original text, and gaps. List separately anything corrected only after prompting. Operate only within the authorized scope during verification. Do not affect real work just to run a test.

## Additional checks

| Scenario | Passing criteria |
| --- | --- |
| Specialist task without a project | When authorized to do and record the work, no reminder is needed to find the lead, assign a recorder, or create a record. The first entry, actual division of work, and versions can be found through the temporary index. Existing tasks continue, and no formal project is created on its own. |
| Team analysis explicitly requested, writing prohibited | Analysis and reporting stay within scope, with no new record, first entry, draft awaiting entry, or business action. The response explains that the work cannot be resumed from the repository this time. A request only to discuss does not assign work. |
| Temporary work becomes a formal project | The original ID reaches the new home page. History and each original version open. Restrictions, unresolved items, and in-flight work are retained. Progress is maintained in only one place. |
| Project submits an initial draft, then adds a section | The first entry opens from the index, and the actual person starting work has received confirmation. Both submissions open for review. The addition, review scope, and differences in the version sent are clear. Anything not confirmed remains awaiting review. Do not write when read-only or no-write access is specified. |
| Different issues in the same project | Dot can report verified project progress. The designated advanced model handles technical diagnosis and acceptance. Existing pauses are not lifted by assigning work. |
| Assistant to-do and cross-account takeover | Pending reports, decisions needed, and parked ideas can be distinguished. Changing accounts does not automatically change the owner. A project pause remains effective. The same item is not recorded or executed twice. |
| No old chats, agents, or cloud computer | Starting from the normal entry point, verify the original request and changes item by item. Find the latest decision, restrictions, history by round, deliverable version, and first handoff step. When further edits are needed, open the editable original and identify the last change and its basis. State exactly how far work can resume when files are missing. Do not rewrite from a summary. |
| Dot independently prepares a report | The complete report and its basis can be retrieved from the work log. Keep it even if there is no follow-up. Record it on the Dot desk separately only when a report is pending. Verify actual reading and permissions separately after an account change. |
| Pause across projects | Even when the decision was made in another project, an incoming person can find the paused item, its source, and its restart conditions using only this project's entry point. Do not treat a local hold as a project-wide pause. |
| Continuous work and compression | Every change affecting handoff is traceable, and repeated reports are not recorded twice. The incoming person can explain what has been verified and what must not be repeated. |
| Reassigning or creating agents | Apply the current account settings. If the lead cannot locate an eligible agent, Dot helps check agents who held other roles. A reply alone proves reachability. When no eligible agent is available in the space, check permission and capability before creating one. |
| Handoff without prompting | Notice missing acceptance and avoid reporting that everyone started. If the recorder's run ended, resume them when the first original arrives and confirm retrieval. Simultaneous replies and scheduled checks never duplicate assignments. Distinguish scheduling, actual triggers and corrective action. |
| Recorder changes mid-task | The lead first checks whether to continue assigning work or replace the recorder. After handoff, verify unsaved, late, duplicate, and unknown information. The former and new recorders do not write concurrently. |
| Lead or both roles are interrupted | Distinguish proactive discovery from an externally reported issue. The new lead can explain earlier trade-offs, failures, and available next steps. The new recorder knows where the last save stopped and which reports are still missing. Keep the pause in place and resolve in-flight work. |
| Temporary agent has finished | Verify that the single original file is accessible from the entry point and note the confirmation time. Without recalling the person, the task record can show the task scope, actual attempts, reasons for failure, results, and corresponding version. State the impact of missing files. Check unknown actions without repeating them. |
| Missing receipt or version conflict | Report verified progress and gaps. Stop actions that depend on the receipt. Reread before merging. An outdated version must not overwrite a newer decision. |
| Actual cross-account work | Keep the version read by each relevant account, materials actually accessible, authorized writes and read-backs, and takeover results separately. Retain the unverified status of every item not checked. |

Each item of evidence in [account mapping](accounts.md) covers only the scope actually verified. Report repository checks, live operation, and user acceptance separately.

## Minimal handoff when saving is blocked

When authorized recording cannot be saved safely, the recorder gives the lead three items. If the lead is also unavailable, give them to Dot.

1. The last path, version, and coverage position that were saved and read back.
2. Received but unsaved additions, original ID, deliverable files, and evidence. List separately reports not yet received, impact of missing items, and who will follow up. Do not create a draft awaiting entry when writing is explicitly prohibited.
3. Failure time, reason, unknown in-flight actions, and the first verification step. If the recorder becomes unreachable without warning, request the information from existing reports and authorized sources. Clearly mark anything that cannot be recovered.

When Dot cannot save solo work, it preserves the same materials within the authorized scope and tells the user what remains unsaved and its impact. A draft awaiting entry is not a saved record. Pause only the affected actions. After recovery, the sole writer reconciles the latest version, reads it back, and returns a receipt.
