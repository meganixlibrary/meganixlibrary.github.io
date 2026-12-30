---
title: "services.meilisearch"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.meilisearch"
license: "MIT"
options: 6
---

# services.meilisearch

## `services.meilisearch.enable`

Whether to enable Meilisearch - a RESTful search API.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/meilisearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/meilisearch.nix)

## `services.meilisearch.package`

The meilisearch package to use. Use this if you require specific features to be enabled. The default package has no features.

**Type:** `package`

**Default:**

```nix
pkgs.meilisearch
```

**Declared in:** [nixos/modules/services/search/meilisearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/meilisearch.nix)

## `services.meilisearch.listenAddress`

The IP address that Meilisearch will listen on.

It can also be a hostname like "localhost". If it resolves to an IPv4 and IPv6 address, Meilisearch will listen on both.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/search/meilisearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/meilisearch.nix)

## `services.meilisearch.listenPort`

The port that Meilisearch will listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7700
```

**Declared in:** [nixos/modules/services/search/meilisearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/meilisearch.nix)

## `services.meilisearch.masterKeyFile`

Path to file which contains the master key. By doing so, all routes will be protected and will require a key to be accessed. If no master key is provided, all routes can be accessed without requiring any key.

You can generate a master key by running `openssl rand -base64 36`. Alternatively, you can start Meilisearch without a master key and use the pre-generated key from the service's logs that can be obtained by `journalctl -u meilisearch | grep -- --master-key`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/search/meilisearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/meilisearch.nix)

## `services.meilisearch.settings`

Configuration settings for Meilisearch. Look at the documentation for available options: https://github.com/meilisearch/meilisearch/blob/main/config.toml https://www.meilisearch.com/docs/learn/self_hosted/configure_meilisearch_at_launch#all-instance-options

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/search/meilisearch.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/meilisearch.nix)
