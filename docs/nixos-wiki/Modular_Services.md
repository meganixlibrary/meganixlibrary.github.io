---
title: "Modular Services"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Modular_Services"
license: "MIT"
updated: "2026-08-01"
revision: 34117
---

# Modular Services

> **Warning:** Work in progress

Modular Services are a new experimental module system support in Nixpkgs, that aims to expand the module systems (Eg. NixOS, home-manager, nix-darwin, etc) ecosystem with modularity and portability. Modular services is designed to integrate/compose with other modules systems such as NixOS.

## Difference between Traditional Module Systems (such as NixOS) vs Modular Services

Modular services are built for composability, re-usability, are not defined in sets of options, portable. Where as traditional modules are the opposite.

## How to use

- System:

```nix
  system.services.<name> = {
    # Usage inside of the traditional module system like NixOS...
    imports = [ pkgs.example.services.default ];
    example.allowAll = false;
  };
```

- User:

> **Warning:** Not all module systems support this, like for example NixOS.

```nix
  system.user.services.<name> = {
    # Usage inside of the traditional module system like NixOS...
    imports = [ pkgs.example.services.default ];
    example.allowAll = false;
  };
```

## Resources

> **This article or section needs cleanup.** More information is needed.

1. [📖︎ NixOS Modular Services](https://nixos.org/manual/nixos/stable/#modular-services)
2. [🚩︎ Tracking issue](https://github.com/NixOS/nixpkgs/issues/428084)
