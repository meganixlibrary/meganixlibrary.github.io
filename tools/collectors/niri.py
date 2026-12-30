#!/usr/bin/env python3
"""niri: the documentation of the scrollable-tiling Wayland compositor, at the version in the pinned Nixpkgs."""
import re
from urllib.parse import quote
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo, packaged  # noqa: E402
from common import Source  # noqa: E402

SITE = "https://niri-wm.github.io/niri/"
HYPHEN = chr(0x2010)       # in the name of a wiki file a hyphen is a space, and this character is a hyphen


def name(f: str) -> str:
    return f.removeprefix("docs/wiki/").removesuffix(".md")


def main() -> None:
    version = packaged("niri")
    repo = Repo("niri-wm", "niri-wm/niri", branch="main", release=f"v{version}" if version else "", flavour="mkdocs", root="docs/wiki")
    repo.add("README.md")
    # _Sidebar.md is the menu, README.md two lines of welcome, Configuration:-Overview.md a note that the page has moved.
    # The site shows the newest niri, so the pages of a release point to the files of that release on GitHub.
    repo.add("docs/wiki/*.md", skip=["docs/wiki/_Sidebar.md", "docs/wiki/README.md", "docs/wiki/Configuration:-Overview.md"],
             path=lambda f: name(f).replace(":-", "-").replace(HYPHEN, "-"),
             title=lambda f: name(f).replace("-", " ").replace(HYPHEN, "-"),
             url=None if repo.release else lambda f: SITE + quote(name(f)) + ".html")

    def before(page, text: str) -> str:
        # the site shows these as a small badge after the name of a setting
        return re.sub(r"<sup>((?:Since|Until): [^<]*)</sup>", r"(\1)", text)
    repo.before = before
    repo.changes = "Titles are made from the file names, as the site does. The small 'Since' and 'Until' marks are written as (Since: version)."
    source = Source(id="niri", name="niri", homepage=SITE, license="GPL-3.0-or-later", kind="desktop", official=True,
                    description="The scrollable-tiling Wayland compositor niri: getting started, every section of the configuration (input, outputs, key bindings, layout, window rules, animations), IPC, screencasting, Xwayland, NVIDIA, FAQ. " + repo.describes(version),
                    attribution="Ivan Molodetskikh and the niri contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
