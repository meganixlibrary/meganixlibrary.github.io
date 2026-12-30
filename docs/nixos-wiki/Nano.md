---
title: "Nano"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Nano"
license: "MIT"
updated: "2026-11-08"
revision: 35360
categories: ["TUI Applications", "Text Editor"]
---

# Nano

[Nano](https://www.nano-editor.org/) is a simple, lightweight command-line text editor. It is a popular choice for quick edits in the terminal.

On NixOS, [`nano`](https://search.nixos.org/packages?show=nano) is installed by default.

## Configuration

System-wide nano configurations are defined through the [`programs.nano.nanorc`](https://search.nixos.org/options?show=programs.nano.nanorc) option. Refer to the [nanorc man page](https://www.nano-editor.org/dist/latest/nanorc.5.html) for a full list of settings.

`/etc/nixos/configuration.nix`
```nix
programs.nano = {
  enable = true;
  nanorc = ''
    set nowrap
    set tabstospaces
    set tabsize 2
  '';
};
```

For a full list of nano module options, see [`programs.nano`](https://search.nixos.org/options?show=programs.nano).
