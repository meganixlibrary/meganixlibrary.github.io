---
title: "services.mjolnir"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mjolnir"
license: "MIT"
options: 20
---

# services.mjolnir

## `services.mjolnir.enable`

Whether to enable Mjolnir, a moderation tool for Matrix.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.accessTokenFile`

File containing the matrix access token for the `mjolnir` user.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.dataPath`

The directory the bot should store various bits of information in.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/mjolnir"
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.encryption.passwordFile`

File containing the matrix password for the `mjolnir` user.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.homeserverUrl`

Where the homeserver is located (client-server URL).

If `pantalaimon.enable` is `true`, this option will become the homeserver to which `pantalaimon` connects. The listen address of `pantalaimon` will then become the `homeserverUrl` of `mjolnir`.

**Type:** `string`

**Default:**

```nix
"https://matrix.org"
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.managementRoom`

The room ID where people can use the bot. The bot has no access controls, so anyone in this room can use the bot - secure your room! This should be a room alias or room ID - not a matrix.to URL. Note: `mjolnir` is fairly verbose - expect a lot of messages from it.

**Type:** `string`

**Default:**

```nix
"#moderators:example.org"
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon`

`pantalaimon` options (enables E2E Encryption support).

This will create a `pantalaimon` instance with the name "mjolnir".

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.enable`

Whether to enable ignoring the accessToken. If true, accessToken is ignored and the username/password below will be used instead. The access token of the bot will be stored in the dataPath .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options`

passthrough additional options to the `pantalaimon` service.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options.dataPath`

The directory where `pantalaimon` should store its state such as the database file.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pantalaimon-‹name›"
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options.extraSettings`

Extra configuration options. See [pantalaimon(5)](https://github.com/matrix-org/pantalaimon/blob/master/docs/man/pantalaimon.5.md) for available options.

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options.homeserver`

The URI of the homeserver that the `pantalaimon` proxy should forward requests to, without the matrix API path but including the http(s) schema.

**Type:** `string`

**Example:**

```nix
"https://matrix.org"
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options.listenAddress`

The address where the daemon will listen to client connections for this homeserver.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options.listenPort`

The port where the daemon will listen to client connections for this homeserver. Note that the listen address/port combination needs to be lib.unique between different homeservers.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8009
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options.logLevel`

Set the log level of the daemon.

**Type:** `one of "info", "warning", "error", "debug"`

**Default:**

```nix
"warning"
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.options.ssl`

Whether or not SSL verification should be enabled for outgoing connections to the homeserver.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.passwordFile`

File containing the matrix password for the `mjolnir` user.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.pantalaimon.username`

The username to login with.

**Type:** `string`

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.protectedRooms`

A list of rooms to protect (matrix.to URLs).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "https://matrix.to/#/#yourroom:example.org"
  "https://matrix.to/#/#anotherroom:example.org"
]
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)

## `services.mjolnir.settings`

Additional settings (see [mjolnir default config](https://github.com/matrix-org/mjolnir/blob/main/config/default.yaml) for available settings). These settings will override settings made by the module config.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  autojoinOnlyIfManager = true;
  automaticallyRedactForReasons = [ "spam" "advertising" ];
}
```

**Declared in:** [nixos/modules/services/matrix/mjolnir.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/matrix/mjolnir.nix)
