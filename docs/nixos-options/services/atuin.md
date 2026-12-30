---
title: "services.atuin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.atuin"
license: "MIT"
options: 11
---

# services.atuin

## `services.atuin.enable`

Whether to enable Atuin server for shell history sync.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.package`

The atuin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.atuin
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.database.createLocally`

Create the database and database user locally.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.database.uri`

URI to the database. Can be set to null in which case ATUIN_DB_URI should be set through an EnvironmentFile

**Type:** `null or string`

**Default:**

```nix
"postgresql:///atuin?host=/run/postgresql"
```

**Example:**

```nix
"postgresql://atuin@localhost:5432/atuin"
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.environmentFile`

Environment file, used to set any secret ATUIN\_\* environment variables, such as ATUIN_DB_URI containing a password. See <https://docs.atuin.sh/latest/self-hosting/server-setup/#configuration> for available environment variables.

**Type:** `null or absolute path not in the Nix store`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.host`

The host address the atuin server should listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.maxHistoryLength`

The max length of each history item the atuin server should store.

**Type:** `signed integer`

**Default:**

```nix
8192
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.openFirewall`

Open ports in the firewall for the atuin server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.openRegistration`

Allow new user registrations with the atuin server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.path`

A path to prepend to all the routes of the server.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)

## `services.atuin.port`

The port the atuin server should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8888
```

**Declared in:** [nixos/modules/services/misc/atuin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/atuin.nix)
