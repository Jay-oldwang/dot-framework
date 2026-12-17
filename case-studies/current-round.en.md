# Both links worked. Why did they point to an old round?

[All field reports](../README.en.md#what-we-tested) · [简体中文](current-round.zh-CN.md) · [Previous report · Resuming the recorder](recorder-resumption.en.md)

**The review draft was in R002, but both handoff links on the home page pointed to the closed round R001.** Both links opened and the v1.2.0 health check passed. Someone following those links could miss the draft awaiting review.

> This account draws on Dot’s report and an independent reproduction by the maintainer. The tasks and files were synthetic. Account details, original conversations, execution logs and private work materials are omitted.

## How Dot found the checker

The maintainer asked Dot to inspect the public release from a first-time user’s perspective. Dot could review and run the project’s own tools in a temporary copy. The request supplied no script name or command.

Dot reported following the overview and agent guide to the instructions, inspecting the checker and its tests, then running the full scan and all 12 bundled tests. The blank template passed with 54 Markdown files and 800 local references. It contained no real team logs, so Dot created a separate two-round example.

## What the first test found

Dot reported saving a fictional review draft only for R002 in the original test. The home page linked to the project and recorder checkpoints in R001. The old checker found both links to the same round and returned 0. The test established where the links led. It did not involve opening an R001 draft or asking a real team to take over and choose a draft.

## Comparing both releases on the same sample

The maintainer used the public code to build a separate sample with a fictional draft for each round. The project checkpoints explicitly marked R001 as closed and R002 as the current review round. Exit code 0 means the check found no issues. Exit code 1 flags something for review.

| Home page and draft | v1.2.0 | v1.2.1 |
| --- | --- | --- |
| The page lists closed R001 as current while R002 explicitly says it is current | 0, missed | 1, conflicting rounds |
| Only the historical links to R001 remain, with no current entry | 0, missed | 1, missing links for R002 |
| The page names R002 but both links point to R001 in the history section | 0, missed | 1, missing links for R002 |
| The page and both links agree on R002 and the draft opens | 0 | 0 |
| The links to R002 are correct but the linked review draft has been removed | 1, broken link | 1, broken link |

In the second row, the checker could name R002 because its checkpoint explicitly marked it as current. If neither the home page nor the checkpoints identify the active round in a recognizable way, the checker can only ask for manual verification.

## How to avoid the wrong draft

Under “Current work” on the project home page, name the active round for each item. Link both the project and recorder checkpoints to that round. Keep older links under history. Version 1.2.1 compares those entries with explicit status cues in the checkpoints. Two items can run in parallel, so the highest number may belong to a different task.

**At handoff, open both checkpoints from the home page, then open the actual review copy.** Check its version, the latest decision and any restrictions. Resolve conflicting records before resuming.

## What the test established

The independent run confirmed that v1.2.1 caught the first three cases in the table. In follow-up tests, Dot found that an archived record still marked as current could pass without warning when the home page said “No active rounds”. Conversely, adding “continued from R001” beside the correct R002 entry could trigger a warning about two active rounds.

The maintainer retested v1.2.2 with Chinese and English samples. A conflict between the home page and a historical checkpoint prompted manual review. Adding “Archived snapshot” beside a verified historical link let the old wording stand. “Active round R002 (continued from R001)” passed with the correct links and triggered a warning when both still pointed to R001.

Details of tool selection come from Dot’s report. Its internal execution logs were not independently audited. The user explicitly requested a check. Whether Dot triggers one during routine work without prompting remains unverified.

[Run the health check](../tools/README.en.md) · [Project home template](../en/70-templates/project.md#current-work)
