#!/usr/bin/env python3
"""UWSM: the Universal Wayland Session Manager, at the version in the pinned Nixpkgs."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo, packaged  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    version = packaged("uwsm")
    repo = Repo("uwsm", "Vladimir-csp/uwsm", branch="master", release=f"v{version}" if version else "")
    repo.add("README.md")
    source = Source(id="uwsm", name="UWSM", homepage="https://github.com/Vladimir-csp/uwsm", license="MIT", kind="desktop", official=True,
                    description="Universal Wayland Session Manager: starting a Wayland compositor (Hyprland, Sway, niri, labwc) as a systemd user session, with environment handling, XDG autostart and applications as units. " + repo.describes(version),
                    attribution="Vladimir-csp and the uwsm contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
