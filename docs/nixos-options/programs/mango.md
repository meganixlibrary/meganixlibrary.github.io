---
title: "programs.mango"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.mango"
license: "MIT"
options: 2
---

# programs.mango

## `programs.mango.enable`

Whether to enable Mango, a Wayland compositor based on dwl and scenefx.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/mango.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/mango.nix)

## `programs.mango.package`

The mango package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mango
```

**Example:**

```nix
pkgs.mango.override { enableXWayland = false; }
```

**Declared in:** [nixos/modules/programs/wayland/mango.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/mango.nix)
