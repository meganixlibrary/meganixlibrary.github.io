---
title: "programs.nexttrace"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nexttrace"
license: "MIT"
options: 2
---

# programs.nexttrace

## `programs.nexttrace.enable`

Whether to enable Nexttrace to the global environment and configure a setcap wrapper for it.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nexttrace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nexttrace.nix)

## `programs.nexttrace.package`

The nexttrace package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nexttrace
```

**Declared in:** [nixos/modules/programs/nexttrace.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nexttrace.nix)
