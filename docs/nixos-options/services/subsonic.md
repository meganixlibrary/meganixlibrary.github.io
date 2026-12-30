---
title: "services.subsonic"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.subsonic"
license: "MIT"
options: 11
---

# services.subsonic

## `services.subsonic.enable`

Whether to enable Subsonic daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.contextPath`

The context path, i.e., the last part of the Subsonic URL. Typically '/' or '/subsonic'. Default '/'

**Type:** `absolute path`

**Default:**

```nix
"/"
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.defaultMusicFolder`

Configure Subsonic to use this folder for music. This option only has effect the first time Subsonic is started.

**Type:** `absolute path`

**Default:**

```nix
"/var/music"
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.defaultPlaylistFolder`

Configure Subsonic to use this folder for playlists. This option only has effect the first time Subsonic is started.

**Type:** `absolute path`

**Default:**

```nix
"/var/playlists"
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.defaultPodcastFolder`

Configure Subsonic to use this folder for Podcasts. This option only has effect the first time Subsonic is started.

**Type:** `absolute path`

**Default:**

```nix
"/var/music/Podcast"
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.home`

The directory where Subsonic will create files. Make sure it is writable.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/subsonic"
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.httpsPort`

The port on which Subsonic will listen for incoming HTTPS traffic. Set to 0 to disable.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
0
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.listenAddress`

The host name or IP address on which to bind Subsonic. Only relevant if you have multiple network interfaces and want to make Subsonic available on only one of them. The default value will bind Subsonic to all available network interfaces.

**Type:** `string`

**Default:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.maxMemory`

The memory limit (max Java heap size) in megabytes. Default: 100

**Type:** `signed integer`

**Default:**

```nix
100
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.port`

The port on which Subsonic will listen for incoming HTTP traffic. Set to 0 to disable.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4040
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)

## `services.subsonic.transcoders`

List of paths to transcoder executables that should be accessible from Subsonic. Symlinks will be created to each executable inside \${config.services.subsonic.home}/transcoders.

**Type:** `list of absolute path`

**Default:**

```nix
[ "${pkgs.ffmpeg.bin}/bin/ffmpeg" ]
```

**Declared in:** [nixos/modules/services/misc/subsonic.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/subsonic.nix)
