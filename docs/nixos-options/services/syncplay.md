---
title: "services.syncplay"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.syncplay"
license: "MIT"
options: 24
---

# services.syncplay

## `services.syncplay.enable`

If enabled, start the Syncplay server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.package`

The syncplay-nogui package to use.

**Type:** `package`

**Default:**

```nix
pkgs.syncplay-nogui
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.certDir`

TLS certificates directory to use for encryption. See <https://github.com/Syncplay/syncplay/wiki/TLS-support>.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.chat`

Chat with users in the same room.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.extraArgs`

Additional arguments to be passed to the service.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.interfaceIpv4`

The IP address to bind to for IPv4. Leaving it empty defaults to using all.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.interfaceIpv6`

The IP address to bind to for IPv6. Leaving it empty defaults to using all.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.ipv4Only`

Listen only on IPv4 when strting the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.ipv6Only`

Listen only on IPv6 when strting the server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.isolateRooms`

Enable room isolation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.maxChatMessageLength`

Maximum number of characters in a chat message.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
150
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.maxUsernameLength`

Maximum number of characters in a username.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
16
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.motd`

Text to display when users join. The motd will be readable in the nix store and the processlist. If this is not intended use `motdFile` instead. Will be overriden by [`services.syncplay.motdFile`](#servicessyncplaymotdfile).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.motdFile`

Path to text to display when users join. Will override [`services.syncplay.motd`](#servicessyncplaymotd).

**Type:** `null or string`

**Default:**

```nix
if services.syncplay.motd != null then (builtins.toFile "motd" services.syncplay.motd) else null
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.passwordFile`

Path to the file that contains the server password. If `null`, the server doesn't require a password.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.permanentRooms`

List of rooms that will be listed even if the room is empty. Will be overriden by [`services.syncplay.permanentRoomsFile`](#servicessyncplaypermanentroomsfile).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.permanentRoomsFile`

File with list of rooms that will be listed even if the room is empty, newline delimited. Will override [`services.syncplay.permanentRooms`](#servicessyncplaypermanentrooms).

**Type:** `null or string`

**Default:**

```nix
if services.syncplay.permanentRooms != [ ] then (builtins.toFile "perm" (builtins.concatStringsSep "\n" services.syncplay.permanentRooms)) else null
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.port`

TCP port to bind to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8999
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.ready`

Check readiness of users.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.roomsDBFile`

Path to SQLite database file to store room states. Relative to the working directory provided by systemd.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"rooms.db"
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.salt`

Salt to allow room operator passwords generated by this server instance to still work when the server is restarted. The salt will be readable in the nix store and the processlist. If this is not intended use `saltFile` instead. Mutually exclusive with [`services.syncplay.saltFile`](#servicessyncplaysaltfile).

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.saltFile`

Path to the file that contains the server salt. This allows room operator passwords generated by this server instance to still work when the server is restarted. `null`, the server doesn't load the salt from a file. Mutually exclusive with [`services.syncplay.salt`](#servicessyncplaysalt).

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.statsDBFile`

Path to SQLite database file to store stats. Relative to the working directory provided by systemd.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"stats.db"
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)

## `services.syncplay.useACMEHost`

If set, use NixOS-generated ACME certificate with the specified name for TLS.

Note that it requires `security.acme` to be setup, e.g., credentials provided if using DNS-01 validation.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"syncplay.example.com"
```

**Declared in:** [nixos/modules/services/networking/syncplay.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/syncplay.nix)
