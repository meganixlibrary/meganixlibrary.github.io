---
title: "services.glitchtip"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.glitchtip"
license: "MIT"
options: 17
---

# services.glitchtip

## `services.glitchtip.enable`

Whether to enable GlitchTip.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.package`

The glitchtip package to use.

**Type:** `package`

**Default:**

```nix
pkgs.glitchtip
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.database.createLocally`

Whether to enable and configure a local PostgreSQL database server.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.environmentFiles`

Files to load environment variables from in addition to [`services.glitchtip.settings`](#servicesglitchtipsettings). This is useful to avoid putting secrets into the nix store. See <https://glitchtip.com/documentation/install#configuration> for more information.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/glitchtip.env"
]
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.group`

The group under which GlitchTip runs.

**Type:** `string`

**Default:**

```nix
"glitchtip"
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.nginx.createLocally`

Whether to enable and configure a local Nginx server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.nginx.domain`

Domain under which GlitchTip will be reachable. In contrast to `settings.GLITCHTIP_DOMAIN` this option has no protocol. It will also set `settings.GLITCHTIP_DOMAIN` with the `https://` protocol.

**Type:** `string`

**Example:**

```nix
"glitchtip.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.redis.createLocally`

Whether to enable and configure a local Redis instance.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.settings`

Configuration of GlitchTip. See <https://glitchtip.com/documentation/install#configuration> for more information and required settings.

**Type:** `open submodule of attribute set of (string or signed integer or boolean)`

**Default:**

```nix
{
  DEBUG = 0;
  DEBUG_TOOLBAR = 0;
  DATABASE_URL = lib.mkIf config.services.glitchtip.database.createLocally "postgresql://@/glitchtip";
  GLITCHTIP_DOMAIN = lib.mkIf config.services.glitchtip.nginx.createLocally "https://${config.services.glitchtip.nginx.domain}";
  GLITCHTIP_VERSION = config.services.glitchtip.package.version;
  GRANIAN_HOST = "127.0.0.1";
  GRANIAN_PORT = 8000;
  GRANIAN_STATIC_PATH_MOUNT = "${config.services.glitchtip.package}/lib/glitchtip/static";
  PYTHONUNBUFFERED = 1;
  VALKEY_URL = lib.mkIf config.services.glitchtip.redis.createLocally "unix://${config.services.redis.servers.glitchtip.unixSocket}";
}
```

**Example:**

```nix
{
  DATABASE_URL = "postgres://postgres:postgres@postgres/postgres";
  GLITCHTIP_DOMAIN = "https://glitchtip.example.com";
}
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.settings.ENABLE_OBSERVABILITY_API`

Whether to enable the Prometheus metrics endpoint.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.settings.ENABLE_ORGANIZATION_CREATION`

When false, only superusers will be able to create new organizations after the first. When true, any user can create a new organization.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.settings.ENABLE_USER_REGISTRATION`

When true, any user will be able to register. When false, user self-signup is disabled after the first user is registered. Subsequent users must be created by a superuser on the backend and organization invitations may only be sent to existing users.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.settings.GLITCHTIP_DOMAIN`

The URL under which GlitchTip is externally reachable.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"https://glitchtip.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.settings.GLITCHTIP_ENABLE_MCP`

Whether to enable the MCP api.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.settings.GRANIAN_WORKERS`

Number of granian workers to start

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.stateDir`

State directory of glitchtip.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/glitchtip"
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)

## `services.glitchtip.user`

The user account under which GlitchTip runs.

**Type:** `string`

**Default:**

```nix
"glitchtip"
```

**Declared in:** [nixos/modules/services/web-apps/glitchtip.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/glitchtip.nix)
