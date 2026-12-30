---
title: "services.photoview"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.photoview"
license: "MIT"
options: 20
---

# services.photoview

## `services.photoview.enable`

Whether to enable Photoview, a photo gallery for self-hosted personal servers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.package`

The photoview package to use.

**Type:** `package`

**Default:**

```nix
pkgs.photoview
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.dataDir`

Directory for photoview state, cache, and database.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/photoview"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.database.host`

Database host address.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.database.name`

Database name.

**Type:** `string`

**Default:**

```nix
"photoview"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.database.passwordFile`

Path to a file containing the database password. Required when using MySQL or PostgreSQL.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.database.port`

Database port.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
5432
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.database.type`

Database engine to use.

**Type:** `one of "sqlite", "mysql", "postgres"`

**Default:**

```nix
"sqlite"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.database.user`

Database user.

**Type:** `string`

**Default:**

```nix
"photoview"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.group`

Group under which photoview runs.

**Type:** `string`

**Default:**

```nix
"photoview"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.host`

Address to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.mediaPath`

Path to the directory containing photos to be served. This directory must be readable by the photoview user.

**Type:** `absolute path`

**Example:**

```nix
"/mnt/photos"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.port`

Port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
4001
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.secretsFile`

Path to an environment file containing secrets. Can be used for MAPBOX_TOKEN or other sensitive settings.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.settings.disableFaceRecognition`

Disable face recognition feature.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.settings.disableRawProcessing`

Disable RAW photo processing.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.settings.disableVideoEncoding`

Disable video encoding with FFmpeg.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.settings.mapboxToken`

Mapbox API token for map features.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.settings.videoEncoder`

Hardware video encoder to use.

**Type:** `null or one of "h264_qsv", "h264_vaapi", "h264_nvenc"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)

## `services.photoview.user`

User account under which photoview runs.

**Type:** `string`

**Default:**

```nix
"photoview"
```

**Declared in:** [nixos/modules/services/web-apps/photoview.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/photoview.nix)
