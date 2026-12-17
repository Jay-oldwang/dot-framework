# Both links worked. Why did the team open the wrong draft?

[All field reports](../README.en.md#what-we-tested) · [简体中文](current-round.zh-CN.md) · [Previous report · Resuming the recorder](recorder-resumption.en.md)

**The old draft was intact. Both handoff links opened. They led straight to the closed round R001. A new team following those links would miss the draft awaiting review in R002.** A test of the public template exposed a gap in the v1.2.0 health check.

> This account draws on Dot’s report and an independent reproduction by the maintainer. The tasks and files were synthetic. Account details, original conversations, execution logs and private work materials are omitted.

## How Dot found the checker

The maintainer asked Dot to inspect the public release from a first-time user’s perspective. Dot could review and run the project’s own tools in a temporary copy. The request supplied no script name or command.

Dot reported following the overview and agent guide to the instructions, inspecting the checker and its tests, then running the full scan and all 12 bundled tests. The blank template passed with 54 Markdown files and 800 local references. It contained no real team logs, so Dot created a separate two-round example.

## Two working links to an old draft

The project checkpoint for R001 said the round had ended. R002 identified itself as the current review round. With both home page links still pointing to R001, the old checker returned 0. Any one round with both checkpoints linked satisfied the check.

The maintainer recreated the conditions in a separate temporary folder using public code and compared both releases. The numbers below are exit codes.

| Home page and draft | v1.2.0 | v1.2.1 |
| --- | --- | --- |
| The page lists closed R001 as current while R002 explicitly says it is current | 0, missed | 1, conflicting rounds |
| Only the historical links to R001 remain, with no current entry | 0, missed | 1, missing links for R002 |
| The page names R002 but both links point to R001 in the history section | 0, missed | 1, missing links for R002 |
| The page and both links agree on R002 and the draft opens | 0 | 0 |
| The links to R002 are correct but the linked review draft has been removed | 1, broken link | 1, broken link |

## How to avoid the wrong draft

Under “Current work” on the project home page, name the active round for each item. Link both the project and recorder checkpoints to that round. Keep older links under history. Version 1.2.1 compares those entries with explicit status cues in the checkpoints. Two items can run in parallel, so the highest number may belong to a different task.

**At handoff, open both checkpoints from the home page, then open the actual review copy.** Check its version, the latest decision and any restrictions. Resolve conflicting records before resuming.

## What the test established

The independent run reproduced the bug and verified the fix. Details of tool selection come from Dot’s report. Its internal execution logs were not independently audited. The user explicitly requested a check. Whether Dot triggers one during routine work without prompting remains unverified.

[Run the health check](../tools/README.en.md) · [Project home template](../en/70-templates/project.md#current-work)
