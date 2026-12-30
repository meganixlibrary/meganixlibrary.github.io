---
title: "services.rebuilderd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rebuilderd"
license: "MIT"
options: 3
---

# services.rebuilderd

## `services.rebuilderd.enable`

Whether to enable rebuilderd service for independent verification of binary packages.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/rebuilderd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rebuilderd.nix)

## `services.rebuilderd.package`

The rebuilderd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rebuilderd
```

**Declared in:** [nixos/modules/services/misc/rebuilderd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rebuilderd.nix)

## `services.rebuilderd.settings`

Configuration for rebuilderd (rebuilderd.conf)

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/misc/rebuilderd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/rebuilderd.nix)
