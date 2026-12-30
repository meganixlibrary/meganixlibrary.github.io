"""What the two Home Manager sources share: the checkout of the release branch, and where upstream's manual has an option."""
from __future__ import annotations

import json

from common import PINS, Checkout, git_source

from _nixbuild import nix_build

SITE = "https://nix-community.github.io/home-manager/"
SETS = (("nix-darwin-opt-", "options/nix-darwin"), ("nixos-opt-", "options/nixos"), ("opt-", "options/home-manager"))   # id prefix, folder on the site
DEEP = ("programs", "services")   # upstream has a page for each program and service, and one for each other first word


def checkout() -> Checkout:
    return git_source("home-manager", "https://github.com/nix-community/home-manager.git", PINS["home-manager"])


def option_url(ident: str) -> str:
    """The page and anchor of an option on upstream's site, from its id such as opt-programs.git.enable; "" for another id.
    This follows docs/mdbook/option_links.py of Home Manager. The anchor only exists when the id is that of an option."""
    for prefix, folder in SETS:
        if ident.startswith(prefix):
            name = ident[len(prefix) :].replace("<", "_").replace(">", "_")
            parts = name.split(".")
            page = parts[:2] if parts[0] in DEEP and len(parts) > 1 else parts[:1]
            return f"{SITE}{folder}/{'/'.join(page)}.html#{prefix}{name}"
    return ""


def options_index(prefix: str) -> str:
    """The first page of one of the three lists of options on upstream's site."""
    return SITE + dict(SETS)[prefix] + "/index.html"


def release_of(src: Checkout) -> dict:
    return json.loads((src.path / "release.json").read_text(encoding="utf-8"))


def built_options(src: Checkout, pkgs: Checkout) -> tuple[dict[str, dict], dict[str, dict]]:
    """The options of Home Manager and those of its NixOS module, as docs/default.nix of the checkout builds them.
    That file is what the flake's docs-json is made of. Its "pkgs" is the pinned Nixpkgs here, not the one of Home Manager's flake.lock."""
    release = release_of(src)
    args = ("--arg", "pkgs", f"import {pkgs.path} {{ config = {{ }}; overlays = [ ]; }}", "--argstr", "release", release["release"],
            "--arg", "isReleaseBranch", json.dumps(bool(release["isReleaseBranch"])))
    home = nix_build(src.path / "docs", "options.json", "home-manager-options", *args) / "share/doc/home-manager/options.json"
    nixos = nix_build(src.path / "docs", "manual.html.home-manager-options.nixos.json", "home-manager-nixos-options", *args) / "share/doc/nixos/options.json"
    return json.loads(home.read_text(encoding="utf-8")), json.loads(nixos.read_text(encoding="utf-8"))
