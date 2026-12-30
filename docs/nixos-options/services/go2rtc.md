---
title: "services.go2rtc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.go2rtc"
license: "MIT"
options: 6
---

# services.go2rtc

## `services.go2rtc.enable`

Whether to enable go2rtc streaming server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/go2rtc/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/go2rtc/default.nix)

## `services.go2rtc.package`

The go2rtc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.go2rtc
```

**Declared in:** [nixos/modules/services/video/go2rtc/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/go2rtc/default.nix)

## `services.go2rtc.settings`

go2rtc configuration as a Nix attribute set.

See the [wiki](https://github.com/AlexxIT/go2rtc/blob/master/internal/app/README.md) for possible configuration options.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/video/go2rtc/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/go2rtc/default.nix)

## `services.go2rtc.settings.api.listen`

API listen address, conforming to a Go address string.

**Type:** `string`

**Default:**

```nix
":1984"
```

**Example:**

```nix
"127.0.0.1:1984"
```

**Declared in:** [nixos/modules/services/video/go2rtc/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/go2rtc/default.nix)

## `services.go2rtc.settings.ffmpeg.bin`

The ffmpeg package to use for transcoding.

**Type:** `absolute path`

**Default:**

```nix
lib.getExe pkgs.ffmpeg-headless
```

**Declared in:** [nixos/modules/services/video/go2rtc/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/go2rtc/default.nix)

## `services.go2rtc.settings.streams`

Stream source configuration. Multiple source types are supported.

Check the [configuration reference](https://github.com/AlexxIT/go2rtc/blob/v1.9.15/README.md#module-streams) for possible options.

**Type:** `attribute set of (string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  cam1 = "onvif://admin:password@192.168.1.123:2020";
  cam2 = "tcp://192.168.1.123:12345";
}
```

**Declared in:** [nixos/modules/services/video/go2rtc/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/go2rtc/default.nix)
