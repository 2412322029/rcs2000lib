#!/usr/bin/env python3
"""Validate converted markdown docs: link targets, anchors, content fidelity.

Usage: python -I validate.py <sdk.html> <docs_dir>
"""
import os
import posixpath
import re
import sys
from collections import Counter

from bs4 import BeautifulSoup, NavigableString, Tag


def strip_frontmatter(text):
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:]
    return text


def norm_ws(s):
    return re.sub(r"\s+", " ", s).strip()


def denorm_md(text):
    """Remove generated markdown syntax so plain source text can be searched in it."""
    text = text.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    text = text.replace("\\*", "\x00").replace("\\|", "|")
    text = re.sub(r"^<a id=\"[^\"]+\"></a>\n", "", text, flags=re.M)
    text = re.sub(r"^\|[ \-|]+\|\n", "", text, flags=re.M)  # table separator rows
    text = text.replace("**", "").replace("<br>", " ")
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # strip md links
    text = text.replace("`", "")
    text = text.replace("\x00", "*")
    return text
    return text


def main():
    html_path, docs_dir = sys.argv[1], sys.argv[2]
    errors = []

    files = {}
    for root, _, names in os.walk(docs_dir):
        for n in names:
            if not n.endswith(".md"):
                continue
            p = os.path.join(root, n)
            rel = os.path.relpath(p, docs_dir).replace(os.sep, "/")
            files[rel] = open(p, encoding="utf-8").read()

    # ---- anchors & links ----
    anchors = {}
    for rel, txt in files.items():
        body = strip_frontmatter(txt)
        anchors[rel] = set(re.findall(r'<a id="([^"]+)"></a>', body))

    n_links = 0
    for rel, txt in files.items():
        body = strip_frontmatter(txt)
        # drop code blocks to avoid false positives
        body_nocode = re.sub(r"```.*?```", "", body, flags=re.S)
        for m in re.finditer(r"\]\(([^)\s]+)\)", body_nocode):
            target = m.group(1)
            n_links += 1
            if target.startswith(("http://", "https://")):
                continue
            if "#" in target:
                path, anc = target.split("#", 1)
            else:
                path, anc = target, None
            if not path:
                if anc not in anchors[rel]:
                    errors.append("same-file anchor missing: %s -> #%s" % (rel, anc))
                continue
            if not path.endswith(".md"):
                # non-md link is fine (e.g. catalog.md is md anyway)
                pass
            tgt = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path))
            if tgt not in files:
                errors.append("link target missing: %s -> %s" % (rel, target))
                continue
            if anc is not None and anc not in anchors[tgt]:
                errors.append("anchor missing: %s -> %s" % (rel, target))

    # ---- content fidelity ----
    soup = BeautifulSoup(open(html_path, encoding="utf-8").read(), "html.parser")
    main_div = soup.select_one("div.theme-default-content")
    corpus = "\n".join(denorm_md(strip_frontmatter(t)) for t in files.values())
    corpus_n = norm_ws(corpus)

    # 1) code blocks verbatim
    pres = main_div.find_all("pre")
    for i, pre in enumerate(pres):
        code = pre.get_text().rstrip("\n")
        if code not in corpus:
            errors.append("code block #%d not found verbatim" % i)

    # 2) text nodes
    missing = []
    checked = 0
    for s in main_div.find_all(string=True):
        p = s.parent
        if p.name in ("code", "pre", "span"):
            continue
        if "header-anchor" in (p.get("class") or []):
            continue
        t = norm_ws(str(s))
        if not t or t == "#":
            continue
        checked += 1
        if t not in corpus_n:
            missing.append(t[:80])
    for m in missing[:30]:
        errors.append("text missing: " + m)

    # 3) table cell texts (inline code included)
    def cell_text(node):
        out = []
        for c in node.children:
            if isinstance(c, NavigableString):
                out.append(str(c))
            elif c.name == "br":
                out.append(" ")
            else:
                out.append(cell_text(c))
        return "".join(out)

    cell_missing = 0
    for cell in main_div.find_all(["td", "th"]):
        t = norm_ws(cell_text(cell)).replace("`", "")
        if not t:
            continue
        if t not in corpus_n:
            cell_missing += 1
            if cell_missing <= 10:
                errors.append("cell text missing: " + t[:80])

    # 4) heading texts
    head_missing = 0
    for h in main_div.find_all(["h1", "h2", "h3", "h4"]):
        txt = "".join(
            (str(c) if isinstance(c, NavigableString) else
             ("" if "header-anchor" in (c.get("class") or []) else c.get_text()))
            for c in h.children
        )
        t = norm_ws(txt)
        if t and t not in corpus_n:
            head_missing += 1
            errors.append("heading missing: " + t[:80])

    print("files:", len(files), "| links checked:", n_links)
    print("text nodes checked:", checked, "missing:", len(missing))
    print("cells missing:", cell_missing, "| headings missing:", head_missing)
    print("errors:", len(errors))
    for e in errors[:40]:
        print("  -", e)

    # stats
    print("total anchors:", sum(len(v) for v in anchors.values()))
    print("total bytes:", sum(len(t.encode("utf-8")) for t in files.values()))


if __name__ == "__main__":
    main()
