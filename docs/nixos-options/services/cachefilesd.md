---
title: "services.cachefilesd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cachefilesd"
license: "MIT"
options: 3
---

# services.cachefilesd

## `services.cachefilesd.enable`

Whether to enable cachefilesd network filesystems caching daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/network-filesystems/cachefilesd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/cachefilesd.nix)

## `services.cachefilesd.cacheDir`

Directory to contain filesystem cache.

**Type:** `string`

**Default:**

```nix
"/var/cache/fscache"
```

**Declared in:** [nixos/modules/services/network-filesystems/cachefilesd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/cachefilesd.nix)

## `services.cachefilesd.extraConfig`

Additional configuration file entries. See `cachefilesd.conf(5)` for more information.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
"brun 10%"
```

**Declared in:** [nixos/modules/services/network-filesystems/cachefilesd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/network-filesystems/cachefilesd.nix)
