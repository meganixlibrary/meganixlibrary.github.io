---
title: "programs.wshowkeys"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.wshowkeys"
license: "MIT"
options: 2
---

# programs.wshowkeys

## `programs.wshowkeys.enable`

Whether to enable wshowkeys (displays keypresses on screen on supported Wayland compositors). It requires root permissions to read input events, but these permissions are dropped after startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wshowkeys.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wshowkeys.nix)

## `programs.wshowkeys.package`

The wshowkeys package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wshowkeys
```

**Declared in:** [nixos/modules/programs/wshowkeys.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wshowkeys.nix)
