#!/usr/bin/env python3
"""Convert the RCS-2000 OPEN-SDK HTML page into categorized Markdown docs for agent retrieval.

Usage: python -I convert.py <sdk.html> <out_dir>
"""
import json
import os
import posixpath
import re
import shutil
import sys

from bs4 import BeautifulSoup, NavigableString, Tag

SRC_URL = "https://192.168.6.21/web/rcs/docs/sdk/"
FETCH_DATE = "2026-12-30"

SECTIONS = {
    "OPEN-SDK说明": {"file": "00-overview.md", "en": "overview"},
    "业务API": {"dir": "01-business-api", "en": "business-api"},
    "SDK": {"dir": "02-sdk", "en": "sdk"},
    "通信": {"dir": "03-communication", "en": "communication"},
    "数据库查询": {"dir": "04-database", "en": "database"},
    "工具类": {"dir": "05-utils", "en": "utils"},
    "基线类封装": {"dir": "06-baseline", "en": "baseline"},
    "原生对象": {"dir": "07-native", "en": "native"},
}

CN_FILE_NAMES = {
    ("06-baseline", "常量类"): "constants.md",
    ("06-baseline", "枚举类"): "enums.md",
    ("06-baseline", "数据模型实体类"): "domain-models.md",
    ("06-baseline", "数据传输对象"): "dto.md",
    ("06-baseline", "信息对象"): "info.md",
    ("06-baseline", "参数对象"): "param.md",
    ("06-baseline", "结果对象"): "result.md",
    ("06-baseline", "值对象"): "vo.md",
    ("07-native", "数据传输对象"): "dto.md",
    ("07-native", "param"): "param.md",
}

HEADING_TAGS = {"h1", "h2", "h3", "h4"}


def yq(s):
    """YAML-safe double-quoted scalar (JSON string is valid YAML)."""
    return json.dumps(s, ensure_ascii=False)


def esc_text(s, in_table=False):
    s = re.sub(r"&(?=[A-Za-z#][A-Za-z0-9]*;)", "&amp;", s)
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    s = s.replace("*", "\\*")
    if in_table:
        s = s.replace("|", "\\|")
    return s


def code_span(s, in_table=False):
    if in_table:
        s = s.replace("|", "\\|")
    if "`" not in s:
        return "`" + s + "`"
    n = max(len(m.group()) for m in re.finditer(r"`+", s)) + 1
    fence = "`" * n
    if s.startswith("`") or s.endswith("`"):
        return fence + " " + s + " " + fence
    return fence + s + fence


def code_block(s):
    n = 3
    for m in re.finditer(r"`{3,}", s):
        n = max(n, len(m.group()) + 1)
    fence = "`" * n
    return fence + "java\n" + s.rstrip("\n") + "\n" + fence


