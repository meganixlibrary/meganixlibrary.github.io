---
title: "services.cachix-watch-store"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cachix-watch-store"
license: "MIT"
options: 9
---

# services.cachix-watch-store

## `services.cachix-watch-store.enable`

Whether to enable Cachix Watch Store: <https://docs.cachix.org>.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.package`

The cachix package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cachix
```

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.cacheName`

Cachix binary cache name

**Type:** `string`

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.cachixTokenFile`

Required file that needs to contain the cachix auth token.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.compressionLevel`

The compression level for ZSTD compression (between 0 and 16)

**Type:** `null or integer between 0 and 16 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.host`

Cachix host to connect to

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.jobs`

Number of threads used for pushing store paths

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.signingKeyFile`

Optional file containing a self-managed signing key to sign uploaded store paths.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)

## `services.cachix-watch-store.verbose`

Enable verbose output

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/cachix-watch-store.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cachix-watch-store.nix)
