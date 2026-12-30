---
title: "services.minidlna"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.minidlna"
license: "MIT"
options: 15
---

# services.minidlna

## `services.minidlna.enable`

Whether to enable MiniDLNA, a simple DLNA server. Consider adding `openFirewall = true` into your config.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.package`

The minidlna package to use.

**Type:** `package`

**Default:**

```nix
pkgs.minidlna
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.openFirewall`

Whether to enable opening HTTP (TCP) and SSDP (UDP) ports in the firewall.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings`

Configuration for `minidlna.conf(5)`.

**Type:** `open submodule of attribute set of (atom (null, bool, int, float or string) or a list of them for duplicate keys)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.enable_subtitles`

Enable subtitle support on unknown clients.

**Type:** `one of "yes", "no"`

**Default:**

```nix
"yes"
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.enable_tivo`

Support for streaming .jpg and .mp3 files to a TiVo supporting HMO.

**Type:** `one of "yes", "no"`

**Default:**

```nix
"no"
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.db_dir`

Specify the directory to store database and album art cache.

**Type:** `absolute path`

**Default:**

```nix
"/var/cache/minidlna"
```

**Example:**

```nix
"/tmp/minidlna"
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.friendly_name`

Name that the server presents to clients.

**Type:** `string`

**Default:**

```nix
config.networking.hostName
```

**Example:**

```nix
"rpi3"
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.inotify`

Whether to enable inotify monitoring to automatically discover new files.

**Type:** `one of "yes", "no"`

**Default:**

```nix
"no"
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.log_level`

Defines the type of messages that should be logged and down to which level of importance.

**Type:** `string`

**Default:**

```nix
"warn"
```

**Example:**

```nix
"general,artwork,database,inotify,scanner,metadata,http,ssdp,tivo=warn"
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.media_dir`

Directories to be scanned for media files. The `A,` `V,` `P,` prefixes restrict a directory to audio, video or image files. The directories must be accessible to the `minidlna` user account.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/data/media"
  "V,/home/alice/video"
]
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.notify_interval`

The interval between announces (in seconds). Instead of waiting for announces, you should set `openFirewall` option to use SSDP discovery. Lower values (e.g. 30 seconds) should be used if your network is blocking the SSDP multicast. Some relevant information can be found [here](https://sourceforge.net/p/minidlna/discussion/879957/thread/1389d197/).

**Type:** `signed integer`

**Default:**

```nix
90000
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.port`

Port number for HTTP traffic (descriptions, SOAP, media transfer).

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8200
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.root_container`

Use a different container as the root of the directory tree presented to clients.

**Type:** `string`

**Default:**

```nix
"B"
```

**Example:**

```nix
"."
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)

## `services.minidlna.settings.wide_links`

Set this to yes to allow symlinks that point outside user-defined `media_dir`.

**Type:** `one of "yes", "no"`

**Default:**

```nix
"no"
```

**Declared in:** [nixos/modules/services/networking/minidlna.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/minidlna.nix)
