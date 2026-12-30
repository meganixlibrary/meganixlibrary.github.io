---
title: "programs.nvrs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nvrs"
license: "MIT"
options: 3
---

# programs.nvrs

## `programs.nvrs.enable`

Whether to enable nvrs.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nvrs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nvrs.nix)

## `programs.nvrs.package`

The nvrs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nvrs
```

**Declared in:** [nixos/modules/programs/nvrs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nvrs.nix)

## `programs.nvrs.settings`

Configuration written to `$XDG_CONFIG_HOME/nvrs/config.toml`

See <https://nvrs.adamperkowski.dev/configuration.html> for details.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/nvrs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nvrs.nix)
