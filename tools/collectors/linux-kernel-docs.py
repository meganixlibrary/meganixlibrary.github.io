#!/usr/bin/env python3
"""Linux kernel: the administrator's guide, power management and file systems, from Documentation/ of the kernel that is
the default of the pinned Nixpkgs."""
import os
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Source, collect, git_source, nixpkgs, run  # noqa: E402
from _pandoc_ast import NO_ATTR, el  # noqa: E402
from _part_anchors import Anchors  # noqa: E402
from _sphinx_rst import Sphinx, sphinx_id  # noqa: E402

FOLDERS = ("admin-guide", "power", "filesystems")
GENERATED = {  # parts of a page that upstream's build makes from other files
    "kernel-doc": "the documentation that upstream's build takes from the comments in ``{}``",
    "kernel-abi": "the list that upstream's build makes from the files in ``Documentation/ABI/{}``",
    "kernel-feat": "the table of features per architecture that upstream's build makes",
    "kernel-render": "a part that upstream's build generates",
}


def version() -> str:
    """The default kernel of Nixpkgs, such as 6.12."""
    kernels = (nixpkgs().path / "pkgs/top-level/linux-kernels.nix").read_text(encoding="utf-8")
    m = re.search(r"\blinux_default = packages\.linux_(\d+)_(\d+);", kernels)
    return f"{m[1]}.{m[2]}"


def licence(path: Path) -> str:
    """The SPDX line of a file, in today's spelling. A file without one has the licence of the kernel (COPYING)."""
    m = re.search(r"SPDX-License-Identifier:\s*([^\n]*?)\s*(?:\*/|-->)?\s*$", path.read_text(encoding="utf-8", errors="replace")[:600], re.M)
    found = re.sub(r"^\((.*)\)$", r"\1", m[1].strip()) if m else "GPL-2.0"
    return re.sub(r"\bGPL-2\.0(?![\w.+-])", "GPL-2.0-only", found.replace("GPL-2.0+", "GPL-2.0-or-later"))


def only_generated(path: Path) -> bool:
    """A file with nothing but a directive that upstream's build fills in: no page."""
    lines = [l for l in path.read_text(encoding="utf-8", errors="replace").split("\n") if l.strip() and "SPDX-License-Identifier" not in l]
    return len(lines) == 1 and bool(re.match(r"\.\. (%s)::" % "|".join(GENERATED), lines[0]))


def place(*tokens: str) -> str:
    """Upstream shows these lists as one piece of fixed-width text, without anchors. So the address of an entry points
    at its text: the words it starts with, and the word that follows them."""
    quoted = [urllib.parse.quote(t, safe="").replace("-", "%2D") for t in tokens if t]
    return ":~:text=" + ",-".join(quoted[:2])


def block(lines: list[str]) -> str:
    """Lines of fixed-width text, as they are, without the indentation that all of them have."""
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    by = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return "```\n" + "\n".join(l[by:].rstrip() for l in lines) + "\n```"


def parameters(text: str) -> tuple[str, dict[str, str]]:
    """kernel-parameters.txt is one long piece of fixed-width text. Here every parameter gets a heading with its name, and
    below it the lines of the file as they are. Forms of one parameter (mem=nn, mem=nopentium) and parameters that share
    one description stay together. Also gives the place of every heading in upstream's page."""
    entries: list[tuple[list[str], list[str]]] = []   # (names, lines)
    before: list[str] = []
    joins = False   # the last line was a name without a description, so the next name belongs to the same entry
    for line in text.expandtabs(8).split("\n"):
        m = re.match(r" {8}(?![ (])(\S+)(.*)$", line)
        if m and entries and (joins or base(m[1]) == base(entries[-1][0][-1])):
            entries[-1][0].append(m[1])
            entries[-1][1].append(line)
        elif m:
            entries.append(([m[1]], [line]))
        else:
            (entries[-1][1] if entries else before).append(line)
        joins = bool(m) and not re.sub(r"^\s*(\[[^\]]*\])?\s*", "", m[2])
    out, places = [block(before)] if any(l.strip() for l in before) else [], {}
    for names, lines in entries:
        shown = list(dict.fromkeys(base(n) + ("=" if "=" in n else "") for n in names))
        out.append("## " + ", ".join(f"`{n}`" for n in shown) + "\n\n" + block(lines))
        places[", ".join(shown).replace("*", "")] = place(*" ".join(lines).split()[:2])   # the heading as common.py passes it
    return "\n\n".join(out), places


def base(name: str) -> str:
    """The name of a parameter without the value that the list writes behind it: crashkernel of crashkernel=size[KMG],high."""
    return re.match(r"[^=\[]*", name)[0] or name


