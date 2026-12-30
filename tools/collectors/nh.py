#!/usr/bin/env python3
"""nh: the Nix helper, a friendlier nixos-rebuild, home-manager and nix-collect-garbage, at the version in the pinned Nixpkgs."""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo, packaged  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    version = packaged("nh")
    repo = Repo("nh", "nix-community/nh", branch="master", release=f"v{version}" if version else "")
    repo.add("README.md", "docs/*.md", path=lambda f: f.removeprefix("docs/").removesuffix(".md"))

    def before(page, text: str) -> str:
        # The README starts with a centred block of HTML: the name, badges, one line of text and a menu. The name and the line stay.
        head = re.search(r'(?s)<div align="center">.*?</div>', text)
        if not page.doc.file.endswith("README.md") or not head:
            return text
        said = re.search(r"(?s)<h6>(.*?)</h\d>", head[0])
        return text[: head.start()] + "# nh\n\n" + (re.sub(r"<[^>]+>", "", said[1]).strip() if said else "") + "\n" + text[head.end() :]
    repo.before = before
    repo.changes = "The HTML header of the README is replaced by the name and its one line of text."
    source = Source(id="nh", name="nh", homepage="https://github.com/nix-community/nh", license="EUPL-1.2", kind="ecosystem", official=True,
                    description="nh, a command that wraps nixos-rebuild, home-manager and darwin-rebuild with build diffs and confirmation, plus search and garbage collection: usage, configuration, remote builds. " + repo.describes(version),
                    attribution="The nh contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
