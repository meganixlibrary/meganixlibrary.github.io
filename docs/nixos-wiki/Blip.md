---
title: "Blip"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Blip"
license: "MIT"
updated: "2026-09-26"
revision: 34773
categories: ["Applications"]
---

# Blip

[Blip](https://blip.net) is a free, fast, and secure file transfer application that allows you to send photos, videos, or entire folders from one device to another without going through a cloud server.

## Blip test

```bash
nix run github:blip-net/nix
```

## Setup

You can add Blip to your system configuration in two ways.

Add the input and the Blip flake module, then rebuild your configuration:

```nix
# Flake inputs
inputs.blip.url = "github:blip-net/nix";

# NixOS configuration
imports = [ blip.nixosModules.default ];
programs.blip.enable = true;
```

Home Manager

```nix
# Flake inputs
inputs.blip.url = "github:blip-net/nix";

# Home Manager configuration
imports = [ blip.homeModules.default ];
programs.blip.enable = true;
```

## Update

```bash
nix flake update blip
```

> **Warning:** If you use a portal other than xdg-desktop-portal-gtk, you should add it.

```nix
xdg.portal = {
    enable = true;
    extraPortals = [ pkgs.xdg-desktop-portal-gtk ];
}
```
