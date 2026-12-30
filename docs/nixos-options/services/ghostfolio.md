---
title: "services.ghostfolio"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ghostfolio"
license: "MIT"
options: 13
---

# services.ghostfolio

## `services.ghostfolio.enable`

Whether to enable Ghostfolio.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.package`

The ghostfolio package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ghostfolio
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.database.createLocally`

Whether to enable and configure a local PostgreSQL database.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.environmentFiles`

Environment files passed to Ghostfolio. This is the recommended way to provide secrets such as `JWT_SECRET_KEY` and `ACCESS_TOKEN_SALT` as the file is not added to the Nix store.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/ghostfolio.env"
]
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.openFirewall`

Whether to open the Ghostfolio port in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.redis.createLocally`

Whether to enable and configure a local Redis server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.settings`

Ghostfolio configuration as environment variables.

See <https://github.com/ghostfolio/ghostfolio#self-hosting> for the available options. Sensitive values should be supplied with [`services.ghostfolio.environmentFiles`](#servicesghostfolioenvironmentfiles) instead.

Set `ROOT_URL` explicitly when deploying behind a reverse proxy.

**Type:** `open submodule of attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ENABLE_FEATURE_AUTH_TOKEN = true;
  ROOT_URL = "https://ghostfolio.example.com";
}
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.settings.DATABASE_URL`

The database connection URL.

**Type:** `string`

**Default:**

```nix
"postgresql://ghostfolio@localhost/ghostfolio?host=/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.settings.HOST`

Address on which Ghostfolio listens.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.settings.PORT`

Port on which Ghostfolio listens.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3333
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.settings.REDIS_HOST`

Redis server address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.settings.REDIS_PORT`

Redis server port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)

## `services.ghostfolio.settings.ROOT_URL`

The public URL of the Ghostfolio instance. Set this explicitly when deploying behind a reverse proxy.

**Type:** `string`

**Default:**

```nix
"http://localhost:${toString config.services.ghostfolio.settings.PORT}"
```

**Declared in:** [nixos/modules/services/web-apps/ghostfolio.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/ghostfolio.nix)
