# SPDX-License-Identifier: CC-BY-4.0
"""Offline, read-only checks for a Dot Framework workspace (Python 3.9+)."""

import argparse
from functools import lru_cache
from pathlib import Path, PureWindowsPath
import re
import stat
import sys
from urllib.parse import unquote


GUIDES = {
    "01-开始这里": "Dot接入与派工 传话派工与接续SOP 增量写入与维护 工作路线 建项目与写项目SOP 接续与验收 维护记录 记录员工作规则 账号对应 长期规则 项目索引",
    "en/01-guide": "setup delegation saving workflow projects handoffs maintenance recorder accounts rules project-index",
    "70-模板": "执行回报 派工与指挥记录 项目主页",
    "en/70-templates": "report round project",
}
REQUIRED = [
    "README.md", "README.en.md", "AGENTS.md", "Dot长期指令.md", "02-Dot工作台/Dot工作台.md",
    "02-Dot工作台/工作记录.md", "02-Dot工作台/工作成果/README.md",
    "03-临时团队工作/README.md", "en/AGENTS.md", "en/custom-instructions.md",
    "en/02-desk/desk.md", "en/02-desk/work-log.md",
    "en/02-desk/deliverables/README.md", "en/03-team-tasks/README.md",
] + [f"{folder}/{name}.md" for folder, names in GUIDES.items() for name in names.split()]
LAYOUTS = [
    ("", "01-开始这里/项目索引.md", "03-临时团队工作", "工作记录.md", "轮次"),
    ("en", "01-guide/project-index.md", "03-team-tasks", "work-log.md", "rounds"),
]
MESSAGES = {
    "MISSING_CORE": ("缺少核心文件", "Missing core file"),
    "MISSING_HOME": ("缺少项目主页", "Missing project home"),
    "MISSING_LOG": ("缺少团队工作记录", "Missing team log"),
    "NOT_INDEXED": ("索引未链接此事项，请核对", "Check for a missing index entry"),
    "NO_ROUND_LINK": ("主页未同时链接同一轮的两个停点", "Link both checkpoints of the same round from the home page"),
    "ROUND_UNCLEAR": ("无法确定有效轮次，请人工核对", "Verify the active round manually"),
    "ROUND_MISMATCH": ("当前轮次与链接或停点状态不符", "Active round conflicts with links or checkpoint status"),
    "CHECKPOINT": ("交接信息缺失或留空", "Missing or blank handoff information"),
    "BROKEN_LINK": ("找不到本地目标", "Local target missing"),
    "MISSING_ANCHOR": ("未找到对应章节", "Heading not found"),
    "EMPTY_FILE": ("文件为空", "Empty file"),
    "UNREADABLE": ("无法读取或编码有误", "Unreadable file or invalid encoding"),
    "SKIPPED": ("路径越界、特殊文件或链接，未读取", "Unsafe path or special file skipped"),
}
# Inline links and images, including angle brackets, spaces and one nested pair.
LINK = re.compile(r'(?<!\\)\[[^\]\n]*\]\(\s*(<[^>\n]*>|(?:[^()\n]|\([^()\n]*\))*)\)')
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*$")
ROUND_ID = re.compile(r"(?<![a-z0-9])R\d{3,}(?!\d)", re.I)
CURRENT = re.compile(r"^(?:当前工作|当前轮次|有效轮次|current work|active rounds?|current rounds?)$", re.I)
HISTORY = re.compile(r"^(?:历史|往期|归档|history\b|archive[d]?\b|past rounds?\b)", re.I)
SNAPSHOT = re.compile(r"历史快照|归档快照|\b(?:archived|historical) snapshot\b", re.I)
FIELDS = re.compile(
    r"^(进度(?:与判断)?|当前进度|下一步|记录位置|保存位置|最后回读|已保存到|"
    r"progress|next steps?|last saved|last verified|saved at)\s*[：:]\s*(.*)$", re.I
)


