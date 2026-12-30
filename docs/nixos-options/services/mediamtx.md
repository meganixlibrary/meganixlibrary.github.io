---
title: "services.mediamtx"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.mediamtx"
license: "MIT"
options: 5
---

# services.mediamtx

## `services.mediamtx.enable`

Whether to enable MediaMTX.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/mediamtx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mediamtx.nix)

## `services.mediamtx.package`

The mediamtx package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mediamtx
```

**Declared in:** [nixos/modules/services/video/mediamtx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mediamtx.nix)

## `services.mediamtx.allowVideoAccess`

Whether to enable access to video devices like cameras on the system .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/mediamtx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mediamtx.nix)

## `services.mediamtx.env`

Extra environment variables for MediaMTX

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MTX_CONFKEY = "mykey";
}
```

**Declared in:** [nixos/modules/services/video/mediamtx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mediamtx.nix)

## `services.mediamtx.settings`

Settings for MediaMTX. Refer to the defaults at <https://github.com/bluenviron/mediamtx/blob/main/mediamtx.yml>.

**Type:** `YAML 1.2 value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  paths = {
    cam = {
      runOnInit = "\${lib.getExe pkgs.ffmpeg} -f v4l2 -i /dev/video0 -f rtsp rtsp://localhost:$RTSP_PORT/$RTSP_PATH";
      runOnInitRestart = true;
    };
  };
}
```

**Declared in:** [nixos/modules/services/video/mediamtx.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/mediamtx.nix)
