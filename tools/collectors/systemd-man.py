#!/usr/bin/env python3
"""systemd: every manual page, from the DocBook files in man/ of the version that the pinned Nixpkgs ships."""
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Source, collect, headings  # noqa: E402
from _docbook_refentry import Folder, Page  # noqa: E402
from _part_anchors import Anchors  # noqa: E402
from _systemd import ATTRIBUTION, checkout  # noqa: E402

MAN_PAGES = {  # where upstream's own pages point to for the manual pages of other projects (man/custom-html.xsl)
    "man-pages": "https://man7.org/linux/man-pages/man{v}/{t}.{v}.html",
    "die-net": "http://linux.die.net/man/{v}/{t}",
    "mankier": "https://www.mankier.com/{v}/{t}",
    "archlinux": "https://man.archlinux.org/man/{t}.{v}.en.html",
    "debian": "https://manpages.debian.org/unstable/{t}/{t}.{v}.en.html",
    "freebsd": "https://www.freebsd.org/cgi/man.cgi?{t}%28{v}%29",
    "dbus": "https://dbus.freedesktop.org/doc/{t}.{v}.html",
    "openssl": "https://docs.openssl.org/master/man{v}/{t}",
}
GENERATED = ("systemd.directives", "systemd.index")  # made by a script of upstream's build, not in man/ as a page


def build_values(src: Path) -> dict[str, object]:
    """What upstream's build knows when it fills in the pages, with every option of meson_options.txt at its default."""
    options: dict[str, object] = {}
    for m in re.finditer(r"^option\('([^']+)',\s*type\s*:\s*'(\w+)'(.*?)\)$", (src / "meson_options.txt").read_text(encoding="utf-8"), re.M | re.S):
        value = re.search(r"\bvalue\s*:\s*(?:'([^']*)'|(\w+))", m[3])
        first = re.search(r"\bchoices\s*:\s*\[\s*'([^']*)'", m[3])
        if m[2] == "boolean":
            options[m[1]] = not value or value[2] != "false"
        elif m[2] == "integer":
            options[m[1]] = int(value[2], 0) if value else 0
        else:
            options[m[1]] = value[1] if value and value[1] is not None else first[1] if first and m[2] == "combo" else ""
    prefix = re.search(r"'prefix=([^']+)'", (src / "meson.build").read_text(encoding="utf-8"))[1]
    lib = f"{prefix}/lib/systemd"
    return {
        "MOUNT_PATH": options["mount-path"] or f"{prefix}/bin/mount",
        "UMOUNT_PATH": options["umount-path"] or f"{prefix}/bin/umount",
        "SYSTEM_GENERATOR_DIR": f"{lib}/system-generators",
        "USER_GENERATOR_DIR": f"{lib}/user-generators",
        "SYSTEM_ENV_GENERATOR_DIR": f"{lib}/system-environment-generators",
        "USER_ENV_GENERATOR_DIR": f"{lib}/user-environment-generators",
        "CERTIFICATE_ROOT": options["certificate-root"],
        "FALLBACK_HOSTNAME": options["fallback-hostname"],
        "MEMORY_ACCOUNTING_DEFAULT": options["memory-accounting-default"],
        "KILL_USER_PROCESSES": options["default-kill-user-processes"],
        "JOURNAL_STORAGE_DEFAULT": options["journal-storage-default"],
        "DEBUGTTY": options["debug-tty"],
        "HIGH_RLIMIT_NOFILE": 512 * 1024,
        "DEFAULT_DNSSEC_MODE_STR": options["default-dnssec"],
        "DEFAULT_DNS_OVER_TLS_MODE_STR": options["default-dns-over-tls"],
        "FALLBACK_DEFAULT_TARGET": options["fallback-default-target"],
        "DEFAULT_TIMEOUT_SEC": options["default-timeout-sec"],
        "DEFAULT_USER_TIMEOUT_SEC": options["default-user-timeout-sec"],
        "SYSTEMD_DEFAULT_KEYMAP": options["default-keymap"],
    }


