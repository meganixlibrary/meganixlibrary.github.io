#!/usr/bin/env python3
"""deploy-rs: deploy NixOS and other profiles from a flake, with rollback."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("deploy-rs", "serokell/deploy-rs", branch="master")
    repo.add("README.md")
    source = Source(id="deploy-rs", name="deploy-rs", homepage="https://github.com/serokell/deploy-rs", license="MPL-2.0", kind="ecosystem", official=True,
                    description="deploy-rs, a tool that deploys NixOS systems and other Nix profiles from a flake to remote machines over SSH, with automatic rollback (magic rollback): usage, the deploy output of a flake, options per node and profile.",
                    attribution="Serokell, Yannik Sander and the deploy-rs contributors")
    repo.collect(source, license_files=["LICENSES/MPL-2.0.txt"])


if __name__ == "__main__":
    main()
