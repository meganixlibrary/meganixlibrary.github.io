---
title: "services.v4l2-relayd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.v4l2-relayd"
license: "MIT"
options: 12
---

# services.v4l2-relayd

## `services.v4l2-relayd.instances`

v4l2-relayd instances to be created.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  example = {
    cardLabel = "Example card";
    input.pipeline = "videotestsrc";
  };
}
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.enable`

Whether to enable this v4l2-relayd instance.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.bufferCount`

How many buffers to allocate for the v4l2loopback device. The program default of 2 is not enough for consuming GStreamer.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
8
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.cardLabel`

The name the camera will show up as.

**Type:** `string`

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.extraPackages`

Extra packages to add to `GST_PLUGIN_PATH` for the instance.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.input.format`

The video-format to read from input-stream.

**Type:** `string`

**Default:**

```nix
"YUY2"
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.input.framerate`

The framerate to read from input-stream.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
30
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.input.height`

The height to read from input-stream.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
720
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.input.pipeline`

The gstreamer-pipeline to use for the input-stream.

**Type:** `string`

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.input.width`

The width to read from input-stream.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
1280
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.name`

The name of the instance.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)

## `services.v4l2-relayd.instances.<name>.output.format`

The video-format to write to output-stream.

**Type:** `string`

**Default:**

```nix
"YUY2"
```

**Declared in:** [nixos/modules/services/video/v4l2-relayd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/video/v4l2-relayd.nix)
