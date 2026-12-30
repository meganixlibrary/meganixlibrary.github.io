---
title: "programs.i3lock"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.i3lock"
license: "MIT"
options: 3
---

# programs.i3lock

## `programs.i3lock.enable`

Whether to enable i3lock.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/i3lock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/i3lock.nix)

## `programs.i3lock.package`

The i3lock package to use.

> **Note:** The i3lock package must include a i3lock file or link in its out directory in order for the u2fSupport option to work correctly.

**Type:** `package`

**Default:**

```nix
pkgs.i3lock
```

**Example:**

```nix
i3lock-color
```

**Declared in:** [nixos/modules/programs/i3lock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/i3lock.nix)

## `programs.i3lock.u2fSupport`

Whether to enable U2F support in the i3lock program. U2F enables authentication using a hardware device, such as a security key. When U2F support is enabled, the i3lock program will set the setuid bit on the i3lock binary and enable the pam u2f service,

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/i3lock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/i3lock.nix)
