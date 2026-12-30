---
title: "programs.ghidra"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.ghidra"
license: "MIT"
options: 3
---

# programs.ghidra

## `programs.ghidra.enable`

Whether to enable Ghidra, a software reverse engineering (SRE) suite of tools.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/ghidra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ghidra.nix)

## `programs.ghidra.package`

The ghidra package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ghidra
```

**Example:**

```nix
ghidra-bin
```

**Declared in:** [nixos/modules/programs/ghidra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ghidra.nix)

## `programs.ghidra.gdb`

Whether to add to gdbinit the python modules required to make Ghidra's debugger work.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/ghidra.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/ghidra.nix)
