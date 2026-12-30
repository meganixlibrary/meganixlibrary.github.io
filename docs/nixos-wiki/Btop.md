---
title: "Btop"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Btop"
license: "MIT"
updated: "2026-11-08"
revision: 35367
categories: ["System Monitor", "TUI Applications"]
---

# Btop

[btop](https://github.com/aristocratos/btop) is a very popular system monitor application, it is the third iteration of the program which initially started as [bashtop](https://github.com/aristocratos/bashtop) before [bpytop](https://github.com/aristocratos/bpytop) before finally btop. It is currently written in C++.

When using btop on any system with binaries in the Nix store the processes show the full hash which can clutter the screen, there exist patches which you can apply to btop to trim the paths and improve readability. You can find one such example created by [NotAShelf](https://github.com/NotAShelf/nyxexprs/blob/main/pkgs/btop/patches/normalize_processes.patch). For information on how to apply it to your system read [Overlays#Adding_patches](Overlays.md#adding-patches).
