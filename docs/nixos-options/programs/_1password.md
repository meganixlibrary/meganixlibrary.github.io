---
title: "programs._1password"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs._1password"
license: "MIT"
options: 2
---

# programs.\_1password

## `programs._1password.enable`

Whether to enable the 1Password CLI tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/\_1password.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/_1password.nix)

## `programs._1password.package`

The 1Password CLI package to use.

**Type:** `package`

**Default:**

```nix
pkgs._1password-cli
```

**Declared in:** [nixos/modules/programs/\_1password.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/_1password.nix)
