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
            sys.executable, "-IB", str(CHECKER), "--root", str(root or self.root),
            "--scope", scope,
        ]
        if lang is not None:
            command.extend(("--lang", lang))
        environment = dict(os.environ, PYTHONIOENCODING="utf-8")
        result = subprocess.run(
            command, capture_output=True, encoding="utf-8", env=environment, timeout=15
        )
        output = result.stdout + result.stderr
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
