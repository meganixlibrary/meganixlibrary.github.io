---
title: "programs.wayvnc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.wayvnc"
license: "MIT"
options: 2
---

# programs.wayvnc

## `programs.wayvnc.enable`

Whether to enable wayvnc, VNC server for wlroots based Wayland compositors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/wayvnc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/wayvnc.nix)

## `programs.wayvnc.package`

The wayvnc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wayvnc
```

**Declared in:** [nixos/modules/programs/wayland/wayvnc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/wayvnc.nix)
