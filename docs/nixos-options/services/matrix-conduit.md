---
title: "services.matrix-conduit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.matrix-conduit"
license: "MIT"
options: 16
---

# services.matrix-conduit

## `services.matrix-conduit.enable`

Whether to enable matrix-conduit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.package`

The matrix-conduit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.matrix-conduit
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.extraEnvironment`

Extra Environment variables to pass to the conduit server.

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

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.secretFile`

Path to a file containing sensitive environment as described in {manpage}\`systemd.exec(5). Some variables that can be considered secrets are:

- CONDUIT_JWT_SECRET: The secret used to enable JWT login. Without it a 400 error will be returned.

- CONDUIT_TURN_SECRET: The TURN secret

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/matrix-conduit.env"
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings`

Generates the conduit.toml configuration file. Refer to <https://docs.conduit.rs/configuration.html> for details on supported values. Note that database_path can not be edited because the service's reliance on systemd StateDir. For secrets use the `secretFile` option instead.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.address`

Address to listen on for connections by the reverse proxy/tls terminator.

**Type:** `string`

**Default:**

```nix
"::1"
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.allow_check_for_updates`

Whether to allow Conduit to automatically contact <https://conduit.rs> hourly to check for important Conduit news.

Disabled by default because nixpkgs handles updates.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.allow_encryption`

Whether new encrypted rooms can be created. Note: existing rooms will continue to work.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.allow_federation`

Whether this server federates with other servers.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.allow_registration`

Whether new users can register on this server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.database_backend`

The database backend for the service. Switching it on an existing instance will require manual migration of data.

**Type:** `one of "sqlite", "rocksdb"`

**Default:**

```nix
"sqlite"
```

**Example:**

```nix
"rocksdb"
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.database_path`

Path to the conduit database, the directory where conduit will save its data. Note that due to using the DynamicUser feature of systemd, this value should not be changed and is set to be read only.

**Type:** `string` (read only)

**Default:**

```nix
"/var/lib/matrix-conduit/"
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.max_request_size`

Max request size in bytes. Don't forget to also change it in the proxy.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
20000000
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.port`

The port Conduit will be running on. You need to set up a reverse proxy in your web server (e.g. apache or nginx), so all requests to /\_matrix on port 443 and 8448 will be forwarded to the Conduit instance running on this port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6167
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.server_name`

The server_name is the name of this server. It is used as a suffix for user # and room ids.

**Type:** `string`

**Example:**

```nix
"example.com"
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)

## `services.matrix-conduit.settings.global.trusted_servers`

Servers trusted with signing server keys.

**Type:** `list of string`

**Default:**

```nix
[
  "matrix.org"
]
```

**Declared in:** [nixos/modules/services/matrix/conduit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/conduit.nix)
