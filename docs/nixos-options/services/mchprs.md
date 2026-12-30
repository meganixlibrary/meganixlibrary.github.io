---
title: "services.mchprs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mchprs"
license: "MIT"
options: 20
---

# services.mchprs

## `services.mchprs.enable`

Whether to enable MCHPRS, a Minecraft server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.package`

The mchprs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mchprs
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.dataDir`

Directory to store MCHPRS database and other state/data files.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/mchprs"
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.declarativeSettings`

Whether to use a declarative configuration for MCHPRS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.declarativeWhitelist`

Whether to use a declarative whitelist. The options [`services.mchprs.whitelist.list`](#servicesmchprswhitelistlist) will be applied if and only if set to `true`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.maxRuntime`

Automatically restart the server after [`services.mchprs.maxRuntime`](#servicesmchprsmaxruntime). The [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html) time span format is described here: <https://www.freedesktop.org/software/systemd/man/systemd.time.html#Parsing%20Time%20Spans>. If `null`, then the server is not restarted automatically.

**Type:** `string`

**Default:**

```nix
"infinity"
```

**Example:**

```nix
"7d"
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.openFirewall`

Whether to open ports in the firewall for the server. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings`

Configuration for MCHPRS via `Config.toml`. See <https://github.com/MCHPR/MCHPRS/blob/master/README.md> for documentation.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.address`

Address for the server. Please use enclosing square brackets when using ipv6. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.auto_redpiler`

Use redpiler automatically. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.block_in_hitbox`

Allow placing blocks inside of players (hitbox logic is simplified). Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.bungeecord`

Enable compatibility with [BungeeCord](https://github.com/SpigotMC/BungeeCord). Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.chat_format`

How to format chat message interpolating `username` and `message` with curly braces. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `string`

**Default:**

```nix
"<{username}> {message}"
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.max_players`

Maximum number of simultaneous players. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
99999
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.motd`

Message of the day. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `string`

**Default:**

```nix
"Minecraft High Performance Redstone Server"
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.port`

Port for the server. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
25565
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.schemati`

Mimic the verification and directory layout used by the Open Redstone Engineers [Schemati plugin](https://github.com/OpenRedstoneEngineers/Schemati). Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.settings.view_distance`

Maximal distance (in chunks) between players and loaded chunks. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
8
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.whitelist.enable`

Whether or not the whitelist (in `whitelist.json`) shoud be enabled. Only has effect when [`services.mchprs.declarativeSettings`](#servicesmchprsdeclarativesettings) is `true`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)

## `services.mchprs.whitelist.list`

Whitelisted players, only has an effect when [`services.mchprs.declarativeWhitelist`](#servicesmchprsdeclarativewhitelist) is `true` and the whitelist is enabled via [`services.mchprs.whitelist.enable`](#servicesmchprswhitelistenable). This is a mapping from Minecraft usernames to UUIDs. You can use <https://mcuuid.net/> to get a Minecraft UUID for a username.

**Type:** `attribute set of Minecraft UUID`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  username1 = "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx";
  username2 = "yyyyyyyy-yyyy-yyyy-yyyy-yyyyyyyyyyyy";
};
```

**Declared in:** [nixos/modules/services/games/mchprs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/mchprs.nix)
