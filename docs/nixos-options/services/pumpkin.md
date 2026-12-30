---
title: "services.pumpkin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.pumpkin"
license: "MIT"
options: 110
---

# services.pumpkin

## `services.pumpkin.enable`

Whether to enable Pumpkin, a Minecraft server written in Rust.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.package`

The pumpkin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.pumpkin
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.dataDir`

Directory holding Pumpkin's state (config, worlds, logs, etc.). If this is a subdirectory of `/var/lib`, it is managed automatically via systemd's `StateDirectory`; otherwise you are responsible for ensuring the directory exists with the correct permissions.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/pumpkin"
```

**Example:**

```nix
"/srv/pumpkin"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.openFirewall`

Whether to open the firewall for the ports enabled under `services.pumpkin.settings.networking`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings`

Structured configuration written to `pumpkin.toml`, following [RFC 42](https://github.com/NixOS/rfcs/blob/master/rfcs/0042-config-option.md). Any field not covered by a typed option below can still be set via this freeform `settings` attrset. See upstream's default generated `pumpkin.toml` and the `pumpkin-config` crate source for the full field list.

> **Warning:** Do not set `networking.rcon.password` or `networking.proxy.velocity.secret` here — they would end up world-readable in the Nix store. Use [`services.pumpkin.settings.networking.rcon.passwordFile`](#servicespumpkinsettingsnetworkingrconpasswordfile) and [`services.pumpkin.settings.networking.proxy.velocity.secretFile`](#servicespumpkinsettingsnetworkingproxyvelocitysecretfile) instead; setting either password/secret directly is rejected at eval time.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  seed = "1785537519969227430";
  server_links.custom.discord = "https://discord.gg/example";
}
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.advancement.save_advancements`

Whether to persist player advancement progress.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.allow_chat_reports`

Whether players can send signed chat reports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.allow_end`

Whether the End dimension is enabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.allow_nether`

Whether the Nether dimension is enabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.chat.format`

Chat message format template.

**Type:** `string`

**Default:**

```nix
"<{DISPLAYNAME}> {MESSAGE}"
```

**Example:**

```nix
"[{DISPLAYNAME}]: {MESSAGE}"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.commands.broadcast_console_to_ops`

Whether to broadcast console commands to operators.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.commands.default_op_level`

Default operator permission level assigned via the console.

**Type:** `integer between 0 and 4 (both inclusive)`

**Default:**

```nix
0
```

**Example:**

```nix
4
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.commands.log_console`

Whether to log console command usage.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.commands.use_console`

Whether the server console accepts commands.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.commands.use_tty`

Whether to use a TTY for the console.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.default_difficulty`

Default game difficulty.

**Type:** `one of "Peaceful", "Easy", "Normal", "Hard"`

**Default:**

```nix
"Normal"
```

**Example:**

```nix
"Hard"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.default_gamemode`

Default gamemode assigned to new players.

**Type:** `one of "Survival", "Creative", "Adventure", "Spectator"`

**Default:**

```nix
"Survival"
```

**Example:**

```nix
"Creative"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.default_level_name`

Name of the default level/world folder.

**Type:** `string`

**Default:**

```nix
"world"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.enforce_whitelist`

Whether to kick already-connected players who aren't whitelisted.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.favicon_path`

Path to an optional server favicon.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"favicon.png"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.force_gamemode`

Whether to force the default gamemode on every join.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.fun.april_fools`

Whether to enable April Fools' Day easter eggs.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.hardcore`

Whether the server runs in hardcore mode.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.logging.enabled`

Whether Pumpkin's internal logging is enabled.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.logging.color`

Whether to colorize log output.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.logging.file`

Log file name, relative to the state directory.

**Type:** `string`

**Default:**

```nix
"latest.log"
```

**Example:**

```nix
"pumpkin.log"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.logging.threads`

Whether to include thread names in log output.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.logging.timestamp`

Whether to include timestamps in log output.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.enabled`

Whether to accept Bedrock Edition connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.address`

Address:port to bind the Bedrock listener to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:19132"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.authentication.enabled`

Whether to require Xbox Live authentication for Bedrock clients.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.authentication.connect_timeout`

Timeout (ms) for connecting to the authentication server.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.authentication.read_timeout`

Timeout (ms) for reading from the authentication server.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.compression.enabled`

Whether to compress packets.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.compression.level`

Compression level.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
4
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.bedrock.compression.threshold`

Minimum packet size (in bytes) before compression is applied.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
256
```

**Example:**

```nix
512
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.enabled`

Whether to accept Java Edition connections.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.address`

Address:port to bind the Java listener to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:25565"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.enabled`

Whether to require Mojang authentication for Java clients.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.connect_timeout`

Timeout (ms) for connecting to the authentication server.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.player_profile.allow_banned_players`

Whether to allow players Mojang has banned.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.player_profile.allowed_actions`

Which flagged-profile actions are still permitted to join.

**Type:** `list of (one of "FORCED_NAME_CHANGE", "USING_BANNED_SKIN")`

**Default:**

```nix
[
  "FORCED_NAME_CHANGE"
  "USING_BANNED_SKIN"
]
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.prevent_proxy_connections`

Whether to reject connections proxied through another server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.read_timeout`

Timeout (ms) for reading from the authentication server.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
5000
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.textures.enabled`

Whether to fetch player skins/capes/elytras.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.textures.allowed_url_domains`

Domains allowed to serve textures.

**Type:** `list of string`

**Default:**

```nix
[
  ".minecraft.net"
  ".mojang.com"
]
```

**Example:**

```nix
[
  ".mydomain.example"
]
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.textures.allowed_url_schemes`

URL schemes allowed for texture URLs.

**Type:** `list of (one of "http", "https")`

**Default:**

```nix
[
  "http"
  "https"
]
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.textures.types.cape`

Whether to load cape textures.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.textures.types.elytra`

Whether to load elytra textures.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.authentication.textures.types.skin`

Whether to load skin textures.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.compression.enabled`

Whether to compress packets.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.compression.level`

Compression level.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
4
```

**Example:**

```nix
5
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.java.compression.threshold`

Minimum packet size (in bytes) before compression is applied.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
256
```

**Example:**

```nix
512
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.lan_broadcast.enabled`

Whether to broadcast the server on the local network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.proxy.enabled`

Whether to enable proxy (Velocity/BungeeCord) support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.proxy.bungeecord.enabled`

Whether to enable BungeeCord IP forwarding.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.proxy.velocity.enabled`

Whether to enable the Velocity modern forwarding protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.proxy.velocity.secretFile`

Path to a file containing the Velocity forwarding secret. Loaded securely at service start via systemd's `LoadCredential` and substituted into the generated `pumpkin.toml` in place of a placeholder string, using `replace-secret`; never placed in the Nix store.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/pumpkin-velocity-secret"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.query.enabled`

Whether to accept GameSpy4 query connections.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.query.address`

Address:port to bind the query listener to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:25565"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.enabled`

Whether to accept RCON connections.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.address`

Address:port to bind the RCON listener to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0:25575"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.logging.commands`

Whether to log commands run over RCON.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.logging.logged_successfully`

Whether to log successful RCON logins.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.logging.quit`

Whether to log RCON client disconnects.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.logging.wrong_password`

Whether to log failed RCON login attempts.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.max_connections`

Maximum number of simultaneous RCON connections.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10
```

**Example:**

```nix
20
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.networking.rcon.passwordFile`

Path to a file containing the RCON password. Loaded securely at service start via systemd's `LoadCredential` and substituted into the generated `pumpkin.toml` in place of a placeholder string, using `replace-secret`; never placed in the Nix store. Compatible with sops-nix and agenix. Does not enable RCON on its own — set [`services.pumpkin.settings.networking.rcon.enabled`](#servicespumpkinsettingsnetworkingrconenabled) as well.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/pumpkin-rcon-password"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.op_permission_level`

Permission level assigned to players by the /op command. Note: upstream's deserializer currently rejects the value `1` due to a missing match arm — only 0, 2, 3, and 4 are accepted.

**Type:** `one of 0, 2, 3, 4`

**Default:**

```nix
4
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.player_data.save_player_cron_interval`

Interval, in seconds, between player data saves.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
300
```

**Example:**

```nix
600
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.player_data.save_player_data`

Whether to persist player data.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.plugins.blocked_permissions`

Permissions plugins are blocked from granting.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "pumpkin.admin"
]
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.pvp.enabled`

Whether player-vs-player combat is allowed.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.pvp.hurt_animation`

