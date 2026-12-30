---
title: "services.gvfs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gvfs"
license: "MIT"
options: 2
---

# services.gvfs

## `services.gvfs.enable`

Whether to enable GVfs, a userspace virtual filesystem.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/gvfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gvfs.nix)

## `services.gvfs.package`

The gvfs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gnome.gvfs
```

**Declared in:** [nixos/modules/services/desktops/gvfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/gvfs.nix)
