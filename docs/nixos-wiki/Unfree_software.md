---
title: "Unfree software"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Unfree_software"
license: "MIT"
updated: "2026-04-21"
revision: 31162
categories: ["Software", "Nixpkgs"]
aliases: ["FAQ/How can I install a proprietary or unfree package?", "FAQ/unfree", "How can I install a proprietary or unfree package?", "Unfree Software"]
---

# Unfree software

> **This article or section needs to be expanded.**

Unfree software refers to software that has restrictive licensing on modification and/or redistribution. This type of software cannot be freely provided or distributed in an official capacity, which means that unfree software is neither built by [Hydra](Hydra.md), nor cached on the official [binary cache](Binary_Cache.md). Despite this, Nixpkgs offers a very large collection of unfree software as derivations, however they cannot be used by default without configuring Nixpkgs and opting in to unfree software usage.

[Nixpkgs manual on allowing unfree packages](https://nixos.org/manual/nixpkgs/stable/#sec-allow-unfree)

## Allowing unfree software

By default, nix will refuse to evaluate any [derivation](Derivations.md) containing unfree software, prompting the user to read the manual for more details. This behaviour can be configured in different ways depending on the context of the derivation.

### Unfree software in Flakes

For allowing unfree software in a flake-based config, see: [Flakes#Enable_unfree_software](Flakes.md#enable-unfree-software).

### Unfree software using Home Manager

Depending on your [Home Manager](Home_Manager.md) installation, there are multiple ways to allow unfree software.

#### Standalone Home Manager

If your Home Manager configuration isn't integrated into your [NixOS](NixOS.md) configuration (i.e. you switch generations using `home-manager switch` and not by rebuilding the whole system), then you may allow unfree software by setting the nixpkgs option in your config:

`home.nix`
```nix
{ ... }:
{
  ...
  nixpkgs.config.allowUnfree = true;
}
```