def devices(text: str) -> tuple[str, dict[str, str]]:
    """devices.txt, the list of device numbers, is fixed-width text too: every major number gets a heading."""
    entries: list[tuple[str, list[str]]] = []
    before: list[str] = []
    places = {}
    for line in text.expandtabs(8).split("\n"):
        m = re.match(r" {0,3}(\d+(?:-\d+)?)(?:\s+(char|block))?(?:\s+(\S.*))?$", line)
        if m:
            title = " ".join(filter(None, (m[1], m[2]))) + (": " + " ".join(m[3].split()) if m[3] else "")
            entries.append((title, [line]))
            places[title.replace("*", "").replace("`", "")] = place(" ".join(filter(None, (m[1], m[2]))), (m[3] or "").split(" ")[0])
        else:
            (entries[-1][1] if entries else before).append(line)
    out = [block(before)] if any(l.strip() for l in before) else []
    return "\n\n".join(out + [f"## {title}\n\n{block(lines)}" for title, lines in entries]), places


LISTS = {"kernel-parameters.txt": parameters, "devices.txt": devices}


def main() -> None:
    release = version()
    src = git_source("linux", "https://github.com/torvalds/linux.git", f"v{release}",
                     [*(f"/Documentation/{f}/" for f in FOLDERS), "/COPYING", "/LICENSES/"])
    base = f"https://www.kernel.org/doc/html/v{release}"
    docs = src.path / "Documentation"
    upstream = set(run("git", "ls-tree", "-r", "--name-only", "HEAD", "Documentation/", cwd=src.path).split("\n"))
    sphinx = Sphinx(docs, src.path)
    sphinx.add(sorted(f for folder in FOLDERS for f in (docs / folder).rglob("*.rst") if not only_generated(f)))
    sphinx.outside = lambda name: f"{base}/{name}.html" if f"Documentation/{name}.rst" in upstream else None
    sphinx.picture = lambda path: f"https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/plain/{path.relative_to(src.path).as_posix()}?h=v{release}"
    for kind, what in GENERATED.items():
        sphinx.directives[kind] = lambda arg, options, content, what=what: [f"[{what.format(arg)}, not in this copy]"]
    lists: list[Path] = []      # the long lists that a page includes as fixed-width text
    places: dict[str, str] = {}
    sphinx.on_include = lambda path, options: (lists.append(path), [f"NIXLIBLIST{len(lists) - 1}"])[1] if path.name in LISTS else None

    def paths(e: dict, name: str) -> object:
        """The kernel's documentation names other documents by their path in the source tree: that becomes a link."""
        if e["t"] == "Para" and len(e["c"]) == 1 and e["c"][0]["t"] == "Str" and (m := re.fullmatch(r"NIXLIBLIST(\d+)", e["c"][0]["c"])):
            text, found = LISTS[lists[int(m[1])].name](lists[int(m[1])].read_text(encoding="utf-8"))
            places.update(found)
            return el("RawBlock", ["markdown", text])
        if e["t"] != "Str" or "Documentation/" not in e["c"]:
            return None
        out = []
        for i, piece in enumerate(re.split(r"(Documentation/[\w\-./+]*[\w\-+]\.rst)", e["c"])):
            doc = piece.removeprefix("Documentation/").removesuffix(".rst")
            url = f"nixlib:{doc}" if doc in sphinx.pages else sphinx.outside(doc)
            if i % 2 and url and doc != name:
                out.append(el("Link", [NO_ATTR, [el("Str", piece)], [url, ""]]))
            elif piece:
                out.append(el("Str", piece))
        return out

    sphinx.change = paths
    sphinx.scan()
    source = Source(
        id="linux-kernel-docs", name="Linux kernel documentation", homepage=f"{base}/", license="GPL-2.0-only", kind="linux", official=True,
        description=f"The documentation of Linux {release} for administrators: the kernel's command-line parameters, sysctl settings, "
                    "hardware vulnerabilities, device mapper, memory management, power management and the file systems.",
        attribution="The kernel development community",
        changes="Converted from reStructuredText to Markdown: Sphinx directives worked out, references between the documents turned into links, "
                "tables with nested content flattened, pictures replaced by links. The list of kernel parameters got a heading per parameter and the "
                "list of device numbers a heading per number, with the text below each heading as upstream has it. "
                "Every page starts with its title as its only top heading: further top headings of a document are one level lower. "
                "Front matter added. The text itself is unchanged.")
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0)
    failed = []
    anchors = Anchors(sphinx_id)
    with collect(source, checkout=src, license_files=["COPYING", "LICENSES/preferred/GPL-2.0", "LICENSES/dual/CC-BY-4.0", "LICENSES/preferred/MIT"],
                 anchor=anchors) as c:
        for name in sorted(sphinx.pages)[: limit or None]:
            places.clear()
            del lists[:]
            try:
                title, body = sphinx.markdown(name)
            except RuntimeError as e:
                failed.append(f"{name}: {str(e)[-300:]}")
                continue
            upstream_anchor = sphinx.anchor(name)
            anchors.page(body, lambda heading: places.get(heading) or upstream_anchor(heading))
            licences = dict.fromkeys(licence(f) for f in (sphinx.pages[name], *sphinx.included[name], *lists))
            c.page(name, title=title, body=body, url=f"{base}/{name}.html", license=" AND ".join(f"({l})" if " OR " in l and len(licences) > 1 else l for l in licences))
    for problem in (*failed, *(f"not found: {m}" for m in sorted(sphinx.missing))):
        print(problem, file=sys.stderr)


if __name__ == "__main__":
    main()
