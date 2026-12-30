#!/usr/bin/env python3
"""NixOS options: every option of the pinned Nixpkgs commit, built from it the way the channel's options.json is."""
import json
import os
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PINS, Source, collect, nixpkgs  # noqa: E402

from _optionpages import nix_build, options_of, write_pages  # noqa: E402
from _renderdocs import Dialect  # noqa: E402

MANUAL = "https://nixos.org/manual/nixos/stable/"
INTRO = """All {options} options of NixOS %s, from Nixpkgs commit `%s`, on {pages} pages.

- One page for each group of options that belong together. Everything of a service or a program is on one page: the options of `services.openssh` are in `services/openssh.md`.
- An option is on the page of the longest start of its name that has a page. Parts of a name such as `<name>` and `*` are not in the path. A page that would be too long keeps its start, and its largest parts are in a folder with its name.
- Every option is a heading of the second level with its full name in backticks, so one search for that line finds it:

  ```sh
  grep -rn '^## `services.openssh.enable`$' docs/nixos-options
  ```
- Under the heading, always in this order: the description, **Type**, **Default**, **Example**, **Related packages**, **Declared in**.
"""


def main() -> None:
    src = nixpkgs()
    # nixos/release.nix is what the channel's jobs are made of; its "options" is the options.json of the channel.
    built = nix_build(src.path / "nixos/release.nix", "options", "nixos-options", "--arg", "stableBranch", "true")
    data = json.loads((built / "share/doc/nixos/options.json").read_text(encoding="utf-8"))
    release = PINS["release"]
    search = f"https://search.nixos.org/options?channel={release}"
    ids = json.loads((src.path / "nixos/doc/manual/redirects.json").read_text(encoding="utf-8"))
    source = Source(id="nixos-options", name="NixOS options", homepage=search, license="MIT", kind="reference", official=True,
                    description=f"Every option of NixOS {release} with its description, type, default, example and the file that declares it.",
                    attribution="Eelco Dolstra and the Nixpkgs/NixOS contributors",
                    changes="Made from options.json, built from the pinned Nixpkgs commit with nixos/release.nix: one page for each group of options, "
                            "descriptions converted from the Markdown of nixos-render-docs to plain Markdown, links between options added; the text itself is unchanged.",
                    upstream="https://github.com/NixOS/nixpkgs.git")
    dialect = Dialect(manpages=json.loads((src.path / "doc/manpage-urls.json").read_text(encoding="utf-8")),
                      anchor=lambda i: (MANUAL + ids[i][0], i) if i in ids else None)
    with collect(source, checkout=src, license_files=["COPYING"]) as c:
        write_pages(c, options_of(data), dialect=dialect,
                    declared=lambda path: (path, f"https://github.com/NixOS/nixpkgs/blob/{src.revision}/{urllib.parse.quote(path)}"),
                    url=lambda page: f"{search}&query={urllib.parse.quote(page.title)}",
                    heading="NixOS options", intro=INTRO % (release, src.revision), limit=int(os.environ.get("NIXLIB_LIMIT") or 0))
    if dialect.unknown:
        print(f"links to ids that aren't known: {sorted(dialect.unknown)[:20]}", file=sys.stderr)


if __name__ == "__main__":
    main()
