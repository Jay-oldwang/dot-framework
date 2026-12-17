# Dot Workspace · A shared work log for Dot

[简体中文](README.md) · English

**Pick up where you left off, even in a new conversation.** Dot can use a private GitHub repository to find the original draft, the reasons behind changes, outstanding decisions and the next step. A replacement team with access can work from the same record.

Dot handles everyday tasks directly. For specialist work, a lead directs the team and reviews the result. One recorder keeps the work log and preserves each version. You can start with Dot alone.

## Get started

1. Select **Use this template → Create a new repository** and choose **Private**. Reuse your existing private copy if you have one.
2. Check **Settings → Plugins → GitHub** in ChatGPT. Limit access to your workspace where possible. Reading files is sufficient for lookups. Archiving requires a separate check that Dot has an approved way to write.
3. Replace the bracketed placeholder with your private repository URL and send the following prompt to Dot.

```text
My private workspace is [private GitHub repository URL].
Reply in English. Start with a read-only check of the repository owner and visibility.
Read AGENTS.md, 01-开始这里/Dot接入与派工.md, 01-开始这里/长期规则.md
and Dot长期指令.md. Follow the first-time setup instructions.
Tell me what you could read and which capabilities are still unverified.
Recommend a minimal setup for solo work. We can choose team settings later.
Preserve my existing instructions. Preview any proposed additions in English
and list the decisions I need to make in one reply.
Wait for approval. Do not write files, change settings, delegate or start work yet.
```

Dot should identify the repository, the version it read and any gaps. Approve only the steps you want. If you approve a change to your custom instructions, ask Dot to read them back after saving. Each new account needs its own access check.

## Try saving and resuming a draft

Once Dot confirms the private workspace, try a fictional task.

```text
Draft a book club invitation for 12 people this Saturday at 3 pm. The venue is undecided.
Work on your own. For this test only, save the work notes and full draft
in the private workspace we just confirmed. Reopen the draft from the work log
and give me a link to the saved version. Do not delegate or send the invitation.
If you cannot save it, tell me. Do not switch accounts or services.
```

Check the link. Then start a fresh conversation without pasting the previous chat.

```text
Where did we leave the book club invitation? Find the saved draft,
link to it and tell me what is still undecided. Read only. Do not edit or send it.
```

Open the link and compare the text, time and headcount. Dot should also flag the missing venue. Recalling details alone does not establish that Dot retrieved the draft. If it needs the workspace URL again, you have tested retrieval with a hint. Check team delegation and handoff to another account separately.

## Working with a team

Once you authorize collaboration and archiving, ask naturally. For example, try “Compare three ways to run our book club, including costs and risks. Give me a draft for review only.” For work requiring specialist judgment, the lead can assign temporary helpers. The recorder keeps drafts, decisions and outstanding questions together, even before you create a formal project. A request to pause an action stays in effect until you lift it.

## What if access is limited?

- **Repository missing** — Check the connected GitHub account and which repositories it can access. Keep the workspace private. Never paste tokens into chat.
- **Read access only** — Look up previous work. Keep your own copy of new drafts until Dot can save and reopen them.
- **Team tools unavailable** — Continue eligible solo tasks. Verify delegation, the recorder’s write access, model settings and usage limits before relying on a team.

## Find your work

The working rules are maintained in Chinese. Ask Dot to explain them and draft your custom instructions in English. Keep the original file paths so links still work.

- [Solo work log](02-Dot工作台/工作记录.md) · [Saved drafts](02-Dot工作台/工作成果/README.md) · [Follow-ups](02-Dot工作台/Dot工作台.md)
- [Team tasks](03-临时团队工作/README.md) · [Projects](01-开始这里/项目索引.md) · [Handoffs](01-开始这里/接续与验收.md)
- [Setup](01-开始这里/Dot接入与派工.md) · [Workspace rules](01-开始这里/长期规则.md) · [Custom instructions](Dot长期指令.md)

Only share material approved for the people and services with access. Keep real work, screenshots and customer data out of the public template and its issues.

Original documentation, instructions and blank templates use [CC BY 4.0](LICENSE). Your own work remains subject to its owners’ rights.
