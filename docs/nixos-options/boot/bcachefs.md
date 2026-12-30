---
title: "boot.bcachefs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.bcachefs"
license: "MIT"
options: 1
---

# boot.bcachefs

## `boot.bcachefs.package`

The bcachefs-tools package to use. This package should also provide a passthru 'kernelModule' attribute to build the out-of-tree kernel module.

**Type:** `package`

**Default:**

```nix
pkgs.bcachefs-tools
```

**Declared in:** [nixos/modules/tasks/filesystems/bcachefs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/tasks/filesystems/bcachefs.nix)
