---
title: "services.uvcvideo"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.uvcvideo"
license: "MIT"
options: 2
---

# services.uvcvideo

## `services.uvcvideo.dynctrl.enable`

Whether to enable `uvcvideo` dynamic controls.

Note that enabling this brings the `uvcdynctrl` tool into your environment and register all dynamic controls from specified `packages` to the `uvcvideo` driver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/video/uvcvideo/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/uvcvideo/default.nix)

## `services.uvcvideo.dynctrl.packages`

List of packages containing `uvcvideo` dynamic controls rules. All files found in `«pkg»/share/uvcdynctrl/data` will be included.

Note that these will serve as input to the `libwebcam` package which through its own `udev` rule will register the dynamic controls from specified packages to the `uvcvideo` driver.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.tiscamera ]
```

**Declared in:** [nixos/modules/hardware/video/uvcvideo/default.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/uvcvideo/default.nix)
