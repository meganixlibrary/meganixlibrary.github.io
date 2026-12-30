---
title: "services.ustreamer"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ustreamer"
license: "MIT"
options: 6
---

# services.ustreamer

## `services.ustreamer.enable`

Whether to enable µStreamer, a lightweight MJPEG-HTTP streamer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/ustreamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/ustreamer.nix)

## `services.ustreamer.package`

The ustreamer package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ustreamer
```

**Declared in:** [nixos/modules/services/video/ustreamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/ustreamer.nix)

## `services.ustreamer.autoStart`

Wether to start µStreamer on boot. Disabling this will use socket activation. The service will stop gracefully after some inactivity. Disabling this will set `--exit-on-no-clients=300`

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/video/ustreamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/ustreamer.nix)

## `services.ustreamer.device`

The v4l2 device to stream.

**Type:** `absolute path`

**Default:**

```nix
"/dev/video0"
```

**Example:**

```nix
"/dev/v4l/by-id/usb-0000_Dummy_abcdef-video-index0"
```

**Declared in:** [nixos/modules/services/video/ustreamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/ustreamer.nix)

## `services.ustreamer.extraArgs`

Extra arguments to pass to `ustreamer`. See `ustreamer(1)`

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--resolution=1920x1080"
]
```

**Declared in:** [nixos/modules/services/video/ustreamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/ustreamer.nix)

## `services.ustreamer.listenAddress`

Address to expose the HTTP server. This accepts values for ListenStream= defined in [`systemd.socket(5)`](https://www.freedesktop.org/software/systemd/man/systemd.socket.html)

**Type:** `string`

**Default:**

```nix
"0.0.0.0:8080"
```

**Example:**

```nix
"/run/ustreamer.sock"
```

**Declared in:** [nixos/modules/services/video/ustreamer.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/ustreamer.nix)
