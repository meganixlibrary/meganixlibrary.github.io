---
title: "services.ringboard"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ringboard"
license: "MIT"
options: 4
---

# services.ringboard

## `services.ringboard.wayland.enable`

Whether to enable Wayland support for Ringboard.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ringboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ringboard.nix)

## `services.ringboard.wayland.package`

The ringboard-wayland package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ringboard-wayland
```

**Declared in:** [nixos/modules/services/misc/ringboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ringboard.nix)

## `services.ringboard.x11.enable`

Whether to enable X11 support for Ringboard.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/ringboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ringboard.nix)

## `services.ringboard.x11.package`

The ringboard package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ringboard
```

**Declared in:** [nixos/modules/services/misc/ringboard.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/ringboard.nix)
