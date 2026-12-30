---
title: "Ranger"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Ranger"
license: "MIT"
updated: "2024-12-30"
revision: 19343
categories: ["File Manager", "Applications"]
---

# Ranger

[Ranger](https://github.com/ranger/ranger) is a command line file manager with a minimalistic vim-inspired interface.

## Enabling

To use ranger, add it to configuration.nix:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [
    #----=[ File Manager ]=----#
    ranger
    ...
];
```

> **Tip:** In order to affect your NixOS system by your nix-language-specific changes you must first **evaluate** it:
>
> ```shell
> $ nixos-rebuild switch --sudo
> ```

### Adds file glyphs / icon support to Ranger

Follow the instructions in: [ranger_devicons](https://github.com/alexanderjeurissen/ranger_devicons)

You will also need to install [Nerdfonts](Fonts.md).
