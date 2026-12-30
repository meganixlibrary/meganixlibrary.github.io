---
title: "services.zenohd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zenohd"
license: "MIT"
options: 8
---

# services.zenohd

## `services.zenohd.enable`

Whether to enable Zenoh daemon..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)

## `services.zenohd.package`

The zenoh package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zenoh
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)

## `services.zenohd.backends`

Storage backend packages to add to zenohd search paths.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.zenoh-backend-rocksdb ]
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)

## `services.zenohd.env`

Set environment variables consumed by zenohd and its plugins.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)

## `services.zenohd.extraOptions`

Extra command line options for zenohd.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)

## `services.zenohd.home`

Base directory for zenohd related files defined via ZENOH_HOME.

**Type:** `string`

**Default:**

```nix
"/var/lib/zenoh"
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)

## `services.zenohd.plugins`

Plugin packages to add to zenohd search paths.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.zenoh-plugin-mqtt ]
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)

## `services.zenohd.settings`

Config options for `zenoh.json5` configuration file.

See <https://github.com/eclipse-zenoh/zenoh/blob/main/DEFAULT_CONFIG.json5> for more information.

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/zenohd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/zenohd.nix)
