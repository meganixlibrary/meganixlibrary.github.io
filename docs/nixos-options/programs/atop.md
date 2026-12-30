---
title: "programs.atop"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.atop"
license: "MIT"
options: 10
---

# programs.atop

## `programs.atop.enable`

Whether to enable Atop, a tool for monitoring system resources.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.package`

The atop package to use.

**Type:** `package`

**Default:**

```nix
pkgs.atop
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.atopRotateTimer.enable`

Whether to enable the atop-rotate timer, which restarts the atop service daily to make sure the data files are rotate.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.atopService.enable`

Whether to enable the atop service responsible for storing statistics for long-term analysis.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.atopacctService.enable`

Whether to enable the atopacct service which manages process accounting. This allows Atop to gather data about processes that disappeared in between two refresh intervals.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.atopgpu.enable`

Whether to install and enable the atopgpud daemon to get information about NVIDIA gpus.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.netatop.enable`

Whether to install and enable the netatop kernel module. Note: this sets the kernel taint flag "O" for loading out-of-tree modules.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.netatop.package`

Which package to use for netatop.

**Type:** `package`

**Default:**

```nix
config.boot.kernelPackages.netatop
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.settings`

Parameters to be written to `/etc/atoprc`.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  flags = "a1f";
  interval = 5;
}
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)

## `programs.atop.setuidWrapper.enable`

Whether to install a setuid wrapper for Atop. This is required to use some of the features as non-root user (e.g.: ipc information, netatop, atopgpu). Atop tries to drop the root privileges shortly after starting.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/atop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/atop.nix)
