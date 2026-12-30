---
title: "services.pantalaimon-headless"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pantalaimon-headless"
license: "MIT"
options: 8
---

# services.pantalaimon-headless

## `services.pantalaimon-headless.instances`

Declarative instance config.

Note: to use pantalaimon interactively, e.g. for a Matrix client which does not support End-to-end encryption (like `fractal`), refer to the home-manager module.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)

## `services.pantalaimon-headless.instances.<name>.dataPath`

The directory where `pantalaimon` should store its state such as the database file.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pantalaimon-‹name›"
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)

## `services.pantalaimon-headless.instances.<name>.extraSettings`

Extra configuration options. See [pantalaimon(5)](https://github.com/matrix-org/pantalaimon/blob/master/docs/man/pantalaimon.5.md) for available options.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)

## `services.pantalaimon-headless.instances.<name>.homeserver`

The URI of the homeserver that the `pantalaimon` proxy should forward requests to, without the matrix API path but including the http(s) schema.

**Type:** `string`

**Example:**

```nix
"https://matrix.org"
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)

## `services.pantalaimon-headless.instances.<name>.listenAddress`

The address where the daemon will listen to client connections for this homeserver.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)

## `services.pantalaimon-headless.instances.<name>.listenPort`

The port where the daemon will listen to client connections for this homeserver. Note that the listen address/port combination needs to be lib.unique between different homeservers.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8009
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)

## `services.pantalaimon-headless.instances.<name>.logLevel`

Set the log level of the daemon.

**Type:** `one of "info", "warning", "error", "debug"`

**Default:**

```nix
"warning"
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)

## `services.pantalaimon-headless.instances.<name>.ssl`

Whether or not SSL verification should be enabled for outgoing connections to the homeserver.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/pantalaimon.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/pantalaimon.nix)
