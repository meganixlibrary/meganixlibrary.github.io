---
title: "programs.gamescope"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.gamescope"
license: "MIT"
options: 6
---

# programs.gamescope

## `programs.gamescope.enable`

Whether to enable gamescope, the SteamOS session compositing window manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gamescope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamescope.nix)

## `programs.gamescope.enableWsi`

Whether to enable gamescope-wsi, the Vulkan WSI layer, alongside gamescope.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gamescope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamescope.nix)

## `programs.gamescope.package`

The gamescope package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gamescope
```

**Declared in:** [nixos/modules/programs/gamescope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamescope.nix)

## `programs.gamescope.args`

Arguments passed to GameScope on startup.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--rt"
  "--prefer-vk-device 8086:9bc4"
]
```

**Declared in:** [nixos/modules/programs/gamescope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamescope.nix)

## `programs.gamescope.capSysNice`

Whether to enable the cap_sys_nice capability on the GameScope binary so that it may renice itself.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/gamescope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamescope.nix)

## `programs.gamescope.env`

Default environment variables available to the GameScope process, overridable at runtime.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
# for Prime render offload on Nvidia laptops.
# Also requires `hardware.nvidia.prime.offload.enable`.
{
  __NV_PRIME_RENDER_OFFLOAD = "1";
  __VK_LAYER_NV_optimus = "NVIDIA_only";
  __GLX_VENDOR_LIBRARY_NAME = "nvidia";
}
```

**Declared in:** [nixos/modules/programs/gamescope.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/gamescope.nix)
