"""rcs-tas-sdk-docs 文档检索与读取工具。

把 Markdown 文档目录解析成可按条目检索的索引，供 AI 按「搜索 -> 读条目 -> 追类型定义」
的流程调用。所有函数返回 JSON 可序列化的 dict / list。
"""

from __future__ import annotations

import math
import os
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

DOCS_DIR_ENV = "RCS_SDK_DOCS_DIR"

_ANCHOR_LINE_RE = re.compile(r'^\s*<a id="([^"]+)"></a>\s*$')
_ANCHOR_RE = re.compile(r'<a id="([^"]+)"></a>')
_HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
_CATALOG_SECTION_RE = re.compile(r"^##\s+\d+\.\s*(?P<title>.+?)（`(?P<dir>[^`]+?)`）\s*$")
_CATALOG_ROW_RE = re.compile(
    r"^\|\s*\[(?P<label>.+?)\]\((?P<link>[^)]+)\)\s*\|\s*(?P<desc>.*?)\s*\|\s*(?P<cat>.*?)\s*\|\s*$"
)
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def resolve_docs_dir(docs_dir: str | os.PathLike[str] | None = None) -> Path:
    """定位 rcs-tas-sdk-docs 目录：参数 > 环境变量 > 仓库默认位置 > 当前目录。"""
    candidates: list[Path] = []
    if docs_dir:
        candidates.append(Path(docs_dir))
    env = os.environ.get(DOCS_DIR_ENV, "").strip()
    if env:
        candidates.append(Path(env))
    here = Path(__file__).resolve()
    # src/rcs_ai_tools/docs.py -> 仓库根目录
    candidates.append(here.parents[2] / "rcs-tas-sdk-docs")
    candidates.append(Path.cwd() / "rcs-tas-sdk-docs")
    for candidate in candidates:
        if (candidate / "catalog.md").is_file():
            return candidate.resolve()
    tried = ", ".join(str(c) for c in candidates)
    raise FileNotFoundError(
        f"未找到 rcs-tas-sdk-docs 目录（需要包含 catalog.md）。已尝试: {tried}。"
        f"请通过参数 docs_dir 或环境变量 {DOCS_DIR_ENV} 指定。"
    )


@dataclass
class CatalogRow:
    name: str
    link_path: str
    link_anchor: str
    description: str
    category: str
    section: str


@dataclass
class DocEntry:
    name: str
    level: int
    section: str
    category: str
    file: str
    anchors: list[str]
    description: str
    content: str
    catalog_anchor: str = ""
    index: int = 0

    @property
    def primary_anchor(self) -> str:
        if self.catalog_anchor and self.catalog_anchor in self.anchors:
            return self.catalog_anchor
        return self.anchors[0] if self.anchors else ""

    @property
    def locator(self) -> str:
        anchor = self.primary_anchor
        return f"{self.file}#{anchor}" if anchor else self.file


def _parse_frontmatter(lines: list[str]) -> tuple[dict[str, str], int]:
    meta: dict[str, str] = {}
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return meta, i + 1
            if ":" in lines[i]:
                key, value = lines[i].split(":", 1)
                meta[key.strip()] = value.strip().strip('"')
    return meta, 0


def _clean_label(label: str) -> str:
    return label.lstrip("↳ ").strip().strip("`").strip()


def _first_paragraph(text: str) -> str:
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "|", ">", "<a ", "```", "**sdk调用", "---")):
            continue
        if line.startswith("基线类"):
            continue
        return line[:200]
    return ""


def _query_terms(lowered: str) -> list[str]:
    """拆分检索词：空白分词，并对较长的中文片段补充二元切分。"""
    terms: list[str] = []

    def add(term: str) -> None:
        if term and term not in terms:
            terms.append(term)

    for token in re.split(r"\s+", lowered):
        if not token:
            continue
        add(token)
        for run in re.findall(r"[\u4e00-\u9fff]+", token):
            if len(run) > 2:
                for i in range(len(run) - 1):
                    add(run[i : i + 2])
            elif run != token:
                add(run)
    return terms


