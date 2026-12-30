"""systemd at the version that the pinned Nixpkgs ships: one checkout for its manual pages and for its documents."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import Checkout, git_source, nixpkgs  # noqa: E402

UPSTREAM = "https://github.com/systemd/systemd.git"
FOLDERS = ["/man/", "/docs/", "/LICENSES/", "/LICENSE*", "/README*", "/meson*"]
ATTRIBUTION = "The systemd project and its contributors"


def checkout() -> tuple[Checkout, str]:
    """The checkout and the version, such as 257.5."""
    package = (nixpkgs().path / "pkgs/os-specific/linux/systemd/default.nix").read_text(encoding="utf-8")
    version = re.search(r'^\s*version = "([0-9][^"]*)";', package, re.M)[1]
    return git_source("systemd", UPSTREAM, f"v{version}", FOLDERS), version
