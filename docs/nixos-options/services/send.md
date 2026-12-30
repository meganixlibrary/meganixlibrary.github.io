---
title: "services.send"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.send"
license: "MIT"
options: 14
---

# services.send

## `services.send.enable`

Whether to enable Send, a file sharing web sevice for ffsend..

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.package`

The send package to use.

**Type:** `package`

**Default:**

```nix
pkgs.send
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.baseUrl`

Base URL for the Send service. Leave it blank to automatically detect the base url.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.dataDir`

Directory for uploaded files. Due to limitations in `systemd.services.send.serviceConfig.DynamicUser`, this item is read only.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/send"
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.environment`

All the available config options and their defaults can be found here: <https://github.com/timvisee/send/blob/master/server/config.js>, some descriptions can found here: <https://github.com/timvisee/send/blob/master/docs/docker.md#environment-variables>

Values under [`services.send.environment`](#servicessendenvironment) will override the predefined values in the Send service.

- Time/duration should be in seconds
- Filesize values should be in bytes

**Type:** `attribute set of (null or boolean or signed integer or string or list of signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DEFAULT_DOWNLOADS = 1;
  DETECT_BASE_URL = true;
  EXPIRE_TIMES_SECONDS = [
    300
    3600
    86400
    604800
  ];
}
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.environmentFile`

Environment file (see [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) "EnvironmentFile=" section for the syntax) passed to the service. This option is the recommended way to pass secrets to Send.

This is especially important for users using a cloud storage backend.

A list of environment variables recognized by Send can be found here: <https://github.com/timvisee/send/blob/master/docs/docker.md>

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/send"
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.host`

The hostname or IP address for Send to bind to.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.openFirewall`

Whether to open firewall ports for send

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.port`

Port the Send service listens on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
1443
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.redis.createLocally`

Whether to create a local redis automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.redis.host`

Redis server address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.redis.name`

Name of the redis server. Only used if [`services.send.redis.createLocally`](#servicessendrediscreatelocally) is set to true.

**Type:** `string`

**Default:**

```nix
"send"
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.redis.passwordFile`

The path to the file containing the Redis password.

If [`services.send.redis.createLocally`](#servicessendrediscreatelocally) is set to true, the content of this file will be used as the password for the locally created Redis instance.

Leave it blank if no password is required.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/agenix/send-redis-password"
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)

## `services.send.redis.port`

Port of the redis server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/web-servers/send.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-servers/send.nix)
