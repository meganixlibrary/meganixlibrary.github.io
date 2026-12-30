---
title: "services.dgraph"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dgraph"
license: "MIT"
options: 7
---

# services.dgraph

## `services.dgraph.enable`

Whether to enable Dgraph native GraphQL database with a graph backend.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/dgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dgraph.nix)

## `services.dgraph.package`

The dgraph package to use.

**Type:** `package`

**Default:**

```nix
pkgs.dgraph
```

**Declared in:** [nixos/modules/services/databases/dgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dgraph.nix)

## `services.dgraph.alpha.host`

The host which dgraph alpha will be run on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/databases/dgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dgraph.nix)

## `services.dgraph.alpha.port`

The port which to run dgraph alpha on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7080
```

**Declared in:** [nixos/modules/services/databases/dgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dgraph.nix)

## `services.dgraph.settings`

Contents of the dgraph config. For more details see <https://dgraph.io/docs/deploy/config>

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/databases/dgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dgraph.nix)

## `services.dgraph.zero.host`

The host which dgraph zero will be run on.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/databases/dgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dgraph.nix)

## `services.dgraph.zero.port`

The port which to run dgraph zero on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5080
```

**Declared in:** [nixos/modules/services/databases/dgraph.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/dgraph.nix)
