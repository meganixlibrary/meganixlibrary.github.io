---
title: "programs.coolercontrol"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.coolercontrol"
license: "MIT"
options: 2
---

# programs.coolercontrol

## `programs.coolercontrol.enable`

Whether to enable CoolerControl GUI & its background services.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/coolercontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/coolercontrol.nix)

## `programs.coolercontrol.plugins.enable`

Whether to enable support for CoolerControl service plugins.

Declares the `cc-plugin-user` system user and group that unprivileged plugins run as. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/coolercontrol.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/coolercontrol.nix)
