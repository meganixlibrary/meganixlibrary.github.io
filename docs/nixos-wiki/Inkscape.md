---
title: "Inkscape"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Inkscape"
license: "MIT"
updated: "2026-07-16"
revision: 33612
categories: ["Applications"]
---

# Inkscape

[Inkscape](https://inkscape.org) is a graphical editor for vector images.

## Installation

Inkscape can be installed by adding it to the systemPackages:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [
  inkscape
];
```

## Configuration

### Plugins/Extensions

Inkscape supports various plugins, which are packages separately in NixOS.

To install only a subset of the available plugins, use inkscape-with-extensions with an override. The example below installs inkscape with only the inkstitch extension:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [
  (inkscape-with-extensions.override {
    inkscapeExtensions = with inkscape-extensions; [ inkstitch ];
  })
];
```

All plugins can be installed by setting `inkscapeExtensions` to `null`.

Available extensions can be found by [looking them up in nixpkgs](https://search.nixos.org/packages?channel=unstable&from=0&size=50&sort=relevance&type=packages&query=inkscape-extensions)