def _snippet(text: str, terms: list[str], width: int = 90) -> str:
    flat = re.sub(r"\s+", " ", text)
    lowered = flat.lower()
    pos = -1
    for term in terms:
        pos = lowered.find(term)
        if pos >= 0:
            break
    if pos < 0:
        return flat[: width * 2].strip()
    start = max(0, pos - width // 2)
    end = min(len(flat), pos + width + width // 2)
    prefix = "…" if start > 0 else ""
    suffix = "…" if end < len(flat) else ""
    return f"{prefix}{flat[start:end].strip()}{suffix}"


@dataclass
class DocsIndex:
    """rcs-tas-sdk-docs 的内存索引。"""

    root: Path
    sections: list[dict[str, Any]] = field(default_factory=list)
    entries: list[DocEntry] = field(default_factory=list)
    catalog_rows: list[CatalogRow] = field(default_factory=list)
    _by_file_anchor: dict[tuple[str, str], DocEntry] = field(default_factory=dict)
    _by_name: dict[str, list[DocEntry]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.root = Path(self.root).resolve()
        self._load_sections()
        self._load_catalog()
        self._load_entries()

    # ------------------------------------------------------------------
    # 加载
    # ------------------------------------------------------------------
    def _load_sections(self) -> None:
        text = (self.root / "catalog.md").read_text(encoding="utf-8")
        self.sections = []
        for line in text.splitlines():
            m = _CATALOG_SECTION_RE.match(line)
            if m:
                title = m.group("title").strip()
                directory = m.group("dir").strip().rstrip("/") + "/"
                # 去掉标题里的 "（`xx/`）" 之外可能残留的括号
                self.sections.append({"section": title, "directory": directory})

    def _load_catalog(self) -> None:
        text = (self.root / "catalog.md").read_text(encoding="utf-8")
        current_section = ""
        for line in text.splitlines():
            sec = _CATALOG_SECTION_RE.match(line)
            if sec:
                current_section = sec.group("title").strip()
                continue
            m = _CATALOG_ROW_RE.match(line)
            if not m:
                continue
            link = m.group("link").strip()
            path_part, _, anchor = link.partition("#")
            self.catalog_rows.append(
                CatalogRow(
                    name=_clean_label(m.group("label")),
                    link_path=path_part.strip(),
                    link_anchor=anchor.strip(),
                    description=m.group("desc").strip(),
                    category=m.group("cat").strip(),
                    section=current_section,
                )
            )

    def _section_dirs(self) -> list[str]:
        return [s["directory"] for s in self.sections]

    def _category_files(self) -> list[Path]:
        files: list[Path] = []
        for directory in self._section_dirs():
            base = self.root / directory
            if base.is_dir():
                files.extend(sorted(base.glob("*.md")))
        return files

    def _load_entries(self) -> None:
        catalog_by_key: dict[tuple[str, str], CatalogRow] = {}
        catalog_by_file_name: dict[tuple[str, str], CatalogRow] = {}
        for row in self.catalog_rows:
            if row.link_anchor:
                catalog_by_key[(row.link_path, row.link_anchor.lower())] = row
            catalog_by_file_name[(row.link_path, row.name.lower())] = row

        idx = 0
        for path in self._category_files():
            rel = path.relative_to(self.root).as_posix()
            lines = path.read_text(encoding="utf-8").splitlines()
            meta, body_start = _parse_frontmatter(lines)
            section = meta.get("section", "")
            category = meta.get("title") or path.stem

            heading_rows: list[tuple[int, int, str, int]] = []  # (heading_line, level, title, entry_start)
            for i in range(body_start, len(lines)):
                m = _HEADING_RE.match(lines[i])
                if not m:
                    continue
                level = len(m.group(1))
                title = m.group(2).strip()
                if level < 2 or title == "目录":
                    continue
                start = i
                j = i - 1
                while j >= body_start:
                    if _ANCHOR_LINE_RE.match(lines[j]):
                        start = j
                        j -= 1
                    elif not lines[j].strip():
                        j -= 1
                    else:
                        break
                heading_rows.append((i, level, title, start))

            for pos, (line_no, level, title, start) in enumerate(heading_rows):
                end = heading_rows[pos + 1][3] if pos + 1 < len(heading_rows) else len(lines)
                anchors: list[str] = []
                for raw in lines[start:end]:
                    am = _ANCHOR_LINE_RE.match(raw)
                    if am and am.group(1) not in anchors:
                        anchors.append(am.group(1))
                content = "\n".join(lines[line_no:end]).strip()
                description = ""
                catalog_anchor = ""
                for anchor in anchors:
                    row = catalog_by_key.get((rel, anchor.lower()))
                    if row:
                        description = row.description
                        catalog_anchor = row.link_anchor
                        break
                if not description:
                    row = catalog_by_file_name.get((rel, title.lower()))
                    if row:
                        description = row.description
                        catalog_anchor = row.link_anchor
                if not description:
                    description = _first_paragraph(content)
                entry = DocEntry(
                    name=title,
                    level=level,
                    section=section,
                    category=category,
                    file=rel,
                    anchors=anchors,
                    description=description,
                    content=content,
                    catalog_anchor=catalog_anchor,
                    index=idx,
                )
                idx += 1
                self.entries.append(entry)
                for anchor in anchors:
                    self._by_file_anchor[(rel, anchor.lower())] = entry
                self._by_name.setdefault(title.lower(), []).append(entry)

    # ------------------------------------------------------------------
    # 查询
    # ------------------------------------------------------------------
    def _in_section(self, entry: DocEntry, section: str) -> bool:
        if not section:
            return True
        needle = section.strip().lower()
        return (
            needle in entry.section.lower()
            or needle in entry.category.lower()
            or entry.file.lower().startswith(needle)
        )

    def search(self, query: str, section: str = "", limit: int = 10) -> list[dict[str, Any]]:
        query = (query or "").strip()
        if not query:
            return []
        limit = max(1, min(int(limit or 10), 50))
        lowered = query.lower()
        terms = _query_terms(lowered)

        candidates = [e for e in self.entries if self._in_section(e, section)]
        haystacks = [self._haystack(e) for e in candidates]
        total = max(1, len(candidates))
        df: dict[str, int] = {t: 0 for t in terms}
        for hay in haystacks:
            for term in terms:
                if term in hay:
                    df[term] += 1
        weights = {t: max(1.0, math.log((total + 1) / (df[t] + 1))) for t in terms}

        scored: list[tuple[float, DocEntry]] = []
        for entry, hay in zip(candidates, haystacks):
            score = self._score(entry, lowered, terms, weights, hay)
            if score > 0:
                scored.append((score, entry))
        scored.sort(key=lambda item: (-item[0], item[1].index))

        snippet_terms = sorted(terms, key=lambda t: df[t]) if terms else terms
        results: list[dict[str, Any]] = []
        for score, entry in scored[:limit]:
            results.append(
                {
                    "name": entry.name,
                    "description": entry.description,
                    "category": entry.category,
                    "section": entry.section,
                    "locator": entry.locator,
                    "file": entry.file,
                    "anchor": entry.primary_anchor,
                    "score": round(score, 1),
                    "snippet": _snippet(entry.content, snippet_terms),
                }
            )
        return results

    @staticmethod
    def _haystack(entry: DocEntry) -> str:
        return f"{entry.name}\n{entry.description}\n{entry.category}\n{entry.section}\n{entry.content}".lower()

    @staticmethod
    def _score(
        entry: DocEntry,
        query: str,
        terms: list[str],
        weights: dict[str, float],
        haystack: str,
    ) -> float:
        name = entry.name.lower()
        desc = entry.description.lower()
        category = f"{entry.category} {entry.section}".lower()
        content = entry.content.lower()
        score = 0.0
        short = name.rsplit(".", 1)[-1]
        if name == query:
            score += 200
        elif query == short or query.endswith("." + name) or query.endswith("." + short):
            score += 120
        elif query in name:
            score += 60
        if query in desc:
            score += 25
        if "." in query:
            cls_part = query.rsplit(".", 1)[0]
            file_stem = entry.file.rsplit("/", 1)[-1].removesuffix(".md").lower()
            if cls_part and (cls_part in category or cls_part in file_stem):
                score += 80
        for term in terms:
            weight = weights.get(term, 1.0)
            if term in name:
                score += 40 * weight
            if term in desc:
                score += 15 * weight
            if term in category:
                score += 8 * weight
            occurrences = content.count(term)
            if occurrences:
                score += min(occurrences, 8) * 2 * weight
        if len(terms) > 1 and all(term in haystack for term in terms):
            score += 10
        return score

    @staticmethod
    def _match_preview(entry: DocEntry) -> dict[str, Any]:
        return {
            "name": entry.name,
            "description": entry.description,
            "category": entry.category,
            "section": entry.section,
            "locator": entry.locator,
            "file": entry.file,
            "anchor": entry.primary_anchor,
        }

    def _resolve_links(self, entry: DocEntry) -> list[dict[str, str]]:
        links: list[dict[str, str]] = []
        seen: set[str] = set()
        base_dir = Path(entry.file).parent
        for label, target in _LINK_RE.findall(entry.content):
            target = target.strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target in seen:
                continue
            seen.add(target)
            path_part, _, anchor = target.partition("#")
            resolved = (base_dir / path_part).as_posix() if path_part else entry.file
            # 规范化 ./ 与 ../
            resolved = Path(os.path.normpath(resolved)).as_posix()
            links.append({"name": _clean_label(label), "target": f"{resolved}#{anchor}" if anchor else resolved})
        return links

    def get_entry(self, entry: str, file: str = "") -> dict[str, Any]:
        raw = (entry or "").strip().strip("`")
        if not raw:
            return {"error": "entry 不能为空。可以传条目名（如 bind、OpenSdkCarrierBindParam）、"
                             "类名.方法名（如 OpenSdkCarrierGbtApi.bind）或 locator（file#anchor）。"}

        file_filter = (file or "").strip().replace("\\", "/").lstrip("./")
        matches: list[DocEntry] = []

        path_part, _, anchor = raw.partition("#")
        if "#" in raw and path_part.endswith(".md") or raw.endswith(".md"):
            path_norm = os.path.normpath(path_part).replace("\\", "/").lstrip("./")
            if raw.endswith(".md") and not anchor:
                # 只给了文件路径：返回文件条目清单
                return self.list_file_entries(path_norm)
            candidates = [
                e
                for e in self.entries
                if e.file == path_norm and anchor.lower() in [a.lower() for a in e.anchors]
            ]
            if not candidates:
                # 文件路径可能只给了文件名
                candidates = [
                    e
                    for e in self.entries
                    if e.file.endswith("/" + path_norm) and anchor.lower() in [a.lower() for a in e.anchors]
                ]
            matches = candidates
        else:
            anchor_matches = [
                e for e in self.entries if any(a.lower() == raw.lower() for a in e.anchors)
            ]
            name_matches = list(self._by_name.get(raw.lower(), []))
            matches = []
            seen_ids: set[int] = set()
            for candidate in anchor_matches + name_matches:
                if candidate.index not in seen_ids:
                    seen_ids.add(candidate.index)
                    matches.append(candidate)
            if "." in raw:
                # 类名.方法名，例如 OpenSdkCarrierGbtApi.bind
                cls_part, _, method_part = raw.rpartition(".")
                cls_lower = cls_part.lower()
                last_lower = method_part.lower()
                if cls_lower:
                    narrowed = [
                        e
                        for e in matches
                        if (
                            cls_lower in e.category.lower()
                            or cls_lower in e.file.rsplit("/", 1)[-1].removesuffix(".md").lower()
                        )
                        and e.name.rsplit(".", 1)[-1].lower() == last_lower
                    ]
                    if narrowed:
                        matches = narrowed
                if not matches:
                    # category 名带英文描述，例如 "OpenSdkCarrierGbtApi(载具相关接口)"
                    matches = [
                        e
                        for e in self.entries
                        if cls_lower in e.category.lower()
                        and e.name.rsplit(".", 1)[-1].lower() == last_lower
                    ]

        if file_filter:
            matches = [e for e in matches if e.file == file_filter or e.file.endswith("/" + file_filter)]
            if not matches and "#" not in raw:
                # file 参数给出时按 file 内名称匹配
                matches = [
                    e
                    for e in self._by_name.get(raw.lower(), [])
                    if e.file == file_filter or e.file.endswith("/" + file_filter)
                ]

        # 去重保持顺序
        unique: list[DocEntry] = []
        seen_ids: set[int] = set()
        for m in matches:
            if m.index not in seen_ids:
                seen_ids.add(m.index)
                unique.append(m)
        matches = unique

        if not matches:
            suggestions = [
                e.name
                for e in self.entries
                if raw.lower() in e.name.lower() or e.name.lower() in raw.lower()
            ][:10]
            return {"error": f"未找到文档条目: {raw}", "suggestions": suggestions}

        if len(matches) > 1:
            return {
                "ambiguous": True,
                "query": raw,
                "count": len(matches),
                "matches": [self._match_preview(e) for e in matches[:30]],
                "hint": "存在多个同名条目，请用 locator（file#anchor）或传 file 参数精确指定。",
            }

        found = matches[0]
        return {
            **self._match_preview(found),
            "anchors": found.anchors,
            "content": found.content,
            "links": self._resolve_links(found),
        }

    def list_file_entries(self, rel_path: str) -> dict[str, Any]:
        rel = os.path.normpath(rel_path).replace("\\", "/").lstrip("./")
        path = self.root / rel
        if not path.is_file():
            return {"error": f"文件不存在: {rel_path}"}
        entries = [
            {
                "name": e.name,
                "anchor": e.primary_anchor,
                "description": e.description,
                "locator": e.locator,
            }
            for e in self.entries
            if e.file == rel
        ]
        if entries:
            return {"file": rel, "entry_count": len(entries), "entries": entries}
        text = path.read_text(encoding="utf-8")
        return {"file": rel, "total_lines": len(text.splitlines()), "entry_count": 0,
                "hint": "该文件不是分类文件，可直接用 sdk_docs_read_file 读取。"}

    def read_file(self, path: str, offset: int = 1, limit: int = 200) -> dict[str, Any]:
        raw = (path or "").strip().replace("\\", "/")
        if not raw:
            return {"error": "path 不能为空"}
        if raw.startswith("/") or re.match(r"^[A-Za-z]:/", raw):
            return {"error": "path 必须是相对 rcs-tas-sdk-docs 的路径"}
        rel = os.path.normpath(raw).replace("\\", "/")
        if rel.startswith(".."):
            return {"error": "不允许访问 rcs-tas-sdk-docs 目录之外的路径"}
        target = (self.root / rel).resolve()
        try:
            target.relative_to(self.root)
        except ValueError:
            return {"error": "不允许访问 rcs-tas-sdk-docs 目录之外的路径"}
        if not target.is_file():
            return {"error": f"文件不存在: {raw}"}
        lines = target.read_text(encoding="utf-8").splitlines()
        total = len(lines)
        offset = max(1, int(offset or 1))
        limit = max(1, min(int(limit or 200), 2000))
        start = offset - 1
        chunk = lines[start : start + limit]
        end = start + len(chunk)
        return {
            "path": target.relative_to(self.root).as_posix(),
            "total_lines": total,
            "start_line": start + 1,
            "end_line": end,
            "has_more": end < total,
            "next_offset": end + 1 if end < total else None,
            "content": "\n".join(chunk),
        }

    def sections_summary(self) -> list[dict[str, Any]]:
        result: list[dict[str, Any]] = []
        for sec in self.sections:
            directory = sec["directory"]
            files = sorted({e.file for e in self.entries if e.file.startswith(directory)})
            entries = [e for e in self.entries if e.file.startswith(directory)]
            seen_cat: dict[str, str] = {}
            for e in entries:
                seen_cat.setdefault(e.file, e.category)
            categories = [{"title": title, "file": f} for f, title in seen_cat.items()]
            result.append(
                {
                    "section": sec["section"],
                    "directory": directory,
                    "file_count": len(files),
                    "entry_count": len(entries),
                    "categories": categories,
                }
            )
        return result

    def guide(self) -> str:
        for name in ("AGENTS.md",):
            path = self.root / name
            if path.is_file():
                return path.read_text(encoding="utf-8")
        return ""


# ----------------------------------------------------------------------
# 全局懒加载 + 工具函数
# ----------------------------------------------------------------------
_default_index: DocsIndex | None = None
_default_dir: Path | None = None


def get_index(docs_dir: str | os.PathLike[str] | None = None) -> DocsIndex:
    global _default_index, _default_dir
    root = resolve_docs_dir(docs_dir)
    if _default_index is None or _default_dir != root:
        _default_index = DocsIndex(root)
        _default_dir = root
    return _default_index


def reset_index() -> None:
    global _default_index, _default_dir
    _default_index = None
    _default_dir = None


def sdk_docs_search(query: str, section: str = "", limit: int = 10) -> dict[str, Any]:
    """检索 RCS TAS OPEN-SDK 文档，返回匹配条目及 locator。"""
    index = get_index()
    results = index.search(query, section=section, limit=limit)
    return {"query": query, "section": section, "count": len(results), "results": results}


def sdk_docs_get_entry(entry: str, file: str = "") -> dict[str, Any]:
    """读取单个文档条目的完整 Markdown 内容（输入字段/输出字段/示例/类型链接）。"""
    return get_index().get_entry(entry, file=file)


def sdk_docs_read_file(path: str, offset: int = 1, limit: int = 200) -> dict[str, Any]:
    """按行分页读取 rcs-tas-sdk-docs 下的任意 Markdown 文件。"""
    return get_index().read_file(path, offset=offset, limit=limit)


def sdk_docs_sections() -> dict[str, Any]:
    """列出文档分区、分类文件与条目数量。"""
    index = get_index()
    sections = index.sections_summary()
    return {"docs_dir": str(index.root), "section_count": len(sections),
            "entry_count": len(index.entries), "sections": sections}


def sdk_docs_guide() -> dict[str, Any]:
    """返回文档总入口 AGENTS.md（分区导航、调用约定、常见任务速查）。"""
    index = get_index()
    return {"docs_dir": str(index.root), "content": index.guide()}
