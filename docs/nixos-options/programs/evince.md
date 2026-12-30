---
title: "programs.evince"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.evince"
license: "MIT"
options: 2
---

# programs.evince

## `programs.evince.enable`

Whether to enable Evince, the GNOME document viewer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/evince.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/evince.nix)

## `programs.evince.package`

The evince package to use.

**Type:** `package`

**Default:**

```nix
pkgs.evince
```

**Declared in:** [nixos/modules/programs/evince.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/evince.nix)
