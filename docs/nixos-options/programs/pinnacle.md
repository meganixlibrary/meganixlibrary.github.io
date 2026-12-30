---
title: "programs.pinnacle"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.pinnacle"
license: "MIT"
options: 4
---

# programs.pinnacle

## `programs.pinnacle.enable`

Whether to enable pinnacle.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/pinnacle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/pinnacle.nix)

## `programs.pinnacle.package`

The pinnacle package to use. package containing the pinnacle server binary

**Type:** `package`

**Default:**

```nix
pkgs.pinnacle
```

**Example:**

```nix
pkgs.pinnacle
```

**Declared in:** [nixos/modules/programs/wayland/pinnacle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/pinnacle.nix)

## `programs.pinnacle.withUWSM`

Whether to enable manage the pinnacle session with [UWSM](https://github.com/Vladimir-csp/uwsm) instead of independent systemd services and targets. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/pinnacle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/pinnacle.nix)

## `programs.pinnacle.xdg-portals.enable`

Whether to enable enable xdg-portals for pinnacle.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/pinnacle.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/pinnacle.nix)
