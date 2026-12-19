# Dot Framework

**English** · [简体中文](README.md)　|　[Get started](#get-started) · [Field reports](#what-we-tested) · [Walkthrough](examples/beta-launch.en.md) · [Customize](#make-it-your-own) · [Role guides](#role-guides) · [Health check](#workspace-health-check) · [v1.3.0](#updating-a-private-copy)

**Build an AI team with ChatGPT Dot. Keep projects moving when the team changes.**

You spent three days refining a plan with an AI team. On day four, the agent that wrote the draft has finished, and the file is on a temporary machine. You want to change one line. First you have to dig through chat, find the version you approved and explain why you dropped the other idea.

Dot Framework keeps the work in a private workspace you control. **Dot handles routine requests, a specialist lead directs complex assignments, and a recorder saves the work history and complete drafts each round.** The next time you say “Pick up where we left off,” an authorized replacement can find the original, see which decisions still stand and tell you what needs your approval.

The framework consists of Markdown instructions and templates for ChatGPT Dot. No coding or server setup is required. [Try it with Dot alone](#try-saving-and-resuming-a-draft) · [See how a team works](#how-the-team-works)

**From the field**　One proposal went from one authorized account to another and back, leaving five drafts. How did the new lead identify the one the user received? [Follow the handoff and see where the team jumped ahead →](case-studies/cross-account.en.md)

## Which draft should a new team edit?

**Fictional handoff**　You’re inviting people to try a podcast editor. Two days later the original lead and recorder have finished. You switch to another account authorized to take over and send one message.

> Windows is slipping by two weeks. Update the beta invitation using the version I approved last time. Hold off on sending it.

The team finds two drafts. **The most recent file would lead them straight to the wrong claim.**

| What the team opens | What the record says |
| --- | --- |
| [v0.1 · Select text to cut the matching audio](examples/beta-launch.en.md#v01) | You approved the wording. Sending still needs your permission. |
| [v0.2 · Fix every slip in one click](examples/beta-launch.en.md#v02) | A later alternative. The [product notes](examples/beta-launch.en.md#feature-check) only confirm that users can delete a selected clip. The team dropped the one-click claim. |

The new lead checks which draft you actually received and starts from v0.1. The new recorder verifies both originals, saves the revision and checks it word for word against the copy Dot delivers to you.

> **[v0.3 · Revised invitation for review](examples/beta-launch.en.md#v03)**
>
> Recorded an hour of audio and want to cut one flub? Select the sentence in the transcript, listen back and delete it. The matching audio goes with it.
>
> Mac users are invited to try the beta first. We expect Windows access to follow two weeks later.

The new team never saw the original conversation. Compare the drafts and you’ll find the opening preserved word for word. Only the schedule changed. The invitation awaits your review and hasn’t gone out.

[Follow the fictional handoff through two rounds and three full drafts →](examples/beta-launch.en.md)

## How the team works

```mermaid
flowchart LR
    D["Dot"] -->|Routine| S["Solo work"]
    D -->|Specialist| L["Lead and agents"]
    L -->|Work and files| R["Recorder"]
    S -->|Save| W[("Private workspace")]
    R -->|Save and check| W
    W --> N["Next session"]
```

- **Dot takes your request.** It handles routine tasks and tracks any follow-up it owes you. For specialist work it passes your words, materials and permissions to the lead. Say “relay only” to keep Dot out of research and drafting.
- **The lead owns the result.** The lead decides how to approach the task, assigns temporary agents as needed and reviews the exact version for delivery. Each agent sends the same work directly to both the lead and the recorder.
- **The recorder prepares the handoff.** One recorder per active task tracks contributions, decisions and failed attempts, saves full drafts and reopens them to verify the contents. Each handoff answers two questions. **Where did the work stop? Which files were saved?**

**Three people said they were ready. Has work started?** The recorder saves a short opening entry in the designated private workspace and reopens it through the index. The lead verifies it, assigns work and checks each person’s acceptance and first action before reporting who has started. If the recorder’s run has ended when the first draft arrives, the lead [resumes the recorder or arranges a handoff](en/01-guide/rules.md#reuse-before-creation) without waiting for the other drafts.

Dot and the lead agree on [the next update](en/01-guide/handoffs.md#proactive-follow-up). Dot can schedule a single check when needed only if the feature is available and authorized. Try asking “Which drafts are in the private workspace? Give me links I can reopen.”

Prefer a smaller example? The [book club walkthrough](examples/book-club.en.md) shows how a team revises a budget while keeping a booking on hold.

### What we tested

The first three reports cover the maintainer’s own work and controlled exercises in an earlier workspace. The fourth follows a test of the public template and a bug reproduced and fixed using synthetic data. All four omit identities and identifiable business details. They are separate from the fictional walkthrough above and make no claim of external adoption.

| Field report | What the team found |
| --- | --- |
| [Two accounts, five drafts. Which one should the next team edit?](case-studies/cross-account.en.md) | A second account verified the review copy, raised four questions and revised the plan with permission. The first account retrieved the revision and continued the same task. |
| [Both roles changed. How did the team verify the previous draft?](case-studies/team-replacement.en.md) | A comparison confirmed that the old draft survived intact. In a separate interruption drill, the last recorded check was one version behind the saved text. |
| [The recorder’s run had ended. Was the research still moving?](case-studies/recorder-resumption.en.md) | The lead had resumed the recorder twice before the user checked in. The team could retrieve the full review copy but only a summary of the partial draft. |
| [Both links worked. Why did they point to an old round?](case-studies/current-round.en.md) | Dot found that two working links could hide the review draft in a synthetic example. The follow-up tests distinguish an active round from a continuation note or an archived snapshot. |

Someone had to initiate and check recovery. Each account needs its own access. Unsaved material cannot be recovered from the workspace. **Unattended operation, automatic recovery after an unexpected failure and first-time setup of this public template on a fresh account remain unverified.**

## Make it your own

Edit the instructions and rules in your private copy, or [ask Dot to preview the changes](en/01-guide/accounts.md#customize-the-team). Keep the conventions that fit your work.

- **Models and reasoning.** Share one private workspace across accounts. [Choose settings per account](en/01-guide/accounts.md#account-specific-settings) or let the lead select levels for temporary agents. Each assignment follows your current request, then the assigning account’s settings, then your confirmed defaults. A level fixed for all delegates applies at every step. The template grants no permission to run models or spend credits.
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
Read en/AGENTS.md, en/01-guide/setup.md, en/01-guide/accounts.md, en/01-guide/rules.md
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

**Choose one place to keep records.** For a new English workspace use [en/](en/AGENTS.md) for rules, logs, templates and project folders. The Chinese edition starts at the [repository root](AGENTS.md). Keep all accounts on the same set of records. If you already have work in one edition, continue there and ask for replies in your preferred language. Changing languages never requires a second log or a migration.

## Use another cloud service

Already using GitHub? [Try saving and resuming a draft](#try-saving-and-resuming-a-draft). To use a private drive or team document space, skip the GitHub connection steps above.

1. On the [public template](https://github.com/Jay-oldwang/dot-framework), choose **Code → Download ZIP**. Extract the files and keep the folder structure in a space restricted to authorized readers. Keep existing files intact and verify the new location before switching. Write to only one location at a time.
2. Give Dot a folder location through an approved connection and check access with the prompt below. Keep credentials out of chat and public sharing off. Verify that Dot can open the uploaded files.
3. Try the fictional task below. Save, reopen and retrieve it in a fresh chat. Use [cloud revisions or separate versioned files](en/01-guide/saving.md#using-another-storage-service) in place of commit IDs. Check recorder write access and successor read access separately before using a team. With read-only access, save manually.

```text
My private workspace is [cloud folder URL or connected path]. Check ownership, sharing and access in read-only mode.
Stop and explain if you cannot verify privacy. Reply in English.
Read en/AGENTS.md, en/01-guide/setup.md, en/01-guide/accounts.md, en/01-guide/rules.md and en/custom-instructions.md.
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

## Workspace health check

Can the next team find where work stopped and open the draft you reviewed? Ask Dot in plain language.

```text
Check whether this project is ready for handoff. Tell me which revision you checked, what needs attention and what you couldn't verify. Don't change anything.
```

Dot checks on first connection. At handoff and before an important delivery, the lead asks the recorder to check the relevant item. They can run the trusted script proactively with execution permission and a current local copy. With cloud read access alone, they follow the index, checkpoints and originals manually. The framework works without Python.

To check a copy yourself, run this from the repository root with Python 3.9 or later.

```bash
python -IB tools/check.py --lang en
```

The offline, read-only script checks links, empty files, index entries and handoff notes. For project folders it checks the listed active rounds against both checkpoint links and flags unclear or history-only entries for review. Still open the original to verify its contents and version. [Check one project and interpret the results](tools/README.en.md)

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

The trial below includes a [recorder write check](en/01-guide/setup.md#verify-team-write-access) if needed. Even if Dot can save solo work, verify that the recorder can write and another member can reopen those entries in the private workspace.

Only if you accept the proposal, adapt and send this message.

```text
I approve the proposed setup and authorize actual delegation and teamwork for this fictional task only.
Save the work history and deliverables in this private workspace.
If the recorder’s write access is unverified, first test creating, appending to and reopening a separate fictional record.
Compare three ways to run a book club for 16 people with a total budget of 480 yuan per session.
Give me costs, risks and a recommendation for review.
Do not book, send or publish anything. Use only approved channels and quotas. Report any blockers.
```

Check [temporary tasks](en/03-team-tasks/README.md#task-index) or the existing project. Look for a first entry saved and checked before research, assignments, trade-offs, a complete draft and both checkpoints. In a fresh chat ask “Where did we leave the club plan? Show me the latest draft and open decisions. Read only.”

For routine use after the trial, ask Dot to list the account’s delegation permissions, writable locations, audience, usage limits and whether scheduled checks are allowed. Confirm the scope before saving it. A trial grants no standing permission.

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
- [Everyday requests](en/01-guide/workflow.md) · [Account labels](en/01-guide/accounts.md) · [Standing rules](en/01-guide/rules.md) · [Models and usage limits](en/01-guide/rules.md#models-and-usage-limits)
- [Create a project](en/01-guide/projects.md) · [Project home page](en/70-templates/project.md) · [Round and checkpoints](en/70-templates/round.md)
- [Safe saves and conflicts](en/01-guide/saving.md) · [Handoffs and verification](en/01-guide/handoffs.md) · [Maintenance log](en/01-guide/maintenance.md)
- [Additional handoff tests](en/01-guide/handoffs.md#additional-checks) · [Recorder handoff](en/01-guide/recorder.md#recorder-checkpoint)

This framework does not grant permissions, start background monitoring, sync every conversation or guarantee execution. A successor can recover only what was saved and remains accessible. Check uncertain external actions before retrying.

## Updating a private copy

**[v1.3.0](https://github.com/Jay-oldwang/dot-framework/releases/tag/v1.3.0) updates delegation and handoffs.** From v1.2.2, merge the agent entry point, role guides, temporary task guide and round template in the language directory you use. Add the [blank account table](en/01-guide/accounts.md#account-specific-settings) to your existing page and keep your preferences. Ask Dot to preview changes to [custom instructions](en/custom-instructions.md), then merge only what you approve. Try a team assignment and reopen one original draft. The checker is unchanged in this release.

The [v1.2.2 release](https://github.com/Jay-oldwang/dot-framework/releases/tag/v1.2.2) flags conflicting historical status, missing subproject links and stale task indexes. It also distinguishes active IDs from continuation notes. See the [fourth field report](case-studies/current-round.en.md).

To upgrade from v1.2.1 or earlier, update `tools/` and merge the bilingual templates and guides as needed. **Verify the active ID and add it to the [project home](en/70-templates/project.md#current-work). Preserve the original logs.** If an old checkpoint still says “active”, follow the [health check guide](tools/README.en.md#check-the-active-round) to verify and label the snapshot.

Record the current private revision and merge only the rule and blank template changes you want. Keep your logs, deliverables, preferences, projects and custom instructions. Never overwrite your entire copy or submit private edits upstream. Reopen an old draft through its original entry point and verify that restrictions still apply.

## License

Dot Framework is an independent community project. Its original documentation, instructions, blank templates and check scripts use [CC BY 4.0](LICENSE). Work you add remains subject to its owners’ rights.
