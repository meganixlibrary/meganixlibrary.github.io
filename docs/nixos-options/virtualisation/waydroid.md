---
title: "virtualisation.waydroid"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.waydroid"
license: "MIT"
options: 2
---

# virtualisation.waydroid

## `virtualisation.waydroid.enable`

Whether to enable Waydroid.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/waydroid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waydroid.nix)

## `virtualisation.waydroid.package`

The waydroid package to use.

**Type:** `package`

**Default:**

```nix
if config.networking.nftables.enable then pkgs.waydroid-nftables else pkgs.waydroid
```

**Declared in:** [nixos/modules/virtualisation/waydroid.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/waydroid.nix)
