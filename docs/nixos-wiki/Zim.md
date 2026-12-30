---
title: "Zim"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Zim"
license: "MIT"
updated: "2024-06-30"
revision: 13637
categories: ["Applications", "Note taking"]
---

# Zim

> **This article or section needs to be expanded.**

[Zim](https://zim-wiki.org/) is a desktop note-taking application.

## Installation

Zim can be installed from the `zim` package.

## Plugins

Zim [bundles many plugins](https://zim-wiki.org/manual/Plugins.html) by default.

### Installing unbundled plugins

Plugins not included with Zim can be installed into `~/.local/share/zim/plugins`.

For example, here is how you would install the [`zim-auto-linker`](https://github.com/auralluring/zim-auto-linker) plugin with [Home Manager](Home_Manager.md):

```nix
{ pkgs, ... }:
{
  xdg.dataDir."zim/plugins/zim-auto-linker".source = pkgs.fetchFromGitHub {
    owner = "auralluring";
    repo = "zim-auto-linker";
    rev = "abcdefg1234"; # FIXME: replace with actual value
    hash = pkgs.lib.fakeHash; # FIXME: replace with actual value
  };
}
```