class Converter:
    def __init__(self, html_path):
        self.soup = BeautifulSoup(open(html_path, encoding="utf-8").read(), "html.parser")
        main = self.soup.select_one("div.theme-default-content")
        self.blocks = [c for c in main.find("div").children if isinstance(c, Tag)]

        self.units = []        # ordered list of units; each unit has start/end global indices
        self.unit_of_block = {}  # global block idx -> unit idx
        self.attach = {}       # (unit_idx, local_idx) -> [a-ids] attached before that heading
        self.inline_anchor_at = {}  # (unit_idx, local_idx) -> a-id rendered in place
        self.id_owner = {}     # anchor id -> unit idx of the element carrying it
        self.refs = set()      # anchor ids referenced by any link
        self._split()
        self._assign_ids()

    # ---------- splitting ----------
    def _split(self):
        blocks = self.blocks
        h1s = [i for i, b in enumerate(blocks) if b.name == "h1"]
        bounds = h1s + [len(blocks)]

        # intro section: whole first h1 block
        sec = SECTIONS[self._htext(blocks[h1s[0]])]
        self.units.append({"section": self._htext(blocks[h1s[0]]), "section_en": sec["en"],
                           "title": self._htext(blocks[h1s[0]]), "path": sec["file"],
                           "start": h1s[0], "top": h1s[0], "end": bounds[1], "intro": True})

        for k in range(1, len(h1s)):
            start, end = h1s[k], bounds[k + 1]
            h1 = self._htext(blocks[start])
            sec = SECTIONS[h1]
            h2s = [i for i in range(start, end) if blocks[i].name == "h2"] + [end]
            for j in range(len(h2s) - 1):
                s, e = h2s[j], h2s[j + 1]
                title = self._htext(blocks[s])
                fname = CN_FILE_NAMES.get((sec["dir"], title))
                if fname is None:
                    m = re.match(r"^([A-Za-z][A-Za-z0-9_]*)\((.*)\)$", title)
                    cls = m.group(1) if m else re.sub(r"[^A-Za-z0-9_.-]", "_", title)
                    fname = cls + ".md"
                self.units.append({"section": h1, "section_en": sec["en"], "title": title,
                                   "path": posixpath.join(sec["dir"], fname),
                                   "start": s, "top": s, "end": e, "intro": False})
            # the section h1 block (and anything before the first h2) belongs to the first unit
            first_ui = len(self.units) - len(h2s) + 1
            self.units[first_ui]["start"] = start

        for ui, u in enumerate(self.units):
            for gi in range(u["start"], u["end"]):
                self.unit_of_block[gi] = ui

    # ---------- ids / anchors ----------
    def _assign_ids(self):
        blocks = self.blocks
        for gi, b in enumerate(blocks):
            if b.name in HEADING_TAGS and b.get("id"):
                self.id_owner[b["id"]] = self.unit_of_block[gi]

        for gi, b in enumerate(blocks):
            aid = self._anchor_only(b) if b.name == "p" else None
            if not aid:
                continue
            ui = self.unit_of_block[gi]
            u = self.units[ui]
            nxt = blocks[gi + 1] if gi + 1 < len(blocks) else None
            if nxt is not None and nxt.name in HEADING_TAGS:
                # anchor placed just before the heading it names
                nui = self.unit_of_block[gi + 1]
                self.id_owner[aid] = nui
                self.attach.setdefault((nui, gi + 1 - self.units[nui]["top"]), []).append(aid)
            else:
                self.id_owner[aid] = ui
                self.inline_anchor_at[(ui, gi - u["top"])] = aid

        for a in self.soup.select("div.theme-default-content a[href^='#']"):
            if "header-anchor" in (a.get("class") or []):
                continue
            self.refs.add(a["href"][1:])

        # generated TOC / catalog links target every item heading id
        for b in blocks:
            if b.name in ("h2", "h3", "h4") and b.get("id"):
                self.refs.add(b["id"])

    @staticmethod
    def _htext(node):
        parts = []
        for ch in node.children:
            if isinstance(ch, NavigableString):
                parts.append(str(ch))
            elif isinstance(ch, Tag):
                if "header-anchor" in (ch.get("class") or []):
                    continue
                parts.append(ch.get_text())
        return re.sub(r"\s+", " ", "".join(parts)).strip()

    @staticmethod
    def _anchor_only(p):
        a = p.find("a")
        if a is None or not a.get("id") or a.get("href"):
            return None
        if p.get_text(strip=True):
            return None
        if len(p.find_all(True)) != 1:
            return None
        return a["id"]

    # ---------- inline rendering ----------
    def inline(self, node, unit_idx, in_table=False):
        out = []
        for ch in node.children:
            if isinstance(ch, NavigableString):
                out.append(esc_text(str(ch), in_table))
            elif isinstance(ch, Tag):
                nm = ch.name
                if nm == "code":
                    out.append(code_span(ch.get_text(), in_table))
                elif nm == "a":
                    if "header-anchor" in (ch.get("class") or []):
                        continue
                    href = ch.get("href") or ""
                    if not href:
                        continue
                    txt = self.inline(ch, unit_idx, in_table)
                    out.append(self._link(href, txt, unit_idx))
                elif nm == "strong":
                    out.append("**" + self.inline(ch, unit_idx, in_table) + "**")
                elif nm == "em":
                    out.append("*" + self.inline(ch, unit_idx, in_table) + "*")
                elif nm == "br":
                    out.append("<br>")
                elif nm == "a" or nm == "span":
                    out.append(self.inline(ch, unit_idx, in_table))
                else:
                    out.append(self.inline(ch, unit_idx, in_table))
        return "".join(out)

    def _link(self, href, text, unit_idx):
        if not href.startswith("#"):
            return "[%s](%s)" % (text, href)
        tid = href[1:]
        owner = self.id_owner.get(tid)
        if owner is None:
            return text
        if owner == unit_idx:
            return "[%s](#%s)" % (text, tid)
        cur = self.units[unit_idx]["path"]
        tgt = self.units[owner]["path"]
        rel = posixpath.relpath(tgt, posixpath.dirname(cur))
        return "[%s](%s#%s)" % (text, rel, tid)

    # ---------- block rendering ----------
    def render_table(self, tbl, unit_idx):
        head_rows = tbl.find("thead").find_all("tr") if tbl.find("thead") else []
        body_rows = tbl.find("tbody").find_all("tr") if tbl.find("tbody") else []
        if not head_rows and body_rows:
            head_rows, body_rows = body_rows[:1], body_rows[1:]

        def cells_of(tr):
            return [self.inline(c, unit_idx, in_table=True).strip() for c in tr.find_all(["th", "td"])]

        headers = cells_of(head_rows[0]) if head_rows else []
        rows = [cells_of(tr) for tr in body_rows]
        ncol = max([len(headers)] + [len(r) for r in rows])
        headers += [""] * (ncol - len(headers))
        for r in rows:
            r.extend([""] * (ncol - len(r)))
        lines = ["| " + " | ".join(headers) + " |",
                 "|" + "|".join([" --- "] * ncol) + "|"]
        lines += ["| " + " | ".join(r) + " |" for r in rows]
        return "\n".join(lines)

    def render_block(self, b, unit_idx, li, level_shift=0):
        nm = b.name
        if nm in HEADING_TAGS:
            lvl = min(6, int(nm[1]) + level_shift)
            anchors = []
            if b.get("id") and b["id"] in self.refs:
                anchors.append(b["id"])
            anchors += [a for a in self.attach.get((unit_idx, li), []) if a in self.refs and a not in anchors]
            head = "\n".join('<a id="%s"></a>' % a for a in anchors)
            title = "#" * lvl + " " + self._htext(b)
            return (head + "\n" + title) if head else title
        if nm == "p":
            aid = self._anchor_only(b)
            if aid:
                if self.inline_anchor_at.get((unit_idx, li)) == aid and aid in self.refs:
                    return '<a id="%s"></a>' % aid
                return ""
            return self.inline(b, unit_idx).strip()
        if nm == "div":
            cls = " ".join(b.get("class") or [])
            if "language-" in cls and b.find("pre") is not None:
                return code_block(b.find("pre").get_text())
            inner = [self.render_block(c, unit_idx, li, level_shift) for c in b.find_all(True, recursive=False)]
            return "\n\n".join(x for x in inner if x)
        if nm == "table":
            return self.render_table(b, unit_idx)
        if nm == "blockquote":
            txt = self.inline(b, unit_idx).strip()
            return "\n".join("> " + line for line in txt.splitlines() if line.strip())
        if nm == "hr":
            return "---"
        return ""

    # ---------- item metadata ----------
    def unit_items(self, unit_idx):
        u = self.units[unit_idx]
        blocks = self.blocks
        items = []
        top = u["top"]
        for gi in range(u["top"], u["end"]):
            b = blocks[gi]
            if gi == top or b.name not in ("h3", "h4"):
                continue
            items.append(self._item_info(gi))
        return items

    def _item_info(self, gi):
        blocks = self.blocks
        b = blocks[gi]
        desc = ""
        for j in range(gi + 1, len(blocks)):
            nb = blocks[j]
            if nb.name in HEADING_TAGS:
                break
            if nb.name == "p":
                if self._anchor_only(nb):
                    continue
                t = self._htext(nb)
                if not t or t in ("输入字段", "输出字段"):
                    continue
                if t.startswith("sdk调用"):
                    break
                desc = t
                break
            if nb.name == "blockquote":
                desc = self._htext(nb)
                break
            if nb.name == "table":
                desc = self._table_summary(nb)
                break
        return {"name": self._htext(b), "level": int(b.name[1]), "id": b.get("id") or "", "desc": desc}

    @staticmethod
    def _table_summary(tbl):
        head_rows = tbl.find("thead").find_all("tr") if tbl.find("thead") else []
        body_rows = tbl.find("tbody").find_all("tr") if tbl.find("tbody") else []
        if not head_rows:
            return ""
        headers = [c.get_text(strip=True) for c in head_rows[0].find_all(["th", "td"])]
        rows = [[c.get_text(" ", strip=True) for c in tr.find_all(["td", "th"])] for tr in body_rows]
        if headers[:2] == ["项目", "内容"]:
            return "，".join("%s %s" % (r[0], r[1]) for r in rows if len(r) >= 2)
        if "字段名" in headers:
            fi = headers.index("字段名")
            names = [r[fi] for r in rows if len(r) > fi and r[fi]]
            ti = headers.index("类型") if "类型" in headers else -1
            is_enum = ti >= 0 and any(len(r) > ti and r[ti].strip() == "enum" for r in rows)
            label = "枚举值" if is_enum else "字段"
            shown = ", ".join(names[:8]) + (" …" if len(names) > 8 else "")
            return "%s%d个: %s" % (label, len(names), shown)
        return "表: " + " / ".join(headers)

    # ---------- file rendering ----------
    def render_unit(self, ui):
        u = self.units[ui]
        blocks = self.blocks
        items = self.unit_items(ui)
        top = blocks[u["top"]]
        level_shift = 0 if u["intro"] else -1

        fm = ["---"]
        if u["intro"]:
            fm += ["title: " + yq(u["title"]), "section: " + yq(u["section"]),
                   "type: overview", "source: " + yq(SRC_URL)]
        else:
            top_id = top.get("id") or ""
            fm += ["title: " + yq(u["title"]), "section: " + yq(u["section"]),
                   "type: category", "source: " + yq(SRC_URL + "#" + top_id),
                   "items: [" + ", ".join(yq(it["name"]) for it in items) + "]"]
            tags = []
            m = re.match(r"^([A-Za-z][A-Za-z0-9_]*)\((.*)\)$", u["title"])
            if m:
                cls = m.group(1)
                cls = cls[len("OpenSdk"):] if cls.startswith("OpenSdk") else cls
                tags += re.findall(r"[A-Z][a-z0-9]*|[A-Z]+(?=[A-Z][a-z]|$)|[a-z]+", cls)
                tags.append(m.group(2))
            else:
                tags.append(u["title"])
            seen, uniq = set(), []
            for t in tags:
                if t and t.lower() not in seen:
                    seen.add(t.lower())
                    uniq.append(t)
            fm.append("tags: [" + ", ".join(yq(t) for t in uniq) + "]")
        fm.append("---")

        parts = ["\n".join(fm)]
        if u["intro"]:
            meta = "> 来源: %s · 抓取日期: %s · 完整条目索引见 [catalog.md](catalog.md)" % (SRC_URL, FETCH_DATE)
        else:
            meta = "> 分区: %s · 条目: %d · 原页锚点: `%s`" % (u["section"], len(items), top.get("id") or "")
        parts.append(self.render_block(top, ui, 0, level_shift))
        parts.append(meta)

        if items:
            toc = ["## 目录\n", "| 条目 | 说明 |", "| --- | --- |"]
            for it in items:
                nm = it["name"].replace("|", "\\|")
                indent = "↳ " if it["level"] == 4 else ""
                anchor = it["id"]
                link = "[%s`%s`](#%s)" % (indent, nm, anchor) if anchor else "`%s`" % nm
                desc = (it["desc"] or "").replace("|", "\\|")
                if len(desc) > 100:
                    desc = desc[:100] + "…"
                toc.append("| %s | %s |" % (link, desc))
            parts.append("\n".join(toc))

        for gi in range(u["top"] + 1, u["end"]):
            b = blocks[gi]
            if b.name == "hr":
                continue
            txt = self.render_block(b, ui, gi - u["top"], level_shift)
            if txt:
                parts.append(txt)

        return "\n\n".join(parts).rstrip() + "\n"


def main():
    html_path, out_dir = sys.argv[1], sys.argv[2]
    conv = Converter(html_path)
    os.makedirs(out_dir, exist_ok=True)
    for ui, u in enumerate(conv.units):
        path = os.path.join(out_dir, u["path"].replace("/", os.sep))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(conv.render_unit(ui))
    print("units written:", len(conv.units))


if __name__ == "__main__":
    main()
