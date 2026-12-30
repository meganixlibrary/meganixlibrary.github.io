#!/usr/bin/env python3
"""sops-nix: secrets for NixOS and Home Manager, encrypted with sops."""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
from _repo import Repo  # noqa: E402
from common import Source  # noqa: E402


def main() -> None:
    repo = Repo("sops-nix", "Mic92/sops-nix", branch="master")
    repo.add("README.md")

    def before(page, text: str) -> str:
        # The five steps of the usage example are collapsed sections with a bold title, and upstream links to one of them by an id.
        # Markdown can only link to a heading, and under "Usage example" with the sections inside each step, a step is a heading of level 3.
        text = re.sub(r'(?m)^<summary(?:\s+id="([^"]+)")?>\s*<b>(\d+\.[^<\n]*)</b>\s*</summary>[ \t]*$', lambda m: f"### {m[2].strip()}" + (f" {{#{m[1]}}}" if m[1] else ""), text)
        return text.replace("](#Flakes (current recommendation))", "](#flakes-current-recommendation)")       # upstream wrote the heading itself as the anchor
    repo.before = before
    repo.changes = "The titles of the five steps of the usage example, which are collapsed sections upstream, are headings here."
    source = Source(id="sops-nix", name="sops-nix", homepage="https://github.com/Mic92/sops-nix", license="MIT", kind="ecosystem", official=True,
                    description="Secrets in a NixOS or Home Manager configuration, encrypted with sops (age, GPG, cloud keys): setup, key handling, permissions, templates, file formats.",
                    attribution="Jörg Thalheim and the sops-nix contributors")
    repo.collect(source, license_files=["LICENSE"])


if __name__ == "__main__":
    main()
