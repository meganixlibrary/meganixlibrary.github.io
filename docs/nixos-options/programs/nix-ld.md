---
title: "programs.nix-ld"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nix-ld"
license: "MIT"
options: 3
---

# programs.nix-ld

## `programs.nix-ld.enable`

Whether to enable nix-ld, Documentation: <https://github.com/nix-community/nix-ld>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nix-ld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-ld.nix)

## `programs.nix-ld.package`

The nix-ld package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nix-ld
```

**Declared in:** [nixos/modules/programs/nix-ld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-ld.nix)

## `programs.nix-ld.libraries`

Libraries that automatically become available to all programs. The default set includes common libraries.

**Type:** `list of package`

**Default:**

```nix
baseLibraries derived from systemd and nix dependencies.
```

**Declared in:** [nixos/modules/programs/nix-ld.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-ld.nix)
