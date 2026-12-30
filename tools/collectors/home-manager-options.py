#!/usr/bin/env python3
"""Home Manager options: every option of the release branch, and those of its NixOS module, built from the branch with Nix."""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Source, collect, nixpkgs  # noqa: E402

from _homemanager import SITE, built_options, checkout, option_url, release_of  # noqa: E402
from _optionpages import options_of, write_pages, xml_id  # noqa: E402
from _renderdocs import Dialect, parse, outline  # noqa: E402

NIXOS_MODULE = "Options of Home Manager's NixOS module, which are set in the NixOS configuration."
INTRO = """All {options} options of Home Manager %s, from commit `%s`, on {pages} pages. The options under `home-manager` are those of its NixOS module: they are set in the NixOS configuration, all others in the Home Manager configuration.

- One page for each group of options that belong together. Everything of a program or a service is on one page: the options of `programs.git` are in `programs/git.md`.
- An option is on the page of the longest start of its name that has a page. Parts of a name such as `<name>` and `*` are not in the path. A page that would be too long keeps its start, and its largest parts are in a folder with its name.
- Every option is a heading of the second level with its full name in backticks, so one search for that line finds it:

  ```sh
  grep -rn '^## `programs.git.enable`$' docs/home-manager-options
  ```
- Under the heading, always in this order: the description, **Type**, **Default**, **Example**, **Related packages**, **Declared in**.
"""


def main() -> None:
    src, pkgs = checkout(), nixpkgs()
    release = release_of(src)
    home, nixos = built_options(src, pkgs)
    options = options_of(home) + options_of(nixos, "nixos-opt-")
    of_nixos = {o.name for o in options if o.ident.startswith("nixos-opt-")}
    assert of_nixos and all(n.startswith("home-manager.") for n in of_nixos) and not any(o.loc[0] == "home-manager" for o in options if o.name not in of_nixos)
    revisions = {"nix-community/home-manager": src.revision, "NixOS/nixpkgs": pkgs.revision}

    def declared(d: object) -> tuple[str, str]:
        if not isinstance(d, dict):
            return str(d), ""
        return d["name"].strip("<>"), re.sub(r"^(https://github\.com/([^/]+/[^/]+)/blob/)[^/]+/", lambda m: m[1] + revisions.get(m[2], "HEAD") + "/", d.get("url", ""))

    def url(page) -> str:
        first = page.options[0]
        ident = first.ident[: first.ident.index("opt-") + 4] + ".".join(map(xml_id, first.loc))
        upstream = option_url(ident).split("#")[0]
        covers = len(page.prefix) == (2 if page.prefix[0] in ("programs", "services") else 1) and not page.below
        return upstream if covers else f"{upstream}#{ident}"

    manual = {}   # ids of the manual, for a description that points there
    for f in sorted((src.path / "docs").glob("manual/**/*.md")) + sorted((src.path / "docs").glob("release-notes/*.md")):
        rel = f.relative_to(src.path / "docs")
        page = "index" if rel.as_posix() in ("manual/manual.md", "manual/preface.md") else rel.with_suffix("").as_posix().removeprefix("manual/")
        heads, ids = outline(parse(re.sub(r"^```\{=include=\}.*?^```$", "", f.read_text(encoding="utf-8"), flags=re.M | re.S)))
        for i, n in ids.items():
            manual.setdefault(i, (f"{SITE}{page}.html#{i}", heads[n] if heads else i))
    source = Source(id="home-manager-options", name="Home Manager options", homepage=SITE + "options/home-manager/index.html", license="MIT", kind="home-manager", official=True,
                    description=f"Every option of Home Manager {release['release']} and of its NixOS module, with its description, type, default, example and the file that declares it.",
                    attribution="Home Manager contributors",
                    changes="Made from the options.json that docs/default.nix of the release branch builds, with the pinned Nixpkgs: one page for each group of options, "
                            "descriptions converted from the Markdown of nixos-render-docs to plain Markdown, links between options added; the text itself is unchanged.")
    dialect = Dialect(manpages=json.loads((src.path / "docs/manual/manpage-urls.json").read_text(encoding="utf-8")), anchor=lambda i: manual.get(i))
    with collect(source, checkout=src, license_files=["LICENSE"]) as c:
        write_pages(c, options, dialect=dialect, declared=declared, url=url, heading="Home Manager options",
                    intro=INTRO % (release["release"], src.revision), note=lambda page: NIXOS_MODULE if page.prefix[0] == "home-manager" else "",
                    limit=int(os.environ.get("NIXLIB_LIMIT") or 0))
    if dialect.unknown:
        print(f"links to ids that aren't known: {sorted(dialect.unknown)[:20]}", file=sys.stderr)


if __name__ == "__main__":
    main()
