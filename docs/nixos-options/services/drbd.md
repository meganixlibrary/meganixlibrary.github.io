---
title: "services.drbd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.drbd"
license: "MIT"
options: 2
---

# services.drbd

## `services.drbd.enable`

Whether to enable support for DRBD, the Distributed Replicated Block Device.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/drbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/drbd.nix)

## `services.drbd.config`

Contents of the `drbd.conf` configuration file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/network-filesystems/drbd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/drbd.nix)