Whether to show the hurt animation on PvP damage.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.pvp.knockback`

Whether PvP hits apply knockback.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.pvp.protect_creative`

Whether creative-mode players are protected from PvP damage.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.pvp.swing`

Whether to show the attack swing animation.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.recipe.send_recipes`

Whether to send the recipe book to clients.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.bedrock.enabled`

Whether to require a Bedrock Edition resource pack.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.bedrock.force`

Whether to disconnect players who decline the pack.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.bedrock.packs`

Array of Bedrock resource pack definitions. Entries may be bare strings (e.g. a UUID or path) or tables (e.g. attrsets with name/uuid/version keys), since upstream does not document the entry shape in more detail.

**Type:** `list of (string or attribute set of (TOML value))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "016d3a32-11f0-4a3f-8b52-8f1c3f1e5b0a"
]
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.java.enabled`

Whether to require a Java Edition resource pack.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.java.force`

Whether to disconnect players who decline the pack.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.java.prompt_message`

Message shown to players when prompted to accept the pack.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Please accept the resource pack to join."
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.java.sha1`

SHA-1 hash of the resource pack.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"da39a3ee5e6b4b0d3255bfef95601890afd80709"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.resource_pack.java.url`

URL of the resource pack.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://example.com/resourcepack.zip"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.scrub_ips`

