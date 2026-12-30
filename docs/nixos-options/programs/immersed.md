---
title: "programs.immersed"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.immersed"
license: "MIT"
options: 3
---

# programs.immersed

## `programs.immersed.enable`

Whether to enable immersed.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/immersed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/immersed.nix)

## `programs.immersed.package`

The immersed package to use.

**Type:** `package`

**Default:**

```nix
pkgs.immersed
```

**Declared in:** [nixos/modules/programs/immersed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/immersed.nix)

## `programs.immersed.openFirewall`

Whether to open firewall ports for Immersed

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/immersed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/immersed.nix)