def entities(src: Path) -> dict[str, str]:
    """man/custom-entities.ent.in with its {{...}} worked out."""
    values, out = build_values(src), {}
    for name, text in re.findall(r'<!ENTITY\s+(\w+)\s+"([^"]*)">', (src / "man/custom-entities.ent.in").read_text(encoding="utf-8")):
        text = re.sub(r"\{\{\s*'(\w+)' if (\w+) else '(\w+)'\s*\}\}", lambda m: m[1] if values[m[2]] else m[3], text)
        out[name] = re.sub(r"\{\{\s*(\w+)\s*\}\}", lambda m: str(values[m[1]]), text)
    return out


def volume_of(root) -> str:
    return root.find("refmeta/manvolnum").text.strip()


def main() -> None:
    src, version = checkout()
    base = f"https://www.freedesktop.org/software/systemd/man/{version.split('.')[0]}"
    folder = Folder(src.path / "man", entities(src.path))
    pages, keys = [], {}
    for f in sorted((src.path / "man").glob("*.xml")):
        name = folder.raw(f.name).find("refmeta/refentrytitle") if folder.raw(f.name).tag == "refentry" else None
        if name is None or name.text in GENERATED:   # a snippet that pages include, or the frame of a generated page
            continue
        root, texts = folder.page(f.name)
        page = Page(root, lambda title, volume, project, url, own=f"{name.text}.{volume_of(root)}": link(own, title, volume, project, url))
        pages.append((f.stem, page, texts))
        for name in (page.name, *page.names):
            keys.setdefault(f"{name}.{page.volume}", f"{page.name}.{page.volume}")

    def link(own: str, title: str, volume: str, project: str, url: str) -> str | None:
        if not project and f"{title}.{volume}" in keys:
            target = keys[f"{title}.{volume}"]
            return f"nixlib:{target}" if target != own else None   # a page that names itself: plain text
        if project == "url":
            return url or None
        if project in MAN_PAGES:
            return MAN_PAGES[project].format(t=title, v=volume)
        if not project and volume in ("2", "4"):
            return MAN_PAGES["man-pages"].format(t=title, v=volume)
        return f"{base}/{title}.html" if not project and title in GENERATED else None

    anchors = Anchors(lambda heading: "")   # upstream's anchors of the headings, for the parts of long pages

    source = Source(
        id="systemd-man", name="systemd manual pages", homepage=f"{base}/", license="LGPL-2.1-or-later AND MIT-0", kind="linux", official=True,
        description=f"Every manual page of systemd {version}: the settings of unit files, the commands, the services and their configuration files, the library and the D-Bus interfaces.",
        attribution=ATTRIBUTION,
        changes="Converted from DocBook to Markdown: the snippets and example files that a page includes are worked in, the values that the build fills in "
                "are upstream's defaults, references between manual pages are links, and the name of every option and directive is a heading. "
                "Front matter added. The text itself is unchanged.")
    limit = int(os.environ.get("NIXLIB_LIMIT") or 0)
    unknown: dict[str, int] = {}
    with collect(source, checkout=src, license_files=["LICENSES/README.md", "LICENSE.LGPL2.1", "LICENSES/MIT-0.txt"], anchor=anchors) as c:
        for stem, page, texts in pages[:limit or None]:
            title = f"{page.name}({page.volume})"
            body = f"# {title}\n\n{page.markdown()}"
            assert len(headings(body)) == len(page.ids) + 1, f"{stem}: {len(headings(body)) - 1} headings, {len(page.ids)} anchors"
            anchors.page(body, anchors=page.ids)
            # the example files of man/ are MIT-0 (LICENSES/README.md); one that says something else keeps the licence of the pages
            examples = [t for t in texts if "LGPL-2.1-or-later" not in (src.path / "man" / t).read_text(encoding="utf-8")[:300]]
            c.page(f"{page.name}.{page.volume}", title=title, body=body, url=f"{base}/{stem}.html", summary=page.purpose,
                   license="LGPL-2.1-or-later AND MIT-0" if examples else "LGPL-2.1-or-later")
            for tag, n in page.unknown.items():
                unknown[tag] = unknown.get(tag, 0) + n
    if folder.missing:
        print("included but not in man/:", *sorted(folder.missing), file=sys.stderr)
    if unknown:
        print("elements without a rule, kept as plain text:", dict(sorted(unknown.items())), file=sys.stderr)


if __name__ == "__main__":
    main()
