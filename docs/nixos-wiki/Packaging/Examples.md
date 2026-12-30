---
title: "Packaging/Examples"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Packaging/Examples"
license: "MIT"
updated: "2020-04-30"
revision: 7562
categories: ["Nixpkgs"]
aliases: ["Packaging Examples"]
---

# Packaging/Examples

This page lists packages with unusual build steps or exemplary idioms that can be used as guidance for packaging.\
If enough packages using the same idiom are collected here, this list could be used for factoring them out.\
Please add any that you feel belong here.

Java with a native launcher: [Minecraft](https://github.com/NixOS/nixpkgs/blob/master/pkgs/games/minecraft/default.nix)

from the ChromiumOS repository: [crosvm](https://github.com/NixOS/nixpkgs/blob/master/pkgs/applications/virtualization/crosvm/default.nix)

GTK Application: [mousetweaks](https://github.com/NixOS/nixpkgs/blob/master/pkgs/applications/accessibility/mousetweaks/default.nix)

self-referencing Python: [MMA](https://github.com/NixOS/nixpkgs/blob/master/pkgs/applications/audio/MMA/default.nix)

multiple, dependent builds: [audacious](https://github.com/NixOS/nixpkgs/blob/master/pkgs/applications/audio/audacious/default.nix)

## See also

- [Packaging/Binaries](Binaries.md)
- [Packaging/Python](Python.md)
- [Packaging/Ruby](Ruby.md)
