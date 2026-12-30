---
title: "hardware.amdgpu"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.amdgpu"
license: "MIT"
options: 7
---

# hardware.amdgpu

## `hardware.amdgpu.initrd.enable`

Whether to enable loading `amdgpu` kernelModule in stage 1. Can fix lower resolution in boot screen during initramfs phase .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/amdgpu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/amdgpu.nix)

## `hardware.amdgpu.legacySupport.enable`

Whether to enable using `amdgpu` kernel driver instead of `radeon` for Southern Islands (Radeon HD 7000) series and Sea Islands (Radeon HD 8000) series cards. Note: this removes support for analog video outputs, which is only available in the `radeon` driver .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/amdgpu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/amdgpu.nix)

## `hardware.amdgpu.opencl.enable`

Whether to enable OpenCL support using ROCM runtime library.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/amdgpu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/amdgpu.nix)

## `hardware.amdgpu.overdrive.enable`

Whether to enable `amdgpu` overdrive mode for overclocking.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/amdgpu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/amdgpu.nix)

## `hardware.amdgpu.overdrive.ppfeaturemask`

Sets the `amdgpu.ppfeaturemask` kernel option. It can be used to enable the overdrive bit. Default is `0xfffd7fff` as it is less likely to cause flicker issues. Setting it to `0xffffffff` enables all features, but also can be unstable. See [the kernel documentation](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/gpu/drm/amd/include/amd_shared.h#n169) for more information.

**Type:** `string`

**Default:**

```nix
"0xfffd7fff"
```

**Example:**

```nix
"0xffffffff"
```

**Declared in:** [nixos/modules/services/hardware/amdgpu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/amdgpu.nix)

## `hardware.amdgpu.zluda.enable`

Whether to enable CUDA support using ZLUDA runtime library.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/amdgpu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/amdgpu.nix)

## `hardware.amdgpu.zluda.package`

The zluda package to use.

**Type:** `package`

**Default:**

```nix
pkgs.zluda
```

**Declared in:** [nixos/modules/services/hardware/amdgpu.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/amdgpu.nix)
