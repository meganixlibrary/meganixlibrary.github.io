---
title: "Bash"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Bash"
license: "MIT"
updated: "2026-07-16"
revision: 33614
categories: ["Shell"]
---

# Bash

[Bash](https://www.gnu.org/software/bash/) (Bourne Again SHell) is the default command-line shell on many Linux systems, including NixOS.

## Installation

Bash is included and enabled by default in NixOS.

## Configuration

### NixOS System Configuration

Bash can be configured system-wide using the `programs.bash` module in your `configuration.nix`. Below is an example configuration:

`/etc/nixos/configuration.nix`
```nix
programs.bash = {
  shellAliases = {
    ll = "ls -l";
    rebuild = "sudo nixos-rebuild switch";
  };
};
```

For a complete list of available options, see [`programs.bash`](https://search.nixos.org/options?show=programs.bash).

### Home Manager

Bash can also be configured by [Home Manager](Home_Manager.md). Module options can be looked up at the [Home Manager Option Search](https://home-manager-options.extranix.com/?query=programs.bash&release=master)

## See also

- [Command Shell](Command_Shell.md)
