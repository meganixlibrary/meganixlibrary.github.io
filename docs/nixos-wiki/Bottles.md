---
title: "Bottles"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Bottles"
license: "MIT"
updated: "2026-08-24"
revision: 34542
categories: ["Applications", "Gaming"]
---

# Bottles

[Bottles](https://usebottles.com/) is an open source application that lets you manage your [Wine](Wine.md) or Proton prefixes, and run Windows software within those prefixes.

## Installation

Simply [install](Adding_programs_to_PATH.md) the `bottles` package:

```nix
environment.systemPackages = with pkgs; [
  bottles
];
```

You will get a warning that bottles is only supported in sandboxed environments at first start of bottles. To get rid of this warning, use the code below instead. For reasoning and explanation see [this GitHub issue](https://github.com/NixOS/nixpkgs/issues/384555).

```nix
environment.systemPackages = with pkgs; [
  (bottles.override { removeWarningPopup = true; })
];
```

### Home Manager

Add the package to your [`home.packages`](https://home-manager-options.extranix.com/?release=master&query=home.packages):

```nix
home.packages = with pkgs; [
  bottles
];
```
