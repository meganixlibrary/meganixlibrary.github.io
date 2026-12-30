---
title: "programs.k40-whisperer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.k40-whisperer"
license: "MIT"
options: 3
---

# programs.k40-whisperer

## `programs.k40-whisperer.enable`

Whether to enable K40-Whisperer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/k40-whisperer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/k40-whisperer.nix)

## `programs.k40-whisperer.package`

The k40-whisperer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.k40-whisperer
```

**Declared in:** [nixos/modules/programs/k40-whisperer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/k40-whisperer.nix)

## `programs.k40-whisperer.group`

Group assigned to the device when connected.

**Type:** `string`

**Default:**

```nix
"k40"
```

**Declared in:** [nixos/modules/programs/k40-whisperer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/k40-whisperer.nix)
