---
title: "programs.corectrl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.corectrl"
license: "MIT"
options: 2
---

# programs.corectrl

## `programs.corectrl.enable`

Whether to enable CoreCtrl, a tool to overclock amd graphics cards and processors. Add your user to the corectrl group to run corectrl without needing to enter your password .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/corectrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/corectrl.nix)

## `programs.corectrl.package`

The corectrl package to use. Useful for overriding the configuration options used for the package.

**Type:** `package`

**Default:**

```nix
pkgs.corectrl
```

**Declared in:** [nixos/modules/hardware/corectrl.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/corectrl.nix)
