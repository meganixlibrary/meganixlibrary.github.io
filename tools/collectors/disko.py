#!/usr/bin/env python3
"""disko: declarative disk partitioning and formatting for NixOS."""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("disko", "nix-community/disko", branch="master")
    # INDEX.md is only a table of contents; requirements.md and supportmatrix.md say nothing yet but "TODO: Populate this"
    repo.add("README.md", "docs/*.md", skip=["docs/INDEX.md", "docs/requirements.md", "docs/supportmatrix.md"],
             path=lambda f: f.removeprefix("docs/").removesuffix(".md"), title=lambda f: {"docs/upgrade-guide.md": "Upgrade Guide"}.get(f, ""))

    def before(page, text: str) -> str:
        text = re.sub(r"(?m)^\[Documentation Index\]\([^)]*INDEX\.md\)\n", "", text)       # a link back to the table of contents
        if page.doc.file == "docs/quickstart.md":                                         # the name of the project over the real title
            text = re.sub(r"\A# disko - Declarative disk partitioning\n", "", text)
        return text
    repo.before = before
    source = Source(id="disko", name="disko", homepage="https://github.com/nix-community/disko", license="MIT", kind="ecosystem", official=True,
                    description="Declarative disk partitioning and formatting with Nix: quickstart, how-to guides, disko-install, disk images, reference and upgrade guide.",
                    attribution="Nix community projects (the disko contributors)")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
