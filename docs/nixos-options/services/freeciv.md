---
title: "services.freeciv"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.freeciv"
license: "MIT"
options: 14
---

# services.freeciv

## `services.freeciv.enable`

Whether to enable freeciv.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.openFirewall`

Whether to enable opening the firewall for the port listening for clients.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings`

Parameters of freeciv-server.

**Type:** `open submodule of (freeciv-server params)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.Announce`

Announce game in LAN using given protocol.

**Type:** `one of "IPv4", "IPv6", "none"`

**Default:**

```nix
"none"
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.Database`

Enable database connection with given configuration.

**Type:** `null or string`

**Default:**

```nix
''
  [fcdb]
    backend="sqlite"
    database="/var/lib/freeciv/auth.sqlite"
''
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.Guests`

Whether to enable guests to login if auth is enabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.Newusers`

Whether to enable new users to login if auth is enabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.auth`

Whether to enable server authentication.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.debug`

Set debug log level.

**Type:** `integer between 0 and 3 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.exit-on-end`

Whether to enable exit instead of restarting when a game ends.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.port`

Listen for clients on given port

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5556
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.quitidle`

Quit if no players for given time in seconds.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.read`

Startup script.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
''
  /fcdb lua sqlite_createdb()
''
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)

## `services.freeciv.settings.saves`

Save games to given directory, a sub-directory named after the starting date of the service will me inserted to preserve older saves.

**Type:** `null or string`

**Default:**

```nix
"/var/lib/freeciv/saves/"
```

**Declared in:** [nixos/modules/services/games/freeciv.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/freeciv.nix)
