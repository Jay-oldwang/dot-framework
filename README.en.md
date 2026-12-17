# Dot Framework

**English** · [简体中文](README.md)　|　[Get started](#get-started) · [Try a handoff](#try-saving-and-resuming-a-draft) · [Role guides](#role-guides)

**“Can you open the draft we worked on last week and shorten the first paragraph?”**

Dot Framework gives ChatGPT Dot and its team a place to find that draft, see why it changed and check what still needs your approval. It’s a set of Markdown instructions, logs and templates for a private GitHub repository. There’s no code to install or server to run.

Dot handles routine requests. For specialist work, a lead directs research and reviews the result. One recorder keeps the decisions, work history and versions together so a new team can pick up the task. You can start with Dot alone.

## Get started

1. **Make a private copy.** Open the [public template](https://github.com/Jay-oldwang/dot-framework), select **Use this template → Create a new repository**, choose **Private** and create the repository. Reuse an existing private copy if you have one. Keep real work, screenshots, customer data and credentials out of the public template and its issues. [GitHub instructions](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)
2. **Connect GitHub.** In ChatGPT, open **Settings → Plugins → GitHub** if available and limit access to your copy where possible. The [standard GitHub connection](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) supports reading. To save automatically, Dot needs a separately authorized way to write and reopen files. You can also [save manually](#if-you-only-have-read-access).
3. **Send this to Dot.** Replace the placeholder with your private repository URL. Send only this block for the first check.

```text
My private workspace is [private GitHub repository URL].
Reply in English. Check the owner and private visibility first. Use en/ for a new workspace.
Read en/AGENTS.md, en/01-guide/setup.md, en/01-guide/rules.md
and en/custom-instructions.md. Follow the first connection guide.
Report the repository, branch and revision you read, what worked and what is unverified.
Recommend a minimal setup for solo work. We can choose team settings later.
Keep my existing instructions intact. Preview changes and list the decisions I need to make.
Wait for approval. For now, do not write files, change settings, delegate or start work.
```

**What should happen next?** Dot should tell you what it opened and which steps still need permission. Check the repository and revision. Choose an account label, what may be recorded and who may see it. You can approve just the fictional test below. If you want ongoing use, review the [custom instructions](en/custom-instructions.md), approve only the additions you want and ask Dot to reopen and verify them. If Dot cannot save settings, review and paste the approved text yourself where supported. Check each new account separately.

**Choose one place to keep records.** For a new English workspace use [en/](en/AGENTS.md) for rules, logs, templates and project folders. The Chinese edition starts at the repository root. Keep all accounts on the same set of records. If you already have work in one edition, continue there and ask for replies in your preferred language. Changing languages never requires a second log or a migration.

## Try saving and resuming a draft

Use a fictional invitation so you can verify saving without sharing private material. This grants permission for one test only.

```text
Draft a book club invitation for 12 people this Saturday at 3 pm. The venue is undecided.
Work on your own. For this test only, save the work notes and full draft
in the private workspace we just confirmed. Reopen the draft from the work log
and give me a link to the saved version. Do not delegate or send the invitation.
If you cannot save it, tell me. Do not switch accounts or services.
```

Open the link and check the draft. In a fresh conversation with the same Dot, ask the following without pasting the previous chat.

```text
Where did we leave the book club invitation? Find the saved draft,
link to it and tell me what is still undecided. Read only. Do not edit or send it.
```

**Check the result.** The link should open the same text with the right time and headcount. Dot should flag the missing venue. Recalling details alone cannot prove retrieval. If you had to supply the repository URL again, you verified retrieval with a hint. Test team assignments and cross-account handoffs separately.

### If you only have read access

Ask Dot for a single Markdown entry with the date, time zone, request, decisions, full fictional draft and open question. Append it under **Log Entries** in your private copy of [the solo work log](en/02-desk/work-log.md#log-entries) and commit the edit. Then try the retrieval question above. This tests reading a saved draft. Automatic saving remains unverified.

| What happened | What to check |
| --- | --- |
| Dot cannot see the private repository | Check the linked GitHub account and selected repositories. Keep it private. Never paste a token into chat. |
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

For a team trial, first agree on the native channel, model, reasoning level, usage limits and sharing scope. Verify that both roles can receive reports and the recorder can write. Try the comparison request above with fictional details. Open the resulting task record. You should find the first entry verified before substantive research, the decisions, a complete draft and two checkpoints. Later ask “Where did we leave the club plan? Just show me the latest draft and the decision you need.” Compare it with the saved version.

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

## License

Dot Framework is an independent community project. Its original documentation, instructions and blank templates use [CC BY 4.0](LICENSE). Work you add remains subject to its owners’ rights.
