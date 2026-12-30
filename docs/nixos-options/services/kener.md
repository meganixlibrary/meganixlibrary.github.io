---
title: "services.kener"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.kener"
license: "MIT"
options: 7
---

# services.kener

## `services.kener.enable`

Whether to enable Kener, this assumes a reverse proxy to be set.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/kener.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kener.nix)

## `services.kener.package`

The kener package to use.

**Type:** `package`

**Default:**

```nix
pkgs.kener
```

**Declared in:** [nixos/modules/services/monitoring/kener.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kener.nix)

## `services.kener.environmentFile`

Environment file, to put KENER_SECRET_KEY and other sensible values.

**Type:** `absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/kener.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kener.nix)

## `services.kener.redis.createLocally`

Whether to configure a local Redis server for Kener. The connection is performed via Unix sockets by default, but that can be changed by disabling this option and configuring [`services.kener.redis.host`](#serviceskenerredishost) and [`services.kener.redis.port`](#serviceskenerredisport).

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/kener.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kener.nix)

## `services.kener.redis.host`

The host that redis will listen on.

**Type:** `string`

**Default:**

```nix
config.services.redis.servers.kener.unixSocket
```

**Declared in:** [nixos/modules/services/monitoring/kener.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kener.nix)

## `services.kener.redis.port`

The port that redis will listen on. Set to zero to disable TCP.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/monitoring/kener.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kener.nix)

## `services.kener.settings`

Additional configuration for Kener, see <https://kener.ing/docs/v4/setup/environment-variables> for supported values.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  NODE_EXTRA_CA_CERTS = {
    _type = "literalExpression";
    text = "config.security.pki.caBundle";
  };
  PORT = "4000";
}
```

**Declared in:** [nixos/modules/services/monitoring/kener.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/kener.nix)
