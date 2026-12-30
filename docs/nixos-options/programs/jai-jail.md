---
title: "programs.jai-jail"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.jai-jail"
license: "MIT"
options: 2
---

# programs.jai-jail

## `programs.jai-jail.enable`

Whether to enable jai, a sandbox for AI agents.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/jai-jail.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/jai-jail.nix)

## `programs.jai-jail.package`

The jai package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jai-jail
```

**Declared in:** [nixos/modules/programs/jai-jail.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/jai-jail.nix)
