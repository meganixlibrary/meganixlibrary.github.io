---
title: "Hardware raytracing"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Hardware_raytracing"
license: "GFDL-1.3-or-later"
categories: ["Gaming", "Hardware"]
revision: 869833
updated: "2026-03-24"
---

# Hardware raytracing

> **This article or section needs expansion.** **Reason:** This article needs feedback from users with compatible Intel & AMD hardware to expand its scope and accuracy (Discuss in [Talk:Hardware raytracing](https://wiki.archlinux.org/title/Talk:Hardware_raytracing))

This page will serve as a guide to the current state of Hardware raytracing support on Linux as well as provide information on how to set everything up.

In all cases it is assumed you will be running the game through Proton, VKD3D is required, DXVK will not work.

> **Note:** Using raytracing requires that you set some [environment variables](Environment_variables.md), these can be set [globally](Environment_variables.md#globally) or [per user](Environment_variables.md#per-user).

## AMD

AMD RDNA2 GPUs offer hardware raytracing support through onboard compute units, current performance is mixed. Since mesa 23, raytracing is enabled on a per game basis, and from [mesa](OpenGL.md) 23.2 raytracing will be enabled by default for all applications.

- **GPU** - AMD RDNA2 series or newer
- **Driver** - [mesa](https://archlinux.org/packages/?name=mesa) 23 or newer, [vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon)

### Usage

For mesa versions below 23.2, use the following [environment variables](Environment_variables.md):

```
RADV_PERFTEST='rt'
```

## Intel

Intel ARC GPUs offer hardware raytracing support through onboard TSUs, current performance is mixed.

- **GPU** - Intel ARC GD/2 series or newer
- **Driver** - [mesa](https://archlinux.org/packages/?name=mesa) 22.3 or newer, [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel)
- **Kernel** - [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel) (firmware is needed for [GuC support](Intel_graphics.md#enable-guc--huc-firmware-loading))

### Usage

Use the following [environment variables](Environment_variables.md):

```
VKD3D_CONFIG=dxr11,dxr
```

## NVIDIA

NVIDIA's raytracing implementation for Linux is pretty much on par with Windows, that is to say, with supported hardware and the correct drivers RTX works well on Linux.

- **GPU** - Any card with the RTX moniker (RTX 2060+, RTX 3050+, RTX 4050+)
- **Driver** - *nvidia* or [nvidia-open](https://archlinux.org/packages/?name=nvidia-open) with [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) and [nvidia-settings](https://archlinux.org/packages/?name=nvidia-settings) (with their lib32 variants). Driver version 510.60.02 or newer.

> **Note:** Some outdated guides still recommend setting the following [environment variables](Environment_variables.md) manually:
> ```
> VKD3D_CONFIG=dxr11,dxr
> PROTON_ENABLE_NVAPI=1
> PROTON_ENABLE_NGX_UPDATER=1
> ```
>
> Starting with Proton 8/9 and vkd3d-proton ≥ 2.11, these flags are no longer required: everything is now enabled by default.

## Testing

[Install](Help/Reading.md#installation-of-packages) the package [raytracinginvulkan-git](https://aur.archlinux.org/packages/raytracinginvulkan-git/) (AUR) then from a terminal run:

```
$ cd /opt/raytracinginvulkan/bin/
$ ./RayTracer
```
