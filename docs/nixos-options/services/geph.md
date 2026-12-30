---
title: "services.geph"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.geph"
license: "MIT"
options: 3
---

# services.geph

## `services.geph.enable`

Whether to enable geph client daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/geph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/geph.nix)

## `services.geph.package`

The geph package to use.

**Type:** `package`

**Default:**

```nix
pkgs.geph
```

**Declared in:** [nixos/modules/services/networking/geph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/geph.nix)

## `services.geph.configFile`

Path to the geph config file.

This file contain sensitive credentials, so it must not live in the Nix store.

**Type:** `absolute path not in the Nix store`

**Declared in:** [nixos/modules/services/networking/geph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/geph.nix)
