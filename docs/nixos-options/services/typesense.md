---
title: "services.typesense"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.typesense"
license: "MIT"
options: 7
---

# services.typesense

## `services.typesense.enable`

Whether to enable typesense.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/search/typesense.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/typesense.nix)

## `services.typesense.package`

The typesense package to use.

**Type:** `package`

**Default:**

```nix
pkgs.typesense
```

**Declared in:** [nixos/modules/services/search/typesense.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/typesense.nix)

## `services.typesense.apiKeyFile`

Sets the admin api key for typesense. Always use this option instead of `settings.server.api-key` to prevent the key from being written to the world-readable nix store.

**Type:** `absolute path`

**Declared in:** [nixos/modules/services/search/typesense.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/typesense.nix)

## `services.typesense.settings`

Typesense configuration. Refer to [the documentation](https://typesense.org/docs/0.24.1/api/server-configuration.html) for supported values.

**Type:** `open submodule of attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/search/typesense.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/typesense.nix)

## `services.typesense.settings.server.api-address`

Address to which Typesense API service binds.

**Type:** `string`

**Declared in:** [nixos/modules/services/search/typesense.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/typesense.nix)

## `services.typesense.settings.server.api-port`

Port on which the Typesense API service listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8108
```

**Declared in:** [nixos/modules/services/search/typesense.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/typesense.nix)

## `services.typesense.settings.server.data-dir`

Path to the directory where data will be stored on disk.

**Type:** `string`

**Default:**

```nix
"/var/lib/typesense"
```

**Declared in:** [nixos/modules/services/search/typesense.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/search/typesense.nix)
