---
title: "services.db-rest"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.db-rest"
license: "MIT"
options: 13
---

# services.db-rest

## `services.db-rest.enable`

Whether to enable db-rest service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.package`

The db-rest package to use.

**Type:** `package`

**Default:**

```nix
pkgs.db-rest
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.group`

Group under which db-rest runs.

**Type:** `string`

**Default:**

```nix
"db-rest"
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.host`

The host address the db-rest server should listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.port`

The port the db-rest server should listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.redis.enable`

Enable caching with redis for db-rest.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.redis.createLocally`

Configure a local redis server for db-rest.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.redis.host`

Redis host.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.redis.passwordFile`

Path to a file containing the redis password.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/db-rest/pasword-redis-db"
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.redis.port`

Redis port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.redis.useSSL`

Use SSL if using a redis network connection.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.redis.user`

Optional username used for authentication with redis.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)

## `services.db-rest.user`

User account under which db-rest runs.

**Type:** `string`

**Default:**

```nix
"db-rest"
```

**Declared in:** [nixos/modules/services/misc/db-rest.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/db-rest.nix)