def regular(path):
    """Inspect each existing component before walking through it, including on Windows."""
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
        raise ValueError
    if stat.S_ISDIR(info.st_mode):
        return "dir"
    if stat.S_ISREG(info.st_mode):
        return "file"
    raise ValueError


def local(root, parent, value, *, probe=True):
    """Resolve repository paths without following symlinks, junctions or drive paths."""
    value = value.replace("\\", "/")
    if value.startswith("//") or ":" in value or any(ord(ch) < 32 for ch in value):
        raise ValueError
    path = root if value.startswith("/") else parent
    for part in value.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if path == root:
                raise ValueError
            path = path.parent
            continue
        if (part.startswith(".") or part.endswith((" ", ".")) or
                re.match(r"^(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)", part, re.I)):
            raise ValueError
        path /= part
        if not probe:
            continue
        try:
            regular(path)
        except (FileNotFoundError, NotADirectoryError):
            pass  # The caller reports missing paths separately.
    return path


def visible(text):
    """Keep line numbers while excluding fenced examples and HTML comments."""
    fence = ""
    comment = False
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        if fence:
            if re.fullmatch(re.escape(fence[0]) + "{%d,}" % len(fence) + r"\s*", stripped):
                fence = ""
            continue
        start = re.match(r"^(\x60{3,}|~{3,})", stripped)
        if start and not comment:
            fence = start[1]
            continue
        if comment:
            if "-->" not in line:
                continue
            line = line.split("-->", 1)[1]
            comment = False
        line = re.sub(r"<!--.*?-->", "", line)
        if "<!--" in line:
            line, comment = line.split("<!--", 1)[0], True
        yield number, line


def links(lines):
    for number, line in lines:
        line = re.sub(r"(\x60+).*?\1", "", line)
        for match in LINK.finditer(line):
            value = re.sub(r"""\s+["'].*?["']$""", "", match[1].strip()).strip("<>")
            if value.startswith("//") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", value):
                continue
            path, _, anchor = value.partition("#")
            yield number, unquote(path.partition("?")[0]), unquote(anchor)


def headings(lines):
    found = set()
    for _, line in lines:
        found.update(re.findall(r"""<a\s+(?:id|name)=["']([^"']+)["']""", line, re.I))
        match = HEADING.match(line)
        if match:
            title = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", match[2])
            base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            slug, i = base, 0
            while slug in found:
                i += 1
                slug = f"{base}-{i}"
            found.add(slug)
    return found


def blank(text):
    return text.strip(" \t-*+_>#.。…\x60[]【】").lower() in ("", "todo", "tbd", "待填", "待填写")


def checkpoint_names(english):
    return ("Project checkpoint", "Recorder checkpoint") if english else ("项目停点", "记录员停点")


def round_rows(lines, single):
    """Separate current entries from history. Accept unsectioned single-round pages."""
    section = 0
    history = 0
    structured = any(re.match(r"^ {0,3}#{2,6}\s+", s) for _, s in lines)
    for number, line in lines:
        heading = HEADING.match(line)
        if heading:
            level, title = len(heading[1]), heading[2].strip(" *")
            if level <= history:
                history = 0
            if level <= section:
                section = 0
            if not history and HISTORY.match(title):
                history = level
            if not history and CURRENT.match(title):
                section = level
        if history or HISTORY.match(line.lstrip(" -*|_")):
            yield number, line, True
            continue
        if section or (single and not structured) or re.search(
            r"^(?:(?:当前(?:有效)?|有效)轮次|(?:active|current) round\b)", line.lstrip(" -*|_"), re.I
        ):
            yield number, line, False


def row_label(line):
    """Read visible labels without treating IDs in file paths as declarations."""
    return LINK.sub(lambda m: m[0].split("](", 1)[0][1:], line).strip(" -*_\t")


