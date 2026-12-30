---
title: "services.matrix-continuwuity"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matrix-continuwuity"
license: "MIT"
options: 19
---

# services.matrix-continuwuity

## `services.matrix-continuwuity.enable`

Whether to enable continuwuity.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.package`

The matrix-continuwuity package to use.

**Type:** `package`

**Default:**

```nix
pkgs.matrix-continuwuity
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.admin.enable`

Add conduwuit command to PATH for administration

**Type:** `boolean`

**Default:**

```nix
config.services.matrix-continuwuity.enable
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.extraEnvironment`

Extra Environment variables to pass to the continuwuity server.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  RUST_BACKTRACE = "yes";
}
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.group`

The group `continuwuity` is run as.

**Type:** `non-empty string`

**Default:**

```nix
"continuwuity"
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings`

Generates the continuwuity.toml configuration file. Refer to <https://continuwuity.org/configuration.html> for details on supported values.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.address`

Addresses (IPv4 or IPv6) to listen on for connections by the reverse proxy/tls terminator. If set to `null`, continuwuity will listen on IPv4 and IPv6 localhost. Must be `null` if `unix_socket_path` is set.

**Type:** `null or (list of non-empty string)`

**Default:**

```nix
null
```

**Example:**

```nix
[
  "127.0.0.1"
  "::1"
]
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.allow_announcements_check`

If enabled, continuwuity will send a simple GET request periodically to <https://continuwuity.org/.well-known/continuwuity/announcements> for any new announcements made.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.allow_encryption`

Whether new encrypted rooms can be created. Note: existing rooms will continue to work.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.allow_federation`

Whether this server federates with other servers.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.allow_registration`

Whether new users can register on this server.

Registration with token requires `registration_token` or `registration_token_file` to be set.

If set to true without a token configured, and `yes_i_am_very_very_sure_i_want_an_open_registration_server_prone_to_abuse` is set to true, users can freely register.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.database_path`

Path to the continuwuity database, the directory where continuwuity will save its data. Note that database_path cannot be edited because of the service's reliance on systemd StateDir.

**Type:** `absolute path` (read only)

**Default:**

```nix
"/var/lib/continuwuity/"
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.max_request_size`

Max request size in bytes. Don't forget to also change it in the proxy.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
20000000
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.port`

The port(s) continuwuity will be running on. You need to set up a reverse proxy in your web server (e.g. apache or nginx), so all requests to /\_matrix on port 443 and 8448 will be forwarded to the continuwuity instance running on this port.

**Type:** `list of 16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
[
  6167
]
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.server_name`

The server_name is the name of this server. It is used as a suffix for user and room ids.

**Type:** `non-empty string`

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.trusted_servers`

Servers listed here will be used to gather public keys of other servers (notary trusted key servers).

Currently, continuwuity doesn't support inbound batched key requests, so this list should only contain other Synapse servers.

Example: `[ "matrix.org" "constellatory.net" "tchncs.de" ]`

**Type:** `list of non-empty string`

**Default:**

```nix
[
  "matrix.org"
]
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.unix_socket_path`

Listen on a UNIX socket at the specified path. If listening on a UNIX socket, listening on an address will be disabled. The `address` option must be set to `null` (the default value). The option `services.continuwuity.group` must be set to a group your reverse proxy is part of.

This will automatically add a system user "continuwuity" to your system if `services.continuwuity.user` is left at the default, and a "continuwuity" group if `services.continuwuity.group` is left at the default.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.settings.global.unix_socket_perms`

The default permissions (in octal) to create the UNIX socket with.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
660
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)

## `services.matrix-continuwuity.user`

The user `continuwuity` is run as.

**Type:** `non-empty string`

**Default:**

```nix
"continuwuity"
```

**Declared in:** [nixos/modules/services/matrix/continuwuity.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/continuwuity.nix)
