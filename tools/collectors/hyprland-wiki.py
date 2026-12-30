#!/usr/bin/env python3
"""The Hyprland wiki, as it was at the Hyprland release that the pinned Nixpkgs has."""
import posixpath
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402
from _repo import Doc, front_matter  # noqa: E402
from common import PINS, nixpkgs  # noqa: E402

# The wiki has no tag or branch per release. Its site keeps a copy per release, and the commit that adds a release
# to the list of versions (config.toml) is the wiki of that release.
WIKI_AT = {"0.57": "d8e780c65dbb7b903b104b7739f3970d27c98b62"}      # "version: add 0.57.0"


def main() -> None:
    version = re.search(r'\bversion = "(\d+\.\d+)(\.\d+)?"', (nixpkgs().path / "pkgs/by-name/hy/hyprland/package.nix").read_text())
    series, full = version[1], version[1] + (version[2] or "")
    pinned = series in WIKI_AT
    repo = Repo("hyprland-wiki", "hyprwm/hyprland-wiki", branch="main", ref=WIKI_AT.get(series, ""), flavour="hugo", root="content")
    site = "https://wiki.hypr.land/" + (f"{series}.0/" if pinned else "")
    if pinned:
        newest = re.search(r'list\s*=\s*\[\s*"([\d.]+)"', (repo.checkout.path / "config.toml").read_text())[1]
        assert newest == f"{series}.0", f"the wiki at {WIKI_AT[series][:12]} is the one of {newest}, not of {series}.0"

    def route(file: str) -> str:
        name = file.removeprefix("content/").removesuffix(".md")
        return "/" + (posixpath.dirname(name) if posixpath.basename(name) == "_index" else name)

    # version-selector.md is a list of links to the copies of the site for other releases
    repo.add("content/**/*.md", skip=["content/version-selector.md"], route=route,
             path=lambda f: f.removeprefix("content/").removesuffix(".md"), url=lambda f: site + (route(f).strip("/") + "/").lstrip("/"))

    def subpages(doc: Doc, given: dict[str, str]) -> str:
        """{{< subpage_list >}}: the pages one level below a section, in the order of the site."""
        found = []
        for d in repo.docs:
            if d is not doc and posixpath.dirname(d.route.rstrip("/")) == doc.route.rstrip("/"):
                meta = front_matter((repo.checkout.path / d.file).read_text(encoding="utf-8"))[0]
                weight = int(meta.get("weight") or 0)
                found.append((weight == 0, weight, meta.get("title", d.route), d.route))
        return "\n".join(f"- [{title}]({r}/)" for _, _, title, r in sorted(found))
    repo.shortcodes["subpage_list"] = subpages
    repo.changes = "The lists of sub-pages that the site makes are written out as lists of links."

    source = Source(id="hyprland-wiki", name="Hyprland Wiki", homepage=site, license="BSD-3-Clause", kind="desktop", official=True,
                    description=(f"The Hyprland wiki as it was when Hyprland {series}.0 came out (NixOS {PINS['release']} has Hyprland {full}): " if pinned else
                                 f"The Hyprland wiki for the newest Hyprland from git, which is newer than the Hyprland {full} of NixOS {PINS['release']}: ")
                    + "configuration, binds, dispatchers, window rules, monitors, layouts, the hypr* tools (hyprlock, hypridle, hyprpaper), plugins, Nix and NVIDIA.",
                    attribution="vaxerski and the contributors of the Hyprland wiki")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
