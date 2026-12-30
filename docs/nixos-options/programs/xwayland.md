---
title: "programs.xwayland"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.xwayland"
license: "MIT"
options: 3
---

# programs.xwayland

## `programs.xwayland.enable`

Whether to enable Xwayland (an X server for interfacing X11 apps with the Wayland protocol).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/xwayland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xwayland.nix)

## `programs.xwayland.package`

The Xwayland package to use.

**Type:** `absolute path`

**Default:**

```nix
pkgs.xwayland.override (oldArgs: {
  inherit (config.programs.xwayland) defaultFontPath;
})
```

**Declared in:** [nixos/modules/programs/xwayland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xwayland.nix)

## `programs.xwayland.defaultFontPath`

Default font path. Setting this option causes Xwayland to be rebuilt.

**Type:** `string`

**Default:**

```nix
optionalString config.fonts.fontDir.enable "/run/current-system/sw/share/X11/fonts"
```

**Declared in:** [nixos/modules/programs/xwayland.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/xwayland.nix)
