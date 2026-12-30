---
title: "services.zammad"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.zammad"
license: "MIT"
options: 22
---

# services.zammad

## `services.zammad.enable`

Whether to enable Zammad, a web-based, open source user support/ticketing solution.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.package`

The zammad package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zammad
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.dataDir`

Path to a folder that will contain Zammad working directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/zammad"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.database.createLocally`

Whether to create a local database automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"zammad"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.database.passwordFile`

A file containing the password for [`services.zammad.database.user`](#serviceszammaddatabaseuser).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/zammad-dbpassword"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.database.port`

Database port. Use `null` for default port.

**Type:** `null or 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.database.settings`

The `database.yml` configuration file as key value set. See \<TODO> for list of configuration parameters.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
}
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.database.user`

Database user.

**Type:** `null or string`

**Default:**

```nix
"zammad"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.group`

Name of the Zammad group.

**Type:** `string`

**Default:**

```nix
"zammad"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.host`

Host address.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"192.168.23.42"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.nginx.configure`

Whether to configure a local nginx for Zammad.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.nginx.domain`

The domain under which zammad will be reachable.

**Type:** `string`

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.port`

Web service port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
3000
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.redis.createLocally`

Whether to create a local redis automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.redis.host`

Redis server address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.redis.name`

Name of the redis server. Only used if `createLocally` is set to true.

**Type:** `string`

**Default:**

```nix
"zammad"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.redis.port`

Port of the redis server.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6379
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.secretKeyBaseFile`

The path to a file containing the `secret_key_base` secret.

Zammad uses `secret_key_base` to encrypt the cookie store, which contains session data, and to digest user auth tokens.

Needs to be a 64 byte long string of hexadecimal characters. You can generate one by running

```
openssl rand -hex 64 >/path/to/secret_key_base_file
```

This should be a string, not a nix path, since nix paths are copied into the world-readable nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/keys/secret_key_base"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.user`

Name of the Zammad user.

**Type:** `string`

**Default:**

```nix
"zammad"
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)

## `services.zammad.websocketPort`

Websocket service port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6042
```

**Declared in:** [nixos/modules/services/development/zammad.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/zammad.nix)
