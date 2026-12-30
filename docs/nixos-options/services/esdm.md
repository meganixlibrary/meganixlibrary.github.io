---
title: "services.esdm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.esdm"
license: "MIT"
options: 3
---

# services.esdm

## `services.esdm.enable`

Whether to enable ESDM service configuration.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/esdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/esdm.nix)

## `services.esdm.enableLinuxCompatServices`

Enable /dev/random, /dev/urandom and /proc/sys/kernel/random/\* userspace wrapper.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/security/esdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/esdm.nix)

## `services.esdm.package`

The esdm package to use.

**Type:** `package`

**Default:**

```nix
pkgs.esdm
```

**Declared in:** [nixos/modules/services/security/esdm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/security/esdm.nix)
