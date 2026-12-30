---
title: "services.lavalink"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lavalink"
license: "MIT"
options: 19
---

# services.lavalink

## `services.lavalink.enable`

Whether to enable Lavalink.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.enableHttp2`

Whether to enable HTTP/2 support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.package`

The lavalink package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lavalink
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.address`

The network address to bind to.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Example:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.environmentFile`

Add custom environment variables from a file. See <https://lavalink.dev/configuration/index.html#example-environment-variables> for the full documentation.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/lavalink/passwordEnvFile"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.extraConfig`

Configuration to write to `application.yml`. See <https://lavalink.dev/configuration/#example-applicationyml> for the full documentation.

Individual configuration parameters can be overwritten using environment variables. See <https://lavalink.dev/configuration/#example-environment-variables> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  lavalink.server = {
    sources.twitch = true;

    filters.volume = true;
  };

  logging.file.path = "./logs/";
}
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.group`

The group of the service.

**Type:** `string`

**Default:**

```nix
"lavalink"
```

**Example:**

```nix
"medias"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.home`

The home directory for lavalink.

**Type:** `string`

**Default:**

```nix
"/var/lib/lavalink"
```

**Example:**

```nix
"/home/lavalink"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.jvmArgs`

Set custom JVM arguments.

**Type:** `string`

**Default:**

```nix
"-Xmx4G"
```

**Example:**

```nix
"-Djava.io.tmpdir=/var/lib/lavalink/tmp -Xmx6G"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.openFirewall`

Whether to expose the port to the network.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.password`

The password for Lavalink's authentication in plain text.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"s3cRe!p4SsW0rD"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.plugins`

A list of plugins for lavalink.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    dependency = "dev.lavalink.youtube:youtube-plugin:1.8.0";
    repository = "https://maven.lavalink.dev/snapshots";
    hash = lib.fakeHash;
    configName = "youtube";
    extraConfig = {
      enabled = true;
      allowSearch = true;
      allowDirectVideoIds = true;
      allowDirectPlaylistIds = true;
    };
  }
]
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.plugins.*.configName`

The name of the plugin to use as the key for the plugin configuration.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"youtube"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.plugins.*.dependency`

The coordinates of the plugin.

**Type:** `string`

**Example:**

```nix
"dev.lavalink.youtube:youtube-plugin:1.8.0"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.plugins.*.extraConfig`

The configuration for the plugin.

The [`services.lavalink.plugins.*.configName`](#serviceslavalinkpluginsconfigname) option must be set.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.plugins.*.hash`

The hash of the plugin.

**Type:** `string`

**Example:**

```nix
"sha256-AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA="
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.plugins.*.repository`

The plugin repository. Defaults to the lavalink releases repository.

To use the snapshots repository, use <https://maven.lavalink.dev/snapshots> instead

**Type:** `string`

**Default:**

```nix
"https://maven.lavalink.dev/releases"
```

**Example:**

```nix
"https://maven.example.com/releases"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.port`

The port that Lavalink will use.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
2333
```

**Example:**

```nix
4567
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)

## `services.lavalink.user`

The user of the service.

**Type:** `string`

**Default:**

```nix
"lavalink"
```

**Example:**

```nix
"root"
```

**Declared in:** [nixos/modules/services/audio/lavalink.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/lavalink.nix)
