---
title: "services.frigate"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.frigate"
license: "MIT"
options: 15
---

# services.frigate

## `services.frigate.enable`

Whether to enable Frigate NVR.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.package`

The frigate package to use.

**Type:** `package`

**Default:**

```nix
pkgs.frigate
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.checkConfig`

Whether to check the configuration at build time.

**Type:** `boolean`

**Default:**

```nix
pkgs.stdenv.buildPlatform.canExecute pkgs.stdenv.hostPlatform && !(pkgs.stdenv.hostPlaform.isAarch64)
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.hostname`

Hostname of the nginx vhost to configure.

Only nginx is supported by upstream for direct reverse proxying.

**Type:** `string`

**Example:**

```nix
"frigate.exampe.com"
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.preCheckConfig`

This script gets run before the config is checked. It can be used to, e.g., set environment variables needed or transform the config (available as `$out`) to make it checkable in the sandbox.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings`

Frigate configuration as a nix attribute set.

See the project documentation for how to configure frigate.

- [Creating a config file](https://docs.frigate.video/guides/getting_started)
- [Configuration reference](https://docs.frigate.video/configuration/index)

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.cameras`

Attribute set of cameras configurations.

<https://docs.frigate.video/configuration/cameras>

**Type:** `attribute set of (open submodule of (YAML 1.1 value))`

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.cameras.<name>.ffmpeg.inputs`

List of inputs for this camera.

**Type:** `list of (open submodule of (YAML 1.1 value))`

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.cameras.<name>.ffmpeg.inputs.*.path`

Stream URL

**Type:** `string`

**Example:**

```nix
"rtsp://192.0.2.1:554/rtsp"
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.cameras.<name>.ffmpeg.inputs.*.roles`

List of roles for this stream

**Type:** `list of (one of "audio", "detect", "record")`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "detect"
  "record"
]
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.database.path`

Path to the SQLite database used

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/frigate/frigate.db"
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.ffmpeg.path`

Package providing the ffmpeg and ffprobe executables below the bin/ directory.

**Type:** `string or package convertible to it`

**Default:**

```nix
<derivation ffmpeg-headless-9.0.2>
```

**Example:**

```nix
pkgs.ffmpeg-full
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.mqtt.enabled`

Whether to enable MQTT support.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.settings.mqtt.host`

MQTT server hostname

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"mqtt.example.com"
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)

## `services.frigate.vaapiDriver`

Force usage of a particular VA-API driver for video acceleration. Use together with `settings.ffmpeg.hwaccel_args`.

Setting this *is not required* for VA-API to work, but it can help steer VA-API towards the correct card if you have multiple.

> **Note:** For VA-API to work you must enable [`hardware.graphics.enable`](../hardware/graphics.md#hardwaregraphicsenable) (sufficient for AMDGPU) and pass for example `pkgs.intel-media-driver` (required for Intel 5th Gen. and newer) into [`hardware.graphics.extraPackages`](../hardware/graphics.md#hardwaregraphicsextrapackages).

See also:

- <https://docs.frigate.video/configuration/hardware_acceleration>
- <https://docs.frigate.video/configuration/ffmpeg_presets#hwaccel-presets>

**Type:** `null or one of "i965", "iHD", "nouveau", "vdpau", "nvidia", "radeonsi"`

**Default:**

```nix
null
```

**Example:**

```nix
"radeonsi"
```

**Declared in:** [nixos/modules/services/video/frigate.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/frigate.nix)
