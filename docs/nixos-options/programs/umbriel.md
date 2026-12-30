---
title: "programs.umbriel"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.umbriel"
license: "MIT"
options: 3
---

# programs.umbriel

## `programs.umbriel.enable`

Whether to enable Umbriel, a Wayland compositor built on wlroots and SceneFX.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/umbriel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/umbriel.nix)

## `programs.umbriel.package`

The umbriel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.umbriel
```

**Declared in:** [nixos/modules/programs/wayland/umbriel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/umbriel.nix)

## `programs.umbriel.portalPackage`

The xdg-desktop-portal-umbriel package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xdg-desktop-portal-umbriel
```

**Declared in:** [nixos/modules/programs/wayland/umbriel.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/umbriel.nix)