def declared_rounds(label):
    """Only the round field is authoritative. Keep bare IDs on older home pages."""
    label = label.replace("*", "").replace("\x60", "")
    fields = re.findall(r"(?:当前(?:有效)?轮次|有效轮次|(?:active|current) round)\s*[：:]?\s*"
                        r"(R\d{3,}(?:\s*(?:[/、,，&或和及]|\bor\b|\band\b)\s*R\d{3,})*)", label, re.I)
    if fields:
        label = " ".join(fields)
    else:
        label = re.sub(r"(?:从|接续自|\b(?:continued|resumed) from\b)\s*R\d{3,}", " ", label, flags=re.I)
        label = re.split(r"备注[：:]|\bnotes?:", label, maxsplit=1, flags=re.I)[0]
    return {rid.upper() for rid in ROUND_ID.findall(label)}


def round_states(lines, english):
    """Read explicit status cues only in the project checkpoint, never the process history."""
    level = 0
    states = set()
    for _, line in lines:
        h = HEADING.match(line)
        if h:
            if level and len(h[1]) <= level:
                break
            if h[2].strip(" *").casefold() == checkpoint_names(english)[0].casefold():
                level = len(h[1])
        elif level:
            value = re.sub(r"^(?:轮次状态|本轮状态|状态|round status|status)\s*[：:]\s*", "",
                           line.lower().replace("*", "").replace("\x60", "").strip(" -+\t"))
            value = re.sub(r"^r\d{3,}\s*[：:·-]?\s*", "", value)
            if re.match(r"^(?:本轮)?(?:已结束|已结案|已完结|已归档|已被替代|已由\s*r\d+\s*接替)|"
                        r"^(?:this round (?:is|has) )?(?:closed|archived|superseded|ended)\b", value):
                states.add("closed")
            if re.match(r"^当前(?:送审|有效轮次|轮次|[。 ，,]|$)|"
                        r"^(?:this round is )?(?:active|current)(?: round)?(?:[.,]|$)", value):
                states.add("active")
    return states


def checkpoints(lines, english):
    for name in checkpoint_names(english):
        number, level, body = 0, 0, []
        for i, line in lines:
            h = HEADING.match(line)
            if h:
                if level and len(h[1]) <= level:
                    break
                if not level and h[2].strip(" *").casefold() == name.casefold():
                    number, level = i, len(h[1])
            elif level:
                body.append(line.strip())
                field = FIELDS.fullmatch(line.strip(" -+*\t").replace("**", ""))
                if field and blank(field[2]):
                    yield i, name + " / " + field[1]
        if not any(not blank(s) for s in body) or any(s.startswith((
            "- **进度与判断**　做到了哪里", "- 现任、可写范围、交割依据与生效时间",
            "- **Progress and assessment.** What has been done",
            "- Current recorder, writable scope, basis and effective time of handoff",
        )) for s in body):
            yield number, name


