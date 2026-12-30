---
title: "programs.partition-manager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.partition-manager"
license: "MIT"
options: 2
---

# programs.partition-manager

## `programs.partition-manager.enable`

Whether to enable KDE Partition Manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/partition-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/partition-manager.nix)

## `programs.partition-manager.package`

The partitionmanager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kdePackages.partitionmanager
```

**Declared in:** [nixos/modules/programs/partition-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/partition-manager.nix)
