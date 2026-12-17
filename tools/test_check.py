# SPDX-License-Identifier: CC-BY-4.0
"""Black-box tests for check.py using synthetic workspaces."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).with_name("check.py").resolve()
ZH_LOG = "03-临时团队工作/T001-sample/工作记录.md"
EN_LOG = "en/03-team-tasks/T001-sample/work-log.md"
ZH_CHECKPOINTS = "## 项目停点\n\n- 等待审阅。\n\n## 记录员停点\n\n- 已重新打开稿件。\n"
EN_CHECKPOINTS = (
    "## Project checkpoint\n\n- Awaiting review.\n\n"
    "## Recorder checkpoint\n\n- Reopened the draft.\n"
)


class CheckerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "workspace"
        self.root.mkdir()

    def write(self, relative, contents):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(contents, bytes):
            path.write_bytes(contents)
        else:
            path.write_text(contents, encoding="utf-8")

    def snapshot(self):
        return {
            path.relative_to(self.root): (
                (path.read_bytes(), path.stat().st_mtime_ns) if path.is_file() else None
            )
            for path in self.root.rglob("*")
        }

    def check(self, scope, status, *codes, lang=None, root=None):
        command = [
            sys.executable, "-IB", "-X", "utf8", str(CHECKER), "--root", str(root or self.root),
            "--scope", scope,
        ]
        if lang is not None:
            command.extend(("--lang", lang))
        environment = dict(os.environ, PYTHONIOENCODING="utf-8")
        result = subprocess.run(
            command, capture_output=True, encoding="utf-8", env=environment, timeout=15
        )
        output = result.stdout + result.stderr
        self.assertNotIn("Traceback (most recent call last)", output)
        self.assertEqual(result.returncode, status, output)
        for code in codes:
            self.assertIn(code, output)
        if status == 1:
            self.assertIn(scope.replace("\\", "/"), output.replace("\\", "/"))

    def test_valid_bilingual_checkpoints_and_read_only_scan(self):
        for log, headings, lang in (
            (ZH_LOG, ZH_CHECKPOINTS, None),
            (EN_LOG, EN_CHECKPOINTS, "en"),
        ):
            with self.subTest(log=log):
                artifact = Path(log).parent / "deliverables/draft.md"
                self.write(artifact, "# Final draft\n\nReview copy.\n")
                self.write(log, headings + "\n[Draft](deliverables/draft.md#final-draft)\n")
                before = self.snapshot()
                self.check(log, 0, lang=lang)
                self.assertEqual(self.snapshot(), before)

    def test_empty_recorder_checkpoint(self):
        self.write(EN_LOG, EN_CHECKPOINTS.replace("- Reopened the draft.\n", ""))
        self.check(EN_LOG, 1, "CHECKPOINT", lang="en")

    def test_missing_and_empty_deliverables(self):
        self.write("notes.md", "[Draft](draft.md)\n\n[Attachment](attachment.bin)\n")
        self.write("attachment.bin", b"")
        self.check("notes.md", 1, "BROKEN_LINK", "EMPTY_FILE")
        self.write("draft.md", "# Draft\n")
        self.write("attachment.bin", b"\x00\x01")
        self.check("notes.md", 0)

    def test_anchor_is_checked_but_external_links_and_code_are_ignored(self):
        self.write("target.md", "# Known heading\n")
        contents = (
            "[External](https://example.invalid/no-page#anchor)\n"
            "`[Inline example](missing-inline.md)`\n"
            "\n```markdown\n[Fenced example](missing-fenced.md)\n```\n"
        )
        self.write("notes.md", contents + "\n[Heading](target.md#unknown)\n")
        self.check("notes.md", 1, "MISSING_ANCHOR")
        self.write("notes.md", contents + "\n[Heading](target.md#known-heading)\n")
        self.check("notes.md", 0)

    def test_invalid_scope_and_root(self):
        self.check(".", 2)
        self.write("notes.md", "# Notes\n")
        outside = self.root.parent / "outside.md"
        outside.write_text("# Outside\n", encoding="utf-8")
        self.check("../outside.md", 2)
        self.check("notes.md", 2, root=self.root / "missing")

    def test_project_home_index_and_round_pair(self):
        scope = "05-读书会"
        index = "01-开始这里/项目索引.md"
        home = scope + "/读书会.md"
        self.write(index, "# 项目索引\n")
        self.write(scope + "/笔记.md", "筹备中。")
        self.check(scope, 1, "MISSING_HOME", "NOT_INDEXED")
        self.write(index, "[读书会](../05-读书会/读书会.md)")
        self.write(home, "## 当前工作\n尚未开工。")
        self.check(scope, 0)
        self.write(scope + "/轮次/R001-选书.md", ZH_CHECKPOINTS)
        self.write(scope + "/轮次/说明.md", "说明")
        first = "[当前](轮次/R001-选书.md#项目停点)"
        self.write(home, first + " [说明](轮次/说明.md)")
        self.check(scope, 1, "NO_ROUND_LINK")
        self.write(home, first + " [归档](轮次/R001-选书.md#记录员停点)")
        self.check(scope, 0)

    def test_team_index_and_log(self):
        scope = "en/03-team-tasks/T001-sample"
        index = "en/03-team-tasks/README.md"
        self.write(index, "# Index")
        self.write(scope + "/notes.md", "Notes")
        self.check(scope, 1, "NOT_INDEXED", "MISSING_LOG", lang="en")
        self.write(index, "[Task](T001-sample/work-log.md)")
        self.write(EN_LOG, EN_CHECKPOINTS)
        self.check(scope, 0, lang="en")

    def project(self, english=False):
        if english:
            scope, home = "en/05-books", "en/05-books/books.md"
            self.write("en/01-guide/project-index.md", "[Books](../05-books/books.md)")
            folder, content = "rounds", EN_CHECKPOINTS
        else:
            scope, home = "05-选书", "05-选书/选书.md"
            self.write("01-开始这里/项目索引.md", "[选书](../05-选书/选书.md)")
            folder, content = "轮次", ZH_CHECKPOINTS
        for number in ("R001", "R002"):
            self.write(f"{scope}/{folder}/{number}.md", content)
        return scope, home

    @staticmethod
    def pair(number, english=False):
        if english:
            return (f"[Project](rounds/{number}.md#project-checkpoint) "
                    f"[Recorder](rounds/{number}.md#recorder-checkpoint)")
        return f"[项目](轮次/{number}.md#项目停点) [记录](轮次/{number}.md#记录员停点)"

    def test_previous_round_marked_current(self):
        scope, home = self.project()
        self.write(scope + "/轮次/R001.md", ZH_CHECKPOINTS.replace("等待审阅。", "已结束，已由 R002 接替。"))
        self.write(scope + "/轮次/R002.md", ZH_CHECKPOINTS.replace("等待审阅。", "当前送审轮，等待用户审核。"))
        self.write(home, "## 当前工作\nR001 " + self.pair("R001"))
        self.check(scope, 1, "ROUND_MISMATCH", "R001", "R002")
        self.write(home, "## 当前工作\nR002 " + self.pair("R002"))
        self.check(scope, 0)

    def test_history_does_not_supply_current_links(self):
        scope, home = self.project()
        history = "## 历史与资料\nR001 " + self.pair("R001")
        self.write(home, history)
        self.check(scope, 1, "ROUND_UNCLEAR")
        self.write(home, "## 当前工作\n当前有效轮次 R002，待审。\n" + history)
        self.check(scope, 1, "NO_ROUND_LINK", "R002")
        self.write(home, "## 当前工作\nR002 " + self.pair("R001") + "\n" + history)
        self.check(scope, 1, "ROUND_MISMATCH")

    def test_multiple_active_items_and_larger_history_id(self):
        scope, home = self.project(True)
        self.write(scope + "/rounds/R009.md", EN_CHECKPOINTS)
        current = "## Current work\n- Topic A R001 " + self.pair("R001", True) + "\n- Topic B R002 "
        history = "\n## History and materials\n" + self.pair("R009", True)
        self.write(home, current + "[Project](rounds/R002.md#project-checkpoint)" + history)
        self.check(scope, 1, "NO_ROUND_LINK", "R002", lang="en")
        self.write(home, current + self.pair("R002", True) + history)
        self.check(scope, 0, lang="en")
        self.write(home, current + self.pair("R002", True) + history + "\n[Lost](lost.md)")
        self.check(scope, 1, "BROKEN_LINK", lang="en")

    def test_ambiguous_and_closed_projects(self):
        scope, home = self.project(True)
        self.write(home, "# Books\n" + self.pair("R001", True))
        self.check(scope, 1, "ROUND_UNCLEAR", lang="en")
        self.write(home, "## Current work\nNo active rounds.\n## History\n" + self.pair("R001", True))
        self.check(scope, 0, lang="en")

    def test_english_old_status_and_newer_unrelated_round(self):
        scope, home = self.project(True)
        self.write(scope + "/rounds/R002.md", EN_CHECKPOINTS.replace("Awaiting review.", "Round status: closed"))
        self.write(home, "## Current work\nCurrent round: R002\n" + self.pair("R002", True))
        self.check(scope, 1, "ROUND_MISMATCH", lang="en")
        self.write(home, "## Current work\nCurrent round: R001\n" + self.pair("R001", True))
        self.check(scope, 0, lang="en")

    def test_cannot_combine_two_items_or_historical_anchors(self):
        scope, home = self.project()
        self.write(home, "## 当前工作\nR001 [项目](轮次/R001.md#项目停点)\n"
                         "R002 [记录](轮次/R002.md#记录员停点)\n"
                         "### 历史\n" + self.pair("R001") + "\n" + self.pair("R002"))
        self.check(scope, 1, "NO_ROUND_LINK", "R001", "R002")

    def test_duplicate_round_id_and_wrong_current_target(self):
        scope, home = self.project()
        self.write(scope + "/轮次/R002-另一份.md", ZH_CHECKPOINTS)
        self.write(home, "## 当前工作\n有效轮次 R002 " + self.pair("R002"))
        self.check(scope, 1, "ROUND_UNCLEAR", "R002")

    def test_subproject_checks_its_own_rounds(self):
        scope, home = self.project()
        self.write(home, "## 当前工作\nR001 " + self.pair("R001") + "\n[分组](分组/分组.md)")
        self.write(scope + "/分组/轮次/R001.md", ZH_CHECKPOINTS)
        self.write(scope + "/分组/轮次/R002.md", ZH_CHECKPOINTS)
        self.write(scope + "/分组/分组.md", "## 当前工作\nR002 " + self.pair("R001"))
        self.check(scope, 1, "ROUND_MISMATCH", "分组/分组.md")
        self.write(scope + "/分组/分组.md", "## 当前工作\nR002 " + self.pair("R002"))
        self.check(scope, 0)

    def test_status_in_history_is_not_a_current_declaration(self):
        scope, home = self.project()
        self.write(scope + "/轮次/R002.md", ZH_CHECKPOINTS + "\n## 过程与证据\n当前送审轮，等待审核。")
        self.write(home, "## 当前工作\n选书 · 有效轮次 R001 " + self.pair("R001") +
                   "\n## 历史与资料\n### 当前工作\n旧快照 R002 " + self.pair("R002"))
        self.check(scope, 0)

    def test_conflicting_links_on_separate_lines(self):
        scope, home = self.project(True)
        self.write(home, "## Current work\nCurrent round: R002\n" + self.pair("R002", True) +
                   "\n" + self.pair("R001", True))
        self.check(scope, 1, "ROUND_MISMATCH", "R001", lang="en")

    def test_missing_round_folder_with_explicit_round(self):
        self.write("01-开始这里/项目索引.md", "[选书](../05-选书/选书.md)")
        self.write("05-选书/选书.md", "## 当前工作\n有效轮次 R002，等待送审。")
        self.check("05-选书", 1, "NO_ROUND_LINK", "R002")

    def test_history_cannot_rescue_a_broken_declaration(self):
        scope, home = self.project()
        self.write(home, "## 当前工作\n- 有效轮次 R002 [项目](轮次/R002.md#项目停点)\n"
                         "## 历史与资料\n" + self.pair("R002"))
        self.check(scope, 1, "NO_ROUND_LINK", "R002")

    def test_mismatched_rounds_cannot_cancel_each_other_out(self):
        scope, home = self.project(True)
        start = "## Current work\n### A\nCurrent round: R001\n"
        other = "\n### B\nCurrent round: R002\n"
        self.write(home, start + self.pair("R002", True) + other + self.pair("R001", True))
        self.check(scope, 1, "ROUND_MISMATCH", "R001", "R002", lang="en")
        self.write(home, start + self.pair("R001", True) + other + self.pair("R002", True))
        self.check(scope, 0, lang="en")

    def test_history_snapshot_retains_its_original_wording(self):
        scope, home = self.project()
        self.write(scope + "/轮次/R001.md", ZH_CHECKPOINTS.replace("等待审阅。", "当前送审轮，等待用户审核。"))
        entry = "## 当前工作\nR002 " + self.pair("R002") + "\n## 历史与资料\n"
        self.write(home, entry + "R001 " + self.pair("R001"))
        self.check(scope, 1, "ROUND_UNCLEAR", "R001")
        self.write(home, entry + "历史快照 R001 " + self.pair("R001"))
        self.check(scope, 0)

    def test_history_cannot_hide_an_active_checkpoint(self):
        for en in (False, True):
            scope, home = self.project(en)
            file = scope + ("/rounds/R002.md" if en else "/轮次/R002.md")
            log = (EN_CHECKPOINTS.replace("Awaiting review.", "This round is current.") if en
                   else ZH_CHECKPOINTS.replace("等待审阅。", "当前送审中。"))
            self.write(file, log)
            current = "## Current work\n" if en else "## 当前工作\n"
            archive = "\n## History\n" if en else "\n## 历史\n"
            closed = "No active rounds." if en else "无当前轮次"
            for body in (closed, "R001 " + self.pair("R001", en)):
                self.write(home, current + body + archive + self.pair("R002", en))
                self.check(scope, 1, "ROUND_UNCLEAR", "R002")
                marker = "Archived snapshot " if en else "历史快照 "
                self.write(home, current + body + archive + marker + self.pair("R002", en))
                self.check(scope, 0)

    def test_continuation_notes_do_not_declare_another_round(self):
        for en in (False, True):
            scope, home = self.project(en)
            title = "## Current work\n" if en else "## 当前工作\n"
            field = "Active round R002" if en else "有效轮次 R002"
            note = " (continued from R001)" if en else "（从 R001 接续）"
            for label in (field + note, "R002" + note):
                self.write(home, title + label + " " + self.pair("R002", en))
                self.check(scope, 0)
            self.write(home, title + field + note + " " + self.pair("R001", en))
            self.check(scope, 1, "ROUND_MISMATCH")
            self.write(home, title + field + " / R001 " + self.pair("R002", en))
            self.check(scope, 1, "ROUND_UNCLEAR")
            self.write(home, title + field + (" or " if en else " 或 ") + "R001 " + self.pair("R002", en))
            self.check(scope, 1, "ROUND_UNCLEAR")
            self.write(home, title + note + " " + field + " " + self.pair("R001", en))
            self.check(scope, 1, "ROUND_MISMATCH")

    def test_snapshot_label_only_applies_to_a_single_archived_round(self):
        scope, home = self.project(True)
        self.write(scope + "/rounds/R002.md", EN_CHECKPOINTS.replace("Awaiting review.", "Round status: active"))
        history = "\n## History\nArchived snapshot " + self.pair("R002", True)
        self.write(home, "## Current work\nR002 " + self.pair("R002", True) + history)
        self.check(scope, 1, "ROUND_MISMATCH", "R002")
        self.write(home, "## Current work\nNo active rounds." + history + " " + self.pair("R001", True))
        self.check(scope, 1, "ROUND_UNCLEAR", "R002")

    def test_closed_round_status_in_both_languages(self):
        for en in (False, True):
            scope, home = self.project(en)
            title = "## Current work\n" if en else "## 当前工作\n"
            self.write(home, title + "R001 " + self.pair("R001", en))
            for zh, eng in (("本轮已结束。", "This round has ended."), ("轮次状态：已结束", "Round status: closed")):
                if en:
                    self.write(scope + "/rounds/R001.md", EN_CHECKPOINTS.replace("Awaiting review.", eng))
                else:
                    self.write(scope + "/轮次/R001.md", ZH_CHECKPOINTS.replace("等待审阅。", zh))
                self.check(scope, 1, "ROUND_MISMATCH", "R001")

    def test_parent_must_link_to_the_subproject_home(self):
        for en in (False, True):
            scope, home = self.project(en)
            page = ("## Current work\n" if en else "## 当前工作\n") + "R002 " + self.pair("R002", en)
            self.write(home, page)
            self.write(scope + "/selection/selection.md", "# Selection\n")
            self.check(scope, 1, "NOT_INDEXED", "selection")
            self.write(home, page + "\n[Selection](selection/selection.md)")
            self.check(scope, 0)
            self.check(scope + "/selection", 0)

    def test_task_index_follows_the_active_log_in_both_languages(self):
        for log, text, folder, closed, active in (
            (ZH_LOG, ZH_CHECKPOINTS, "轮次", "轮次状态：已结束", "轮次状态：当前"),
            (EN_LOG, EN_CHECKPOINTS, "rounds", "Round status: closed", "Round status: active"),
        ):
            task = Path(log).parent
            index = task.parent / "README.md"
            old = f"[T001]({task.name}/{Path(log).name})"
            new = f"[T001]({task.name}/{folder}/R002.md)"
            self.write(log, text.replace("\n\n", "\n" + closed + "\n", 1))
            self.write(task / folder / "R002.md", text.replace("\n\n", "\n" + active + "\n", 1))
            self.write(task / folder / "R009.md", text.replace("\n\n", "\n" + closed + "\n", 1))
            self.write(index, old)
            self.check(task.as_posix(), 1, "ROUND_MISMATCH", "T001")
            self.write(index, old + "\n" + new)
            self.check(task.as_posix(), 1, "ROUND_UNCLEAR")
            self.write(index, new)
            self.check(task.as_posix(), 0)

    def test_ambiguous_temporary_logs_require_review(self):
        self.write(EN_LOG, EN_CHECKPOINTS)
        self.write(Path(EN_LOG).parent / "rounds/R002.md", EN_CHECKPOINTS)
        self.write("en/03-team-tasks/README.md", "[T001](T001-sample/work-log.md)")
        self.check("en/03-team-tasks", 1, "ROUND_UNCLEAR", "T001")

    def test_bad_task_index_or_log_does_not_skip_other_files(self):
        task = Path(EN_LOG).parent
        index = task.parent / "README.md"
        self.write(task / "rounds/R002.md", EN_CHECKPOINTS + "\n[Draft](missing.md)")
        self.write(EN_LOG, b"\xff\xff")
        self.write(index, "[T001](T001-sample/work-log.md)")
        self.check(task.as_posix(), 1, "UNREADABLE", "BROKEN_LINK")
        self.write(EN_LOG, EN_CHECKPOINTS)
        self.write(index, b"\xff\xff")
        self.check(task.as_posix(), 1, "UNREADABLE", "BROKEN_LINK")

    def test_promoted_task_needs_its_own_valid_project_link(self):
        self.write(EN_LOG, EN_CHECKPOINTS)
        index = "en/03-team-tasks/README.md"
        self.write(index, "| T001 | [Books](../05-books/books.md) |")
        self.check("en/03-team-tasks", 1, "MISSING_HOME")
        self.write("en/05-books/books.md", "# Books")
        self.check("en/03-team-tasks", 0)
        self.write(index, "| T002 | [Books](../05-books/books.md) |")
        self.check("en/03-team-tasks", 1, "NOT_INDEXED", "T001")

    def test_unreadable_round_does_not_hide_another_broken_link(self):
        scope, home = self.project()
        self.write(home, "## 当前工作\nR002 " + self.pair("R002"))
        self.write(scope + "/轮次/R001.md", b"\xff\xff")
        self.write(scope + "/轮次/R002.md", ZH_CHECKPOINTS + "\n[稿件](missing.md)")
        self.check(scope, 1, "UNREADABLE", "BROKEN_LINK")

    def test_blank_field_and_copied_instructions(self):
        self.write(ZH_LOG, ZH_CHECKPOINTS + "- **下一步**：待填\n")
        self.check(ZH_LOG, 1, "CHECKPOINT")
        self.write(EN_LOG, EN_CHECKPOINTS + "- Current recorder, writable scope, basis and effective time of handoff.")
        self.check(EN_LOG, 1, "CHECKPOINT", lang="en")

    def test_scoped_scan_and_invalid_encoding(self):
        self.write("notes.md", "[draft](draft%20one.md#draft)")
        self.write("draft one.md", b"\xff\xff")
        self.check("notes.md", 1, "UNREADABLE")
        self.write("draft one.md", "# Draft")
        self.write("elsewhere.md", "[unrelated](missing.md)")
        self.check("notes.md", 0)
        self.check(".", 1, "MISSING_CORE", "BROKEN_LINK")

    def test_directory_anchor_and_wrong_target_type(self):
        self.write("notes.md", "[link](folder/#unknown) [draft](draft.md)")
        self.write("folder/README.md", "# Known")
        self.write("draft.md/other.md", "# Different file")
        self.check("notes.md", 1, "MISSING_ANCHOR", "BROKEN_LINK")

    def test_outside_paths_and_hidden_files(self):
        self.write("notes.md", "[link](%2e%2e/outside.md) [secret](.hidden/file.md)")
        self.check("notes.md", 1, "SKIPPED")
        self.check("archive/../notes.md", 2)

    def test_linked_directory_is_not_followed(self):
        self.write("notes.md", "[link](shortcut/draft.md)")
        outside = self.root.parent / "outside"
        outside.mkdir()
        (outside / "draft.md").write_text("# Outside", encoding="utf-8")
        shortcut = self.root / "shortcut"
        try:
            shortcut.symlink_to(outside, target_is_directory=True)
        except OSError as error:
            if getattr(error, "winerror", None) != 1314:
                self.skipTest("directory links unavailable")
            # Some Windows installations allow junctions but not symbolic links.
            try:
                from _winapi import CreateJunction
            except ImportError:
                self.skipTest("junction creation unavailable")
            CreateJunction(str(outside), str(shortcut))
        self.assertTrue((shortcut / "draft.md").is_file())
        self.check("notes.md", 1, "SKIPPED")
        self.check("shortcut", 2)


if __name__ == "__main__":
    unittest.main()
