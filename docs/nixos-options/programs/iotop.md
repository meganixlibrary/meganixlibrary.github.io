---
title: "programs.iotop"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.iotop"
license: "MIT"
options: 3
---

# programs.iotop

## `programs.iotop.enable`

Whether to enable iotop + setcap wrapper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/iotop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/iotop.nix)

## `programs.iotop.enableDelayacct`

Whether to enable the task_delayacct kernel task delay accounting in order to show all statistics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/iotop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/iotop.nix)

## `programs.iotop.package`

The iotop package to use.

**Type:** `package`

**Default:**

```nix
pkgs.iotop
```

**Example:**

```nix
iotop-c
```

**Declared in:** [nixos/modules/programs/iotop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/iotop.nix)
