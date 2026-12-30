---
title: "programs.mouse-actions"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.mouse-actions"
license: "MIT"
options: 3
---

# programs.mouse-actions

## `programs.mouse-actions.enable`

Whether to install and set up mouse-actions and it's udev rules.

Note that only users in the "uinput" group will be able to use the package

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/mouse-actions.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mouse-actions.nix)

## `programs.mouse-actions.package`

The mouse-actions package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mouse-actions
```

**Declared in:** [nixos/modules/programs/mouse-actions.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mouse-actions.nix)

## `programs.mouse-actions.autorun`

Whether to start a user service to run mouse-actions on startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/mouse-actions.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/mouse-actions.nix)