class Check:
    def __init__(self, root, scope, lang):
        self.root, self.scope, self.en = root, scope, lang == "en"
        self.issues = set()
        self.pages = self.targets = self.records = 0

    def report(self, code, path, line=0, detail=""):
        source = path.relative_to(self.root).as_posix()
        if line:
            source += f":{line}"
        self.issues.add(f"[{code}] {source}  {MESSAGES[code][self.en]} {detail}".rstrip())

    @lru_cache(maxsize=128)
    def read(self, path):
        """Return visible Markdown lines, or check that a linked binary can be opened."""
        if regular(path) != "file":
            raise ValueError
        if path.suffix.lower() == ".md":
            text = path.read_text(encoding="utf-8-sig")
            return list(visible(text)) if text.strip() else None
        with path.open("rb") as stream:
            return [] if stream.read(1) else None

    def inspect(self, file):
        self.pages += 1
        try:
            lines = self.read(file)
        except (OSError, UnicodeError, ValueError):
            self.report("UNREADABLE", file)
            return
        if lines is None:
            self.report("EMPTY_FILE", file)
            return
        parent = file.parent
        for prefix, _, tasks, log, rounds in LAYOUTS:
            team = self.root / prefix / tasks
            if (parent.name == rounds and re.match(r"R\d{3}", file.name, re.I)) or (
                parent.parent == team and re.match(r"T\d{3}", parent.name) and file.name == log
            ):
                self.records += 1
                for number, name in checkpoints(lines, bool(prefix)):
                    self.report("CHECKPOINT", file, number, name)
        for number, dest, anchor in links(lines):
            self.targets += 1
            try:
                target = local(self.root, parent, dest) if dest else file
                label = target.relative_to(self.root).as_posix()
                if regular(target) == "dir":
                    if target.suffix.lower() == ".md":
                        self.report("BROKEN_LINK", file, number, label)
                        continue
                    if not anchor:
                        continue
                    target /= "README.md"
                content = self.read(target)
                if content is None:
                    self.report("EMPTY_FILE", file, number, label)
                elif anchor and target.suffix.lower() == ".md" and anchor not in headings(content):
                    self.report("MISSING_ANCHOR", file, number, label)
            except (FileNotFoundError, NotADirectoryError):
                self.report("BROKEN_LINK", file, number, label)
            except (OSError, UnicodeError):
                self.report("UNREADABLE", file, number)
            except ValueError:
                self.report("SKIPPED", file, number)

    def require(self, file, code):
        try:
            safe = local(self.root, self.root, file.relative_to(self.root).as_posix())
            if regular(safe) != "file":
                self.report(code, file)
                return False
            return True
        except (FileNotFoundError, NotADirectoryError):
            self.report(code, file)
        except (OSError, ValueError):
            self.report("SKIPPED", file)
        return False

    def indexed(self, index, folder, home):
        # The index is read for membership only. Do not inspect unrelated projects.
        if not self.require(index, "MISSING_CORE"):
            return
        try:
            if any(self.reference(index, dest) == home for _, dest, _ in links(self.read(index) or [])):
                return
        except (OSError, ValueError):
            self.report("UNREADABLE", index)
            return
        self.report("NOT_INDEXED", folder, detail=index.relative_to(self.root).as_posix())

    def reference(self, source, dest):
        try:
            return local(self.root, source.parent, dest, probe=False)
        except (ValueError, OSError):
            return None

    def round_files(self, records):
        try:
            if regular(records) != "dir":
                self.report("UNREADABLE", records)
                return {}
            entries = list(records.iterdir())
        except FileNotFoundError:
            entries = []  # A project may exist before its first round.
        rounds = {}
        for path in entries:
            match = ROUND_ID.match(path.name)
            if match and path.suffix.lower() == ".md" and regular(path) == "file":
                rounds.setdefault(match[0].upper(), []).append(path)
        return rounds

    def check_task(self, folder, log, records, english):
        """The task index must lead to the current log or the promoted project."""
        index = folder.parent / "README.md"
        first = self.require(log, "MISSING_LOG")
        if not self.require(index, "MISSING_CORE"):
            return
        rounds = self.round_files(records)
        if first:
            rounds.setdefault("R001", []).append(log)
        files = {p for paths in rounds.values() for p in paths}
        task = re.match(r"T\d+", folder.name)[0]
        targets = set()
        try:
            rows = self.read(index) or []
        except (OSError, ValueError):
            self.report("UNREADABLE", index)
            return
        for number, row in rows:
            ids = re.findall(r"(?<![A-Za-z0-9])T\d{3,}(?!\d)", row_label(row))
            if ids and task not in ids:
                continue
            for _, dest, _ in links([(number, row)]):
                path = self.reference(index, dest)
                if path in files:
                    targets.add(path)
                elif (path and task in ids and path.parent.parent == folder.parent.parent
                      and re.match(r"\d\d-.+", path.parent.name)
                      and path.name == path.parent.name[3:] + ".md"
                      and self.require(path, "MISSING_HOME")):
                    targets.add(path)
        if not targets:
            self.report("NOT_INDEXED", folder, detail=index.relative_to(self.root).as_posix())
            return
        if len(targets) > 1 or any(len(paths) > 1 for paths in rounds.values()):
            self.report("ROUND_UNCLEAR", folder, detail=task)
            return
        if not targets <= files or len(files) < 2:
            return  # A verified project link or a task still on its first log.
        states = {}
        for path in files:
            try:
                states[path] = round_states(self.read(path) or [], english)
            except (OSError, ValueError):
                self.report("UNREADABLE", path)
                return
        active = {p for p, state in states.items() if "active" in state}
        open_logs = {p for p, state in states.items() if "closed" not in state}
        if active and (active != targets or not active <= open_logs):
            self.report("ROUND_MISMATCH", folder, detail=task)
        elif not active and open_logs and open_logs != targets:
            self.report("ROUND_UNCLEAR", folder, detail=task)

    def check_rounds(self, home, records, english):
        rounds = self.round_files(records)
        rows = round_rows(self.read(home) or [], sum(map(len, rounds.values())) == 1)
        wanted = {name.lower().replace(" ", "-") for name in checkpoint_names(english)}
        declared, targets = {}, {}
        historical, snapshots, item = set(), set(), set()
        inactive = False
        for number, line, history in rows:
            label = row_label(line)
            if history:
                row_files = set()
                for _, dest, _ in links([(number, line)]):
                    path = self.reference(home, dest)
                    if path and path.parent == records and ROUND_ID.match(path.name):
                        row_files.add(path)
                historical.update(row_files)
                if len(row_files) == 1 and SNAPSHOT.search(label):
                    snapshots.update(row_files)
                item = set()
                continue
            if re.match(r"^(?:无当前轮次|暂无有效轮次|项目已结案|no active rounds?\b|project closed\b)", label, re.I):
                inactive = True
            ids = declared_rounds(label)
            if HEADING.match(line) or ids:
                item = ids
            if len(ids) > 1:
                self.report("ROUND_UNCLEAR", home, number, " / ".join(sorted(ids)))
            for rid in ids:
                declared.setdefault(rid, number)
            for _, dest, anchor in links([(number, line)]):
                path = self.reference(home, dest)
                if not path or path.parent != records or anchor not in wanted:
                    continue
                match = ROUND_ID.match(path.name)
                if not match:
                    continue
                rid = match[0].upper()
                if item and rid not in item:
                    self.report("ROUND_MISMATCH", home, number, " / ".join(sorted(item | {rid})))
                targets.setdefault(path, set()).add(anchor)

        linked = {ROUND_ID.match(p.name)[0].upper() for p in targets}
        active = set()
        for rid, paths in rounds.items():
            if len(paths) > 1:
                self.report("ROUND_UNCLEAR", home, detail=rid)
                continue
            try:
                states = round_states(self.read(paths[0]) or [], english)
            except (OSError, UnicodeError):
                self.report("UNREADABLE", paths[0])
                continue
            if paths[0] in snapshots and (rid in declared or rid in linked):
                self.report("ROUND_MISMATCH", home, declared.get(rid, 0), rid)
            if "active" in states:
                if paths[0] not in historical:
                    active.add(rid)
                elif paths[0] not in snapshots and rid not in linked:
                    self.report("ROUND_UNCLEAR", home, detail=rid)
            if "closed" in states and (rid in declared or rid in linked or "active" in states):
                self.report("ROUND_MISMATCH", home, declared.get(rid, 0), rid)
        if not (linked or declared or active) and (inactive or not rounds):
            return
        unexpected = linked.difference(declared)
        if declared and unexpected:
            self.report("ROUND_MISMATCH", home, detail=" / ".join(sorted(unexpected)))
        if inactive or (not declared and not active and (not linked or len(rounds) > 1)):
            self.report("ROUND_UNCLEAR", home)
        for rid in sorted(set(declared) | active | linked):
            if not any(wanted <= targets.get(path, set()) for path in rounds.get(rid, [])):
                self.report("NO_ROUND_LINK", home, declared.get(rid, 0), rid)

    def directory(self, folder):
        for prefix, index, tasks, log, rounds in LAYOUTS:
            base = self.root / prefix
            if folder.parent == base and re.match(r"^\d\d-.+", folder.name):
                if folder.name[:2] in ("01", "02", "03", "70"):
                    continue
                home = folder / (folder.name[3:] + ".md")
                if self.require(home, "MISSING_HOME"):
                    self.check_rounds(home, folder / rounds, bool(prefix))
                self.indexed(base / index, folder, home)
            elif (folder.parent.parent == base and re.match(r"^\d\d-.+", folder.parent.name)
                  and folder.parent.name[:2] not in ("01", "02", "03", "70")
                  and folder.name not in (rounds, "资料", "工作成果", "materials", "deliverables")):
                # A subproject has a same-named home and its own round namespace.
                home = folder / (folder.name + ".md")
                try:
                    if regular(home) == "file":
                        self.indexed(folder.parent / (folder.parent.name[3:] + ".md"), folder, home)
                        self.check_rounds(home, folder / rounds, bool(prefix))
                except FileNotFoundError:
                    pass
            if folder.parent == base / tasks and re.match(r"^T\d{3}", folder.name):
                self.check_task(folder, folder / log, folder / rounds, bool(prefix))

    def run(self):
        print(("Scope: " if self.en else "检查范围　") + self.scope.relative_to(self.root).as_posix())
        if self.scope == self.root:
            for name in REQUIRED:
                self.require(self.root / name, "MISSING_CORE")
        pending = [self.scope]
        while pending:
            item = pending.pop()
            try:
                if regular(item) == "dir":
                    self.directory(item)
                    pending.extend(p for p in item.iterdir()
                                   if not p.name.startswith(".") and p.name != "__pycache__")
                elif item.suffix.lower() == ".md":
                    self.inspect(item)
            except ValueError:
                self.report("SKIPPED", item)
            except OSError:
                self.report("UNREADABLE", item)
        for issue in sorted(self.issues):
            print(issue)
        count = len(self.issues)
        if self.en:
            print(f"{self.pages} Markdown files, {self.targets} local references, "
                  f"{self.records} team logs, {count} findings. External links not checked.")
        else:
            print(f"检查 {self.pages} 份 Markdown、{self.targets} 处本地引用、"
                  f"{self.records} 份团队记录，发现 {count} 项需核对。外部链接未检查。")
        if not self.pages:
            print("No Markdown files checked." if self.en else "没有可检查的 Markdown 文件。")
            return 2
        return int(bool(count))


def main():
    parser = argparse.ArgumentParser(description="Dot Framework · 只读健康检查 / Read-only health check")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="工作库根目录 / workspace root")
    parser.add_argument("--scope", default=".", help="库内相对目录或文件 / relative folder or Markdown file")
    parser.add_argument("--lang", choices=["en", "zh"], default="zh", help="报告语言 / report language")
    args = parser.parse_args()
    try:
        folder = PureWindowsPath(args.scope)
        if regular(args.root) != "dir" or not args.scope or folder.anchor or ".." in folder.parts:
            raise ValueError
        root = args.root.resolve(strict=True)
        scope = local(root, root, args.scope)
        if regular(scope) == "file" and scope.suffix.lower() != ".md":
            raise ValueError
    except (OSError, RuntimeError, ValueError):
        print("Invalid or inaccessible root/scope." if args.lang == "en" else "工作库或检查范围无效，无法读取。")
        return 2
    return Check(root, scope, args.lang).run()


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
