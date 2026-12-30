#!/usr/bin/env python3
"""flake-parts: the module system for flakes."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("flake-parts", "hercules-ci/flake-parts", branch="main")
    # The guides and the list of options are on flake.parts, whose source has no licence: see catalog/elsewhere.json
    repo.add("README.md", "ChangeLog.md", title=lambda f: "Changelog" if f == "ChangeLog.md" else "")
    source = Source(id="flake-parts", name="flake-parts", homepage="https://flake.parts", license="MIT", kind="ecosystem", official=True,
                    description="The module system for flakes: what flake-parts is, how to start with it, and its changelog. The guides and the list of options are only on flake.parts.",
                    attribution="Hercules CI and the flake-parts contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
