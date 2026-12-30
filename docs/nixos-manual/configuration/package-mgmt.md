---
title: "Package Management"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-package-management"
license: "MIT"
---

# Package Management

This section describes how to add additional packages to your system. NixOS has two distinct styles of package management:

- *Declarative*, where you declare what packages you want in your `configuration.nix`. Every time you run `nixos-rebuild`, NixOS will ensure that you get a consistent set of binaries corresponding to your specification.

- *Ad hoc*, where you install, upgrade and uninstall packages via the `nix-env` command. This style allows mixing packages from different Nixpkgs versions. It's the only choice for non-root users.

## Contents

- [Declarative Package Management](declarative-packages.md)
- [Customising Packages](customizing-packages.md)
- [Adding Custom Packages](adding-custom-packages.md)
- [Ad-Hoc Package Management](ad-hoc-packages.md)
