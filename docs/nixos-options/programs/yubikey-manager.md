---
title: "programs.yubikey-manager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.yubikey-manager"
license: "MIT"
options: 2
---

# programs.yubikey-manager

## `programs.yubikey-manager.enable`

Whether to enable yubikey-manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/yubikey-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yubikey-manager.nix)

## `programs.yubikey-manager.package`

The yubikey-manager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yubikey-manager
```

**Declared in:** [nixos/modules/programs/yubikey-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/yubikey-manager.nix)
