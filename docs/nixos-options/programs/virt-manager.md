---
title: "programs.virt-manager"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.virt-manager"
license: "MIT"
options: 2
---

# programs.virt-manager

## `programs.virt-manager.enable`

Whether to enable virt-manager, an UI for managing virtual machines in libvirt.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/virt-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/virt-manager.nix)

## `programs.virt-manager.package`

The virt-manager package to use.

**Type:** `package`

**Default:**

```nix
pkgs.virt-manager
```

**Declared in:** [nixos/modules/programs/virt-manager.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/virt-manager.nix)
