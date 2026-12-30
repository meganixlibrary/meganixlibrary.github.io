#!/usr/bin/env python3
"""agenix: age-encrypted secrets for NixOS and Home Manager."""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402

SITE = "https://ryantm.github.io/agenix/"


def main() -> None:
    repo = Repo("agenix", "ryantm/agenix", branch="main")
    repo.add("README.md")
    # doc/toc.md is the table of contents of the site, which shows every other file of doc/ as a page of its own
    repo.add("doc/*.md", skip=["doc/toc.md"], path=lambda f: f.removeprefix("doc/").removesuffix(".md"), url=lambda f: SITE + f.removeprefix("doc/").removesuffix(".md") + "/")
    source = Source(id="agenix", name="agenix", homepage=SITE, license="CC0-1.0", kind="ecosystem", official=True,
                    description="Secrets for NixOS and Home Manager, encrypted with age and SSH keys: installation, tutorial, module and command reference, rekeying, threat model.",
                    attribution="Ryan Mulligan and the agenix contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
