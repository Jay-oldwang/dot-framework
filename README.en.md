# Dot Framework

**English** · [简体中文](README.md)　|　[Get started](#get-started) · [Customize](#make-it-your-own) · [Sample handoff](examples/book-club.en.md) · [Role guides](#role-guides) · [v1.0.1](#updating-a-private-copy) · [CC BY 4.0](LICENSE)

**Give your AI team a shared memory of its work. Pick up where you left off, even in a new chat or with a different team.**

> “Pick up yesterday’s book club plan. The projector costs another 24 yuan. Still no booking.”

## Why we built this

Where’s yesterday’s draft? Was the room priced for two hours or three? Does the extra 24 yuan change the recommendation?

An agent may leave a draft in a temporary folder and the reason for a correction buried in another chat. By the next morning, changing one line can mean explaining the whole job again.

Dot Framework helps your team keep **complete drafts, the reasons behind decisions and open tasks** in a private workspace you control. A new teammate can see what changed, why it changed and which actions are still on hold.

Dot Framework is a set of Markdown instructions, workflows and templates for ChatGPT Dot and agent teams. You can start with Dot alone. There’s no code to install or server to run.

## What you can do

| Ask in your own words | How the team responds |
| --- | --- |
| “Revise the last draft.” | Dot finds the task and original, handles simple edits and keeps both versions when authorized. |
| “Compare three options and recommend one.” | A specialist lead weighs the options, assigns help as needed and reviews the result. One recorder tracks contributions, evidence, failed attempts and corrections, then saves each full draft. |
| “What still needs my decision?” | Dot checks the desk and projects, distinguishing pending reviews, approvals and work on hold. |
| “Have a new team take over.” | Authorized successors check access, outstanding actions and whether the previous writer has stopped. The new lead checks where work stopped. The new recorder checks what was saved and what’s missing. |

## How the team works

```mermaid
flowchart TD
    U["You"] --> D["Dot · Intake and delivery"]
    D -->|Routine request| S["Solo work"]
    D -->|Specialist task| L["Lead · Decisions and review"]
    L -->|Assign as needed| A["Temporary agents"]
    L -->|Appoint| R["One recorder"]
    A -->|Deliverable| L
    A -->|Same deliverable| R
    S --> W[("Your private workspace")]
    R -->|Save and verify each round| W
    W --> N["An authorized successor picks up the work"]
```

### Back to the projector fee

In the [fictional book club example](examples/book-club.en.md), the new team opens yesterday’s review copy. The recorder had verified that the room was needed for two hours. The earlier calculation used three by mistake. The team keeps the corrected estimate of 324 yuan and adds only the projector fee.

> **The total is now 348 yuan, with 12 to spare.** We still recommend the community room. If extra charges exceed 12 yuan, switch to an online meeting. Both drafts are saved. We’re waiting for your decision and haven’t booked anything.

### What we tested

These observations come from the original team’s daily work and controlled tests.

| Scenario | What happened |
| --- | --- |
| Teamwork | Dot appointed a specialist lead who delegated as needed. The recorder logged work in stages, reopened the files and checked the version sent for review. |
| Cross-account handoff | A second authorized account retrieved a review draft and open decisions, then revised it. The first account resumed from the same record. |
| Interrupted work | In controlled tests a lead resumed an interrupted recorder. When both roles were replaced, the new team picked up the work from existing records. |

Someone had to initiate and check recovery. Each account needs its own access. Unsaved material cannot be recovered from the workspace. **Unattended operation, automatic recovery after an unexpected failure and first-time setup of this public template on a fresh account remain unverified.**

## Make it your own

Edit the instructions and rules in your private copy, or [ask Dot to preview the changes](en/01-guide/accounts.md#customize-the-team). Keep the conventions that fit your work.

- **Models and reasoning.** Our original team specified **GPT-6.3 Astra / Ultra** for the lead and recorder. Temporary agents used the same model, with reasoning levels chosen by the lead for each task. [Choose settings by role](en/01-guide/rules.md#models-and-usage-limits) based on availability, budget and needs. The template grants no permission to run models or spend credits.
- **Responsibilities and records.** Ask Dot to relay only or handle routine requests independently. In your [custom instructions](en/custom-instructions.md), specify what to record, who may read it and when to wait for approval.
- **Storage.** The walkthrough uses a private GitHub repository. You can adapt the framework for [another private cloud workspace](#use-another-cloud-service). Check that Dot can read, save and retrieve files there.

## Get started

These three steps use GitHub. Using a private drive or team document space? [Skip to cloud setup](#use-another-cloud-service). Check reading and saving first. Try teamwork when you need it.

1. **Make a private copy.** Open the [public template](https://github.com/Jay-oldwang/dot-framework), select **Use this template → Create a new repository** and choose **Private**. Reuse an existing private copy if you have one. **Continue in the English README in your own repository.** Check the owner, repository name and Private label. Work log links open in the repository you are viewing. Keep real work out of the public template and its issues. [GitHub instructions](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)
2. **Connect GitHub.** In ChatGPT, open **Settings → Plugins → GitHub** if available and limit access to your copy where possible. The [standard GitHub connection](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) supports reading. To save automatically, Dot needs a separately authorized way to write and reopen files. You can also [save manually](#if-you-only-have-read-access).
3. **Send this to Dot.** Replace the placeholder with your private repository URL. Send only this block for the first check.

```text
My private workspace is [private GitHub repository URL].
Reply in English. Verify ownership and private visibility first. If unsure, stop and explain how to check.
Use en/ for a new workspace.
Read en/AGENTS.md, en/01-guide/setup.md, en/01-guide/rules.md
and en/custom-instructions.md. Follow the first connection guide.
Report the repository, branch and revision you read. Show evidence for reading, saving and reopening,
custom instructions and delegation. Mark untested capabilities.
Suggest a solo setup with an account label, time zone and recording and sharing scope.
Keep my current instructions. Preview the short additions and tell me how to verify them. Team settings can wait.
Wait for approval. For now, do not write files, change settings, delegate or start work.
```

**Review before saving.** Writes and delegation will usually be unverified after this read-only check. Confirm your private URL, account label, time zone and the [short version](en/custom-instructions.md#short-version). To help future chats find the workspace, send this after reviewing the preview. You can skip it for a one-time test.

```text
I confirm the proposed account label and time zone. Merge only the approved short additions
into this Dot’s custom instructions. Keep existing requirements.
Reopen and check the private URL, working directory and original requirements.
If you cannot save directly, give me the text to copy.
Do not write to the repository, enable routine saving or delegate.
```

If needed, merge and check the text manually in this Dot’s settings where supported. If you skipped setup, supply the private URL when needed in the next chat. Connect each new account separately.

**Choose one place to keep records.** For a new English workspace use [en/](en/AGENTS.md) for rules, logs, templates and project folders. The Chinese edition starts at the repository root. Keep all accounts on the same set of records. If you already have work in one edition, continue there and ask for replies in your preferred language. Changing languages never requires a second log or a migration.

## Use another cloud service

Already using GitHub? [Try saving and resuming a draft](#try-saving-and-resuming-a-draft). To use a private drive or team document space, skip the GitHub connection steps above.

1. On the [public template](https://github.com/Jay-oldwang/dot-framework), choose **Code → Download ZIP**. Extract the files and keep the folder structure in a space restricted to authorized readers. Keep existing files intact and verify the new location before switching. Write to only one location at a time.
2. Give Dot a folder location through an approved connection and check access with the prompt below. Keep credentials out of chat and public sharing off. Verify that Dot can open the uploaded files.
3. Try the fictional task below. Save, reopen and retrieve it in a fresh chat. Use [cloud revisions or separate versioned files](en/01-guide/saving.md#using-another-storage-service) in place of commit IDs. Check recorder write access and successor read access separately before using a team. With read-only access, save manually.

```text
My private workspace is [cloud folder URL or connected path]. Check ownership, sharing and access in read-only mode.
Stop and explain if you cannot verify privacy. Reply in English.
Read en/AGENTS.md, en/01-guide/setup.md, en/01-guide/rules.md and en/custom-instructions.md.
Keep existing work in place. Which files could you open? How are versions identified?
Flag any links or permissions that need adjustment. Preview short instructions using this location.
Keep existing requirements. Follow the first connection guide to confirm my account label, time zone and sharing scope.
Do not change settings, write files, move data or delegate.
```

## Try saving and resuming a draft

Confirm the account label and time zone for this test. You can try it without saving persistent instructions. The prompt authorizes only this fictional example. If you know you only have read access, use the manual save option.

```text
Draft a book club invitation for 12 people this Saturday at 3 pm. The venue is undecided.
Work on your own. For this test only, save the work notes and full draft
in the private workspace we just confirmed. Reopen the draft from the work log
and give me a link or path to the saved version. Do not delegate or send the invitation.
If you cannot save, explain why and give me the complete entry and draft in one Markdown block
for manual saving. Do not switch accounts or services.
```

If needed, [save the draft manually](#if-you-only-have-read-access). Open the saved file in your private workspace and check the full text. In a fresh conversation with the same Dot, send only this question without pasting the previous chat.

```text
Where did we leave the book club invitation? Find the saved draft,
give me its link or path and tell me what is still undecided. Read only. Do not edit or send it.
```

**Check the result.** Follow the link or path and compare the same revision and text, including 12 people, Saturday at 3 pm and the undecided venue. If you supplied the URL again, you verified retrieval with a hint. A manual save tests reading only. Verify automatic saving, unprompted retrieval, teamwork and cross-account handoffs separately.

### If you only have read access

From **your private workspace**, open `en/02-desk/work-log.md`. Under **Log Entries**, keep prior entries and add the date, time zone, request, decisions, full draft and open question from Dot. Save the edit and try retrieval. If your work already lives in the Chinese edition, use its existing log. If a write may already have succeeded, check the latest version before adding a duplicate.

| What happened | What to check |
| --- | --- |
| Dot cannot see the private workspace | Check the connected account and which folders or repositories it can access. Keep it private. Never paste a token into chat. |
| Dot can read but cannot save | Keep your original, use the manual steps above if appropriate and verify any new write method separately. |
| Solo saves work but team capabilities are unknown | Continue solo tasks within scope. Check delegation, both recipients, recorder write access, models and quotas before relying on a team. |

## Start using Dot for everyday work

A one-time test grants no standing permission to save future work. For solo use, adapt the following message to your preferences, review the preview and approve only what you want to keep.

```text
Start with solo work. Use “Personal” as my account label.
Use en/02-desk/ for a new English workspace. Keep existing records in their original location.
For future solo tasks I explicitly assign, you may save the process and full deliverables
there if everyone with access to my private copy may see them.
Exclude personal chats, credentials and sensitive material. Do not archive requests
marked discussion only, read only or no writing.
Preview the proposed custom instructions and workspace preferences. Keep my existing rules.
Wait for my confirmation before saving, then reopen and verify the changes.
Do not enable a team, send anything externally or change permissions.
```

## Everyday requests

These examples assume the corresponding work and recording permissions are in place.

| What you say | What should happen |
| --- | --- |
| “Shorten just the first paragraph. Show me first.” | Dot opens the original and preserves both versions. The new draft awaits review. No invitation goes out. |
| “Compare three ways to run the club. Include a budget and risk analysis.” | A specialist lead organizes the work. If no project fits, the recorder opens a temporary task and keeps the analysis and actual drafts. |
| “Pause venue booking. Continue the other preparations.” | The booking restriction stays in effect. Other authorized work continues. “Continue” alone cannot lift a pause. |
| “Let’s just discuss it. Don’t change anything.” | Discuss only. No records, writes or unsolicited delegation. |

## Optional team trial

See a [worked example of a handoff](examples/book-club.en.md). To try it yourself, ask for a proposal first.

```text
I want to try teamwork once. Recommend a native channel, model, reasoning levels,
usage limits and sharing scope based on this account’s capabilities.
Tell me what you have verified and what still needs testing. Wait for approval before assigning work or writing.
```

Only if you accept the proposal, adapt and send this message.

```text
I approve the proposed setup and authorize actual delegation and teamwork for this fictional task only.
Save the work history and deliverables in this private workspace.
Compare three ways to run a book club for 16 people with a total budget of 480 yuan per session.
Give me costs, risks and a recommendation for review.
Do not book, send or publish anything. Use only approved channels and quotas. Report any blockers.
```

Check [temporary tasks](en/03-team-tasks/README.md#task-index) or the existing project. Look for a first entry saved and checked before research, assignments, trade-offs, a complete draft and both checkpoints. In a fresh chat ask “Where did we leave the club plan? Show me the latest draft and open decisions. Read only.”

## Find your work

- **Open commitments** · [Follow-ups](en/02-desk/desk.md#open-items-and-follow-up) · [Ideas and notes](en/02-desk/desk.md#ideas-and-notes)
- **Solo work** · [Log entries](en/02-desk/work-log.md#log-entries) · [Deliverables](en/02-desk/deliverables/README.md)
- **Team work** · [Temporary tasks](en/03-team-tasks/README.md#task-index) · [Formal projects](en/01-guide/project-index.md#project-overview)

When you ask for outstanding decisions, Dot checks the desk, solo log, team tasks and relevant projects. At the top of each round, the **project checkpoint** tells the next lead where the work stands. The **recorder checkpoint** shows what was saved, what is missing and who to ask.

## Role guides

| Role | Start here | Responsibilities |
| --- | --- | --- |
| Dot | [Setup and delegation](en/01-guide/setup.md) | [Choose who does the work](en/01-guide/workflow.md#choosing-who-does-the-work). Save independent work within [desk permissions](en/01-guide/rules.md#who-can-write-to-the-desk), contribute to general tasks and leave specialist decisions to the lead. |
| Lead | [Intake and recovery](en/01-guide/delegation.md#lead-intake-and-recovery) | For recorded work, appoint one recorder and verify the opening entry before starting. Read the history and originals, decide what comes next, assign work and review the exact version. |
| Recorder | [Recorder guide](en/01-guide/recorder.md) | Keep a chronological record of everyone’s work, including your own. Collect and verify each file, maintain both checkpoints and flag issues directly to Dot when necessary. |

Teams have [two standing roles](en/01-guide/rules.md#two-standing-roles). The [lead assigns temporary agents](en/01-guide/delegation.md#temporary-assignments) as needed. Each sends the [same report and deliverable](en/70-templates/report.md) to both the lead and the recorder.

## Reference

- [Agent entry point](en/AGENTS.md) · [Custom instructions](en/custom-instructions.md) · [Account preferences](en/01-guide/accounts.md#workspace-preferences)
- [Everyday requests](en/01-guide/workflow.md) · [Standing rules](en/01-guide/rules.md) · [Models and usage limits](en/01-guide/rules.md#models-and-usage-limits)
- [Create a project](en/01-guide/projects.md) · [Project home page](en/70-templates/project.md) · [Round and checkpoints](en/70-templates/round.md)
- [Safe saves and conflicts](en/01-guide/saving.md) · [Handoffs and verification](en/01-guide/handoffs.md) · [Maintenance log](en/01-guide/maintenance.md)
- [Additional handoff tests](en/01-guide/handoffs.md#additional-checks) · [Recorder handoff](en/01-guide/recorder.md#recorder-checkpoint)

This framework does not grant permissions, start background monitoring, sync every conversation or guarantee execution. A successor can recover only what was saved and remains accessible. Check uncertain external actions before retrying.

## Updating a private copy

This template is **v1.0.1**. See the [release notes](https://github.com/Jay-oldwang/dot-framework/releases/tag/v1.0.1). This update expands the team handoff example and explains how to choose models and reasoning levels by role and adapt the template to another private cloud workspace.

Record the current private revision and merge only the rule and blank template changes you want. Keep your logs, deliverables, preferences, projects and custom instructions. Never overwrite your entire copy or submit private edits upstream. Reopen an old draft through its original entry point and verify that restrictions still apply.

## License

Dot Framework is an independent community project. Its original documentation, instructions and blank templates use [CC BY 4.0](LICENSE). Work you add remains subject to its owners’ rights.