Whether to remove IP addresses from logs.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.seed`

Seed string for world generation.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"11238910"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.enabled`

Whether to advertise server links to clients.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.announcements`

Announcements link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://example.com/announcements"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.bug_report`

Bug report link.

**Type:** `string`

**Default:**

```nix
"https://github.com/Pumpkin-MC/Pumpkin/issues"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.community`

Community link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://discord.gg/example"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.feedback`

Feedback link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://example.com/feedback"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.forums`

Forums link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://forums.example.com"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.news`

News link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://example.com/news"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.status`

Status page link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://status.example.com"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.support`

Support link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://example.com/support"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.server_links.website`

Website link.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"https://example.com"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.tps`

Server ticks per second.

**Type:** `floating point number`

**Default:**

```nix
20.0
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.use_favicon`

Whether to serve a favicon to clients.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.white_list`

Whether the whitelist is active.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.world.autosave_ticks`

Ticks between automatic world saves (0 disables autosave).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
6000
```

**Example:**

```nix
12000
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.world.chunk.compression.algorithm`

Chunk compression algorithm (anvil only).

**Type:** `one of "GZip", "ZLib", "LZ4", "Custom"`

**Default:**

```nix
"LZ4"
```

**Example:**

```nix
"ZLib"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.world.chunk.compression.level`

Chunk compression level (anvil only).

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
6
```

**Example:**

```nix
9
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.world.chunk.type`

Chunk/world storage format. `anvil` is the modern Vanilla format; `linear` is the more compact third-party format; `pump` is Pumpkin's own optimized format. Only `anvil` uses `write_in_place`/`compression` — they're ignored for the other two.

**Type:** `one of "anvil", "linear", "pump"`

**Default:**

```nix
"anvil"
```

**Example:**

```nix
"linear"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.world.chunk.write_in_place`

Whether to write chunk data in place (anvil only).

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.settings.world.lighting`

Lighting engine mode.

**Type:** `one of "default", "full", "dark"`

**Default:**

```nix
"default"
```

**Example:**

```nix
"full"
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.whitelist.entries`

Initial whitelist entries. Written to `whitelist.json` only if that file doesn't already exist, since it's normally managed at runtime via in-game/console `/whitelist` commands; changes made this way are not overwritten by later rebuilds.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    name = "Notch";
    uuid = "069a79f4-44e9-4726-a5be-fca90e38aaf5";
  }
]
```

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.whitelist.entries.*.name`

The player's username.

**Type:** `string`

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)

## `services.pumpkin.whitelist.entries.*.uuid`

The player's UUID, in dashed form.

**Type:** `string`

**Declared in:** [nixos/modules/services/games/pumpkin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/games/pumpkin.nix)
