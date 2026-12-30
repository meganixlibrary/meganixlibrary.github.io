---
title: "FAQ/Cannot Find Package"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/FAQ/Cannot_Find_Package"
license: "MIT"
updated: "2025-04-17"
revision: 21245
aliases: ["FAQ/notfound"]
---

# FAQ/Cannot Find Package

## I cannot find $package when running `nix-env -qaP` even with channels configured

Not all packages are listed. Packages may not be listed because:

- the package is unfree, like e.g. *unrar* and *teamspeak_client*; see [Unfree software](../Unfree_software.md) for more information
- the package is part of an attribute set and `nix-env` doesn't recurse into this set (see *pkgs.recurseIntoAttrs*), use `nix-env -qaP -A haskellPackages` for listing these entries
