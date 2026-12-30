---
title: "programs.pmount"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.pmount"
license: "MIT"
options: 2
---

# programs.pmount

## `programs.pmount.enable`

Whether to enable pmount, a tool that allows normal users to mount removable devices without requiring root privileges .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/pmount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/pmount.nix)

## `programs.pmount.package`

The pmount package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pmount
```

**Declared in:** [nixos/modules/programs/pmount.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/pmount.nix)
