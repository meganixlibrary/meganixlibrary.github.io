---
title: "programs.slock"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.slock"
license: "MIT"
options: 2
---

# programs.slock

## `programs.slock.enable`

Whether to install slock screen locker with setuid wrapper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/slock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/slock.nix)

## `programs.slock.package`

The slock package to use.

**Type:** `package`

**Default:**

```nix
pkgs.slock
```

**Declared in:** [nixos/modules/programs/slock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/slock.nix)
