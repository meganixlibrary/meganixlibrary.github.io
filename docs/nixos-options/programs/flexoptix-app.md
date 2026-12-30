---
title: "programs.flexoptix-app"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.flexoptix-app"
license: "MIT"
options: 2
---

# programs.flexoptix-app

## `programs.flexoptix-app.enable`

Whether to enable FLEXOPTIX app + udev rules.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/flexoptix-app.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/flexoptix-app.nix)

## `programs.flexoptix-app.package`

The flexoptix-app package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flexoptix-app
```

**Declared in:** [nixos/modules/programs/flexoptix-app.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/flexoptix-app.nix)
