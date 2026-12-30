---
title: "services.yopass"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.yopass"
license: "MIT"
options: 4
---

# services.yopass

## `services.yopass.enable`

Whether to enable Yopass, a secure way to share secrets and files.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/yopass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/yopass.nix)

## `services.yopass.package`

The yopass package to use.

**Type:** `package`

**Default:**

```nix
pkgs.yopass
```

**Declared in:** [nixos/modules/services/web-apps/yopass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/yopass.nix)

## `services.yopass.environmentFile`

Path to a file in systemd `EnvironmentFile` format, for settings that shouldn't land in the Nix store: `API_TOKEN`, `WEBHOOK_SECRET`, `LICENSE_KEY`, `OIDC_CLIENT_SECRET`, `OIDC_SESSION_KEY`.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/yopass"
```

**Declared in:** [nixos/modules/services/web-apps/yopass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/yopass.nix)

## `services.yopass.settings`

yopass-server settings, passed as environment variables. Every flag in [the upstream documentation](https://github.com/jhaals/yopass/blob/master/docs/server-options.md) has an environment variable form (`--oidc-issuer` is `OIDC_ISSUER`); use that name as the attribute. Booleans become `true`/`false`, numbers are stringified and lists are joined with commas. Anything left unset keeps yopass-server's own default, except that the module binds `ADDRESS` to `127.0.0.1` (expecting a reverse proxy in front) and points `FILE_STORE_PATH` at `/var/lib/yopass/files` so uploads survive restarts; both can be overridden here.

A `FILE_STORE_PATH` outside `/var/lib/yopass` is allow-listed for writing automatically, but it must already exist and be writable by the service, which runs as a dynamic user.

The module doesn't own the storage backend. With `DATABASE = "redis"` pointing at a local `services.redis.servers.<name>`, add `systemd.services.yopass.after = [ "redis-<name>.service" ];` yourself to avoid a startup race; the memcached unit name is fixed, so that ordering is handled for you.

Secrets belong in [`services.yopass.environmentFile`](#servicesyopassenvironmentfile) rather than here, since this ends up in the Nix store.

**Type:** `attribute set of (boolean or signed integer or string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DATABASE = "redis";
  MAX_FILE_SIZE = "10MB";
  PORT = 8080;
  REDIS = "redis://127.0.0.1:6379/0";
  TRUSTED_PROXIES = [
    "192.168.1.0/24"
    "10.0.0.0/8"
  ];
}
```

**Declared in:** [nixos/modules/services/web-apps/yopass.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/yopass.nix)
