---
title: "services.mattermost"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mattermost"
license: "MIT"
options: 36
---

# services.mattermost

## `services.mattermost.enable`

Whether to enable Mattermost chat server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.package`

The mattermost package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mattermost
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.configDir`

Mattermost config directory.

**Type:** `absolute path`

**Default:**

```nix
''
  if versionAtLeast config.system.stateVersion "25.05" then
    "/etc/mattermost"
  else
    "''${config.services.mattermost.dataDir}/config";
''
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.dataDir`

Mattermost working directory.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/mattermost"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.create`

Create a local PostgreSQL database for Mattermost automatically.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.extraConnectionOptions`

Extra options that are placed in the connection URI's query parameters.

**Type:** `attribute set of (signed integer or string)`

**Default:**

```nix
''
  {
    sslmode = "disable";
    connect_timeout = 60;
  }
''
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.fromEnvironment`

Use services.mattermost.environmentFile to configure the database instead of writing the database URI to the Nix store. Useful if you use password authentication with peerAuth set to false.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.host`

Host to use for the database. Can also be set to a path if you'd like to connect to a socket using a username and password.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.name`

Local Mattermost database name.

**Type:** `string`

**Default:**

```nix
"mattermost"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.password`

Password for local Mattermost database user. If set and peerAuth is not true, will cause a warning nagging you to use environmentFile instead since it will end up in the Nix store.

**Type:** `string`

**Default:**

```nix
"mmpgsecret"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.peerAuth`

If set, will use peer auth instead of connecting to a Postgres server. Use services.mattermost.database.socketPath to configure the socket path.

**Type:** `boolean`

**Default:**

```nix
''
  versionAtLeast config.system.stateVersion "25.05" && config.services.mattermost.database.host == "localhost"
''
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.port`

Port to use for the database.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Example:**

```nix
1234
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.socketPath`

The database socket path.

**Type:** `absolute path`

**Default:**

```nix
"/run/postgresql"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.database.user`

Local Mattermost database username.

**Type:** `string`

**Default:**

```nix
"mattermost"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.environment`

Extra environment variables to export to the Mattermost process from the systemd unit configuration.

**Type:** `attribute set of (signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MM_SERVICESETTINGS_SITEURL = "http://example.com";
}
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.environmentFile`

Environment file (see [`systemd.exec(5)`](https://www.freedesktop.org/software/systemd/man/systemd.exec.html) "EnvironmentFile=" section for the syntax) which sets config options for mattermost (see [the Mattermost documentation](https://docs.mattermost.com/configure/configuration-settings.html#environment-variables)).

Settings defined in the environment file will overwrite settings set via Nix or via the `services.mattermost.extraConfig` option.

Useful for setting config options without their value ending up in the (world-readable) Nix store, e.g. for a database password.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.group`

Group which runs the Mattermost service.

**Type:** `string`

**Default:**

```nix
"mattermost"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.host`

Host or address that this Mattermost instance listens on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.logDir`

Mattermost log directory.

**Type:** `absolute path`

**Default:**

```nix
''
  if versionAtLeast config.system.stateVersion "25.05" then "/var/log/mattermost"
  else "''${config.services.mattermost.dataDir}/logs";
''
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.matterircd.enable`

Whether to enable Mattermost IRC bridge.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.matterircd.package`

The matterircd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.matterircd
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.matterircd.parameters`

Set commandline parameters to pass to matterircd. See <https://github.com/42wim/matterircd#usage> for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-mmserver chat.example.com"
  "-bind [::]:6667"
]
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.mutableConfig`

Whether the Mattermost config.json is writeable by Mattermost.

Most of the settings can be edited in the system console of Mattermost if this option is enabled. A template config using the options specified in services.mattermost will be generated but won't be overwritten on changes or rebuilds.

If this option is disabled, persistent changes in the system console won't be possible (the default). If a config.json is present, it will be overwritten at service start!

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.plugins`

Plugins to add to the configuration. Overrides any installed if non-null. This is a list of paths to .tar.gz files or derivations evaluating to .tar.gz files. You can use `mattermost.buildPlugin` to build plugins; see the NixOS documentation for more details.

**Type:** `list of (absolute path or package)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
"[ ./com.github.moussetc.mattermost.plugin.giphy-2.0.0.tar.gz ]"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.pluginsBundle`

Derivation building to a directory of plugin tarballs. This overrides [`services.mattermost.plugins`](#servicesmattermostplugins) if provided.

**Type:** `null or package`

**Default:**

```nix
''
  All entries in {config}`services.mattermost.plugins`, repacked
''
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.port`

Port for Mattermost server to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8065
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.preferNixConfig`

If both mutableConfig and this option are set, the Nix configuration will take precedence over any settings configured in the server console.

**Type:** `boolean`

**Default:**

```nix
''
  versionAtLeast config.system.stateVersion "25.05";
''
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.settings`

Additional configuration options as Nix attribute set in config.json schema.

**Type:** `JSON value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.siteName`

Name of this Mattermost site.

**Type:** `string`

**Default:**

```nix
"Mattermost"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.siteUrl`

URL this Mattermost instance is reachable under, without trailing slash.

**Type:** `string`

**Example:**

```nix
"https://chat.example.com"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.socket.enable`

Whether to enable Mattermost control socket.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.socket.export`

Whether to enable Export socket control to system environment variables.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.socket.path`

Default location for the Mattermost control socket used by `mmctl`.

**Type:** `absolute path`

**Default:**

```nix
"\${config.mattermost.dataDir}/mattermost.sock"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.telemetry.enableDiagnostics`

True if we should enable sending diagnostic data. This reaches out to Mattermost's servers: https://docs.mattermost.com/manage/telemetry.html#error-and-diagnostics-reporting-feature

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.telemetry.enableSecurityAlerts`

True if we should enable security update checking. This reaches out to Mattermost's servers: https://docs.mattermost.com/manage/telemetry.html#security-update-check-feature

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)

## `services.mattermost.user`

User which runs the Mattermost service.

**Type:** `string`

**Default:**

```nix
"mattermost"
```

**Declared in:** [nixos/modules/services/web-apps/mattermost.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/mattermost.nix)
