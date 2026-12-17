# Workspace health check

[简体中文](README.md) · **English** · [Back to the overview](../README.en.md#workspace-health-check)

Check whether the next person can follow the index to the records, checkpoints and linked deliverables. The checker reads local files and prints results to the terminal. It needs no account, token or third-party Python package. It makes no network requests, writes no reports and applies no fixes.

## Ask Dot to check

```text
Check whether this project is ready for handoff. Make no changes. Tell me which revision you checked, what needs attention and what to verify next.
```

- **On first connection or on request**, Dot verifies identity, revision and scope. Run a full scan only when authorized to read the whole workspace. Routine questions need no repeated scan.
- **At a team handoff**, the lead asks the recorder to check the task folder. **Before important deliveries**, the recorder checks the current round and reopens the originals through the normal entry point. The lead still reviews the actual contents and version.
- **With cloud read access alone, no trusted way to run the script or an outdated copy**, follow the [handoff guide](../en/01-guide/handoffs.md) to check the index, latest decisions, both checkpoints and originals manually. Report how you checked, the revision and any gaps. Never claim the script ran if you checked manually.

## Run it yourself

Use Python 3.9 or later from the repository root. Substitute `python3` or `py` for `python` if needed. Run only a trusted copy of the script.

```bash
python -IB tools/check.py --lang en
```

To check one item, replace these sample paths with real ones. A fresh template has no such projects yet.

```bash
python -IB tools/check.py --lang en --scope "en/05-book-club"
python -IB tools/check.py --lang en --scope "en/03-team-tasks/T001-book-club/work-log.md"
```

By default, the checker covers both language trees in the workspace containing the script. `--lang en` only changes the report language. Add `--root "path/to/copy"` to check another copy using a trusted script. The `--scope` argument takes a directory or Markdown file relative to that root. Scanning a project folder checks its index entry. Scanning one file checks the file and its direct references only, skipping index membership. **Indexes and link targets may be outside the selected folder but inside the workspace.** You need permission to read them. If permissions are narrower, check only the permitted items manually.

## Read the results

For example, `[BROKEN_LINK] en/05-book-club/book-club.md:12  Local target missing  en/05-book-club/deliverables/plan.md` points to line 12 of the project home page. Check whether the file was renamed, has yet to sync or is actually missing. Locate the matching original and get permission before fixing the link. Never create an empty file to silence the warning.

| Finding | What to check |
| --- | --- |
| `MISSING_CORE`, `MISSING_HOME`, `MISSING_LOG` | Look for required template files, numbered project home pages and temporary team logs. Removing a language tree can trigger findings. |
| `NOT_INDEXED`, `NO_ROUND_LINK` | Open the item from the index. Once rounds exist, link both the project and recorder checkpoints of the same round directly from the home page. Before that, verify the handoff notes manually. |
| `CHECKPOINT` | Inspect both checkpoints in a standard team log. The checker detects missing headings, empty sections, some unfilled fields and some unchanged template instructions. |
| `BROKEN_LINK`, `MISSING_ANCHOR` | Check local file paths and heading names. |
| `EMPTY_FILE`, `UNREADABLE`, `SKIPPED` | Check file contents, UTF-8 encoding and read permissions. Look for paths outside the workspace, symbolic links or directory junctions. |

Exit code `0` means no findings in the checked scope, `1` means findings need review, and `2` means invalid arguments or scope, or no Markdown to check. Reports can contain private filenames. Redact them before sharing.

## Limits

The checker recognizes top-level numbered projects, initial temporary task logs and records such as `rounds/R001-topic.md` in the standard layout. It handles common inline Markdown links, images, headings and some HTML anchors. It ignores external links, hidden directories and fenced code examples. Check custom layouts, complex markup and renamed checkpoints manually. For non-Markdown attachments it only verifies that they open and contain data.

The checker cannot tell whether the remote version is current, the original is correct, a former writer has stopped or permission is valid. It cannot discover deliverables nobody recorded or linked. A clean result does not replace reopening files, reviewing the work or obtaining approval.

Developers can run `python -IB tools/test_check.py -v`. Tests create fictional material in temporary directories. The checker and tests use the [project license](../LICENSE).
