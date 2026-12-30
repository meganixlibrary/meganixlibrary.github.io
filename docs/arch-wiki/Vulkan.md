---
title: "Vulkan"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Vulkan"
license: "GFDL-1.3-or-later"
categories: ["Graphics", "Development"]
revision: 882740
updated: "2026-08-05"
---

# Vulkan

From [Wikipedia](https://en.wikipedia.org/wiki/Vulkan_%28API%29):

Vulkan is a low-overhead, cross-platform 3D graphics and compute API. First released in 2016, it is a successor to [OpenGL](OpenGL.md).

Learn more on [Vulkan's website](https://www.vulkan.org/learn).

## Installation

> **Note:** On hybrid graphics ([NVIDIA Optimus](NVIDIA_Optimus.md)/AMD Dynamic Switchable Graphics):
> - Vulkan is not currently officially supported by [Bumblebee](Bumblebee.md) [\[1\]](https://github.com/Bumblebee-Project/Bumblebee/issues/769) but does work with [primus_vk](https://archlinux.org/packages/?name=primus_vk).
> - The Radeon Vulkan driver now supports [PRIME](PRIME.md) [\[2\]](https://www.phoronix.com/scan.php?page=news_item&px=RADV-PRIME-Lands).

To run a Vulkan application, you will need to [install](Help/Reading.md#installation-of-packages) the [vulkan-icd-loader](https://archlinux.org/packages/?name=vulkan-icd-loader) package (and [lib32-vulkan-icd-loader](https://archlinux.org/packages/?name=lib32-vulkan-icd-loader) from the [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) repository if you also want to run 32-bit applications), as well as Vulkan drivers for your graphics card(s). There are several packages [providing](https://wiki.archlinux.org/title/PKGBUILD#provides) a *vulkan-driver* and *lib32-vulkan-driver*:

- [AMD](AMDGPU.md): [vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon) (or [lib32-vulkan-radeon](https://archlinux.org/packages/?name=lib32-vulkan-radeon))
- [Intel](Intel_graphics.md): [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel) (or [lib32-vulkan-intel](https://archlinux.org/packages/?name=lib32-vulkan-intel))
- [NVIDIA](NVIDIA.md): there are two implementations:
  - [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) (or [lib32-nvidia-utils](https://archlinux.org/packages/?name=lib32-nvidia-utils)) - NVIDIA proprietary
  - [vulkan-nouveau](https://archlinux.org/packages/?name=vulkan-nouveau) (or [lib32-vulkan-nouveau](https://archlinux.org/packages/?name=lib32-vulkan-nouveau)) - NVK (part of Mesa project)

    > **Note:** Enabling NVK also requires additional system configuration, see [Nouveau#Using the Mesa NVK Vulkan Driver](Nouveau.md#using-the-mesa-nvk-vulkan-driver) for details.

The following are software rasterizers, so that you can use it on devices that do not provide Vulkan support.

- **Lavapipe**: [vulkan-swrast](https://archlinux.org/packages/?name=vulkan-swrast) (or [lib32-vulkan-swrast](https://archlinux.org/packages/?name=lib32-vulkan-swrast))
- **SwiftShader**: [swiftshader-git](https://aur.archlinux.org/packages/swiftshader-git/) (AUR)

For Vulkan application development, you may [install](Help/Reading.md#installation-of-packages) the [vulkan-devel](https://archlinux.org/groups/x86_64/vulkan-devel/) [package group](https://wiki.archlinux.org/title/Meta_package_and_package_group). Alternatively, you can individually [install](Help/Reading.md#installation-of-packages) [vulkan-headers](https://archlinux.org/packages/?name=vulkan-headers), optionally any of [vulkan-validation-layers](https://archlinux.org/packages/?name=vulkan-validation-layers), [vulkan-man-pages](https://aur.archlinux.org/packages/vulkan-man-pages/) (AUR) and [vulkan-tools](https://archlinux.org/packages/?name=vulkan-tools) (you can find the vulkaninfo, and vkcube tools in there).

## Verification

To see which Vulkan implementations are currently installed on your system, use the following command:

```
$ ls /usr/share/vulkan/icd.d/
```

To ensure that Vulkan is working with your hardware, [install](Help/Reading.md#installation-of-packages) [vulkan-tools](https://archlinux.org/packages/?name=vulkan-tools) and use the `vulkaninfo` command to pull up relevant information about your system. If you get info about your graphics card, you will know that Vulkan is working.

```
$ vulkaninfo
```

## Switching

### Switching between devices

On systems with multiple GPUs you may need to force the usage of a specific GPU. [vulkan-mesa-implicit-layers](https://archlinux.org/packages/?name=vulkan-mesa-implicit-layers) is required for this to work. By setting `MESA_VK_DEVICE_SELECT` to `vendorID:deviceID`, you can choose the desired GPU.

To list the candidates, use:

```
$ MESA_VK_DEVICE_SELECT=list vulkaninfo
```

Appending an `!` at the end of the specified value enforces this behavior. See [Vulkan mesa device select layer environment variables](https://docs.mesa3d.org/envvars.html#vulkan-mesa-device-select-layer-environment-variables) for more information.

## Software rendering

You can install the software Vulkan rasterizer known as lavapipe, for example to debug hardware issues: [vulkan-swrast](https://archlinux.org/packages/?name=vulkan-swrast) (or [lib32-vulkan-swrast](https://archlinux.org/packages/?name=lib32-vulkan-swrast) for the 32-bit version).

The following example shows running *vulkaninfo* with the required environment variables to force a full software rendering for Vulkan and [OpenGL](OpenGL.md#mesa) (with `__GLX_VENDOR_LIBRARY_NAME=mesa` ensuring the command also works for [PRIME](PRIME.md) users):

```
$ LIBGL_ALWAYS_SOFTWARE=1 __GLX_VENDOR_LIBRARY_NAME=mesa VK_DRIVER_FILES=/usr/share/vulkan/icd.d/lvp_icd.json vulkaninfo
```

## Vulkan hardware database

The [Vulkan Hardware Database](https://vulkan.gpuinfo.org/) provides user reported GPU/driver combinations. Supplying own information is possible by using [vulkan-caps-viewer-wayland](https://aur.archlinux.org/packages/vulkan-caps-viewer-wayland/) (AUR) or [vulkan-caps-viewer-x11](https://aur.archlinux.org/packages/vulkan-caps-viewer-x11/) (AUR).

## Troubleshooting

### NVIDIA - vulkan is not working and can not initialize

#### Environment variables

Invalid or contradictory [environment variable](Environment_variables.md) values might cause Vulkan to fail, and inappropriate values can result in the use of a different GPU than intended on machines with multiple GPUs. Properly setting the variables can also help [keep a secondary GPU powered down when it is not needed](https://bbs.archlinux.org/viewtopic.php?pid=2152232#p2152232).

#### GPU switching

If your machine has multiple GPUs and Vulkan cannot see or use one of them, make sure it is not currently disabled by the BIOS/UEFI or in the kernel. See [NVIDIA Optimus](NVIDIA_Optimus.md) for an overview of the different methods of switching between GPUs.

> **This article or section needs expansion.** **Reason:** Is there a simpler way to check this information without installing an AUR package? (Discuss in [Talk:Vulkan](https://wiki.archlinux.org/title/Talk:Vulkan))

Example command to check the current status with [optimus-manager-git](https://aur.archlinux.org/packages/optimus-manager-git/) (AUR):

`$ optimus-manager --status`
```
Optimus Manager (Client) version 1.4

Current GPU mode : nvidia
GPU mode requested for next login : no change
GPU at startup : integrated
Temporary config path: no
```

#### GSP firmware

See [NVIDIA/Troubleshooting#GSP firmware](NVIDIA/Troubleshooting.md#gsp-firmware).

### No device for the display GPU found. Are the intel-mesa drivers installed?

Try to list both the intel_icd and primus_vk_wrapper configurations in VK_DRIVER_FILES

```
export VK_DRIVER_FILES=/usr/share/vulkan/icd.d/intel_icd.json:/usr/share/vulkan/icd.d/nv_vulkan_wrapper.json
```

### AMDGPU - ERROR_INITIALIZATION_FAILED after vulkaninfo

If after running `vulkaninfo` on AMD card from GCN1 or GCN2 family you got error message like:

```
ERROR at /build/vulkan-tools/src/Vulkan-Tools-1.2.135/vulkaninfo/vulkaninfo.h:240:vkEnumerateInstanceExtensionProperties failed with ERROR_INITIALIZATION_FAILED
```

Then check if you have correctly enable support for this models of graphics cards ([AMDGPU#Enable Southern Islands (SI) and Sea Islands (CIK) support](AMDGPU.md#enable-southern-islands-si-and-sea-islands-cik-support)).

One of possibility to check if gpu drivers are correctly loaded is `lspci -k`, after running this command check kernel driver of your gpu. It should be `amdgpu`.

`$ lspci -k`
```
...
01:00.0 VGA compatible controller: Advanced Micro Devices, Inc. [AMD/ATI] Curacao PRO [Radeon R7 370 / R9 270/370 OEM]
	Subsystem: Gigabyte Technology Co., Ltd Device 226c
	Kernel driver in use: amdgpu
	Kernel modules: radeon, amdgpu
...
```

Some forum threads about this problem: [\[3\]](https://bbs.archlinux.org/viewtopic.php?id=254015) [\[4\]](https://bbs.archlinux.org/viewtopic.php?id=253843)

### Vulkan applications launch slowly (30 second delay)

When invoked, Vulkan attempts to initialize the Installable Client Driver (ICD) specified by the `VK_DRIVER_FILES` [environment variable](Environment_variables.md), which points to a file (such as `/usr/share/vulkan/icd.d/nvidia_icd.json` for NVIDIA) that provides Vulkan with information about the GPU driver's path. If the variable is set to the incorrect ICD JSON file, this causes some applications (e.g. [Chromium](Chromium.md)/[Electron](Electron.md)-based apps) to undergo delayed startup until a 30-second timeout is reached.

As Vulkan tries to load NVIDIA drivers before Radeon drivers when the `nvidia_icd.json` file is present, it may be required to manually set the `VK_DRIVER_FILES=/usr/share/vulkan/icd.d/radeon_icd.json` variable in Radeon GPU setups that have the [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) package installed (such as when using [cuda](https://archlinux.org/packages/?name=cuda)).

In [hybrid graphics](Hybrid_graphics.md) setups, Vulkan may still be trying to load the NVIDIA driver even after turning off the dGPU. In that case, set `VK_DRIVER_FILES` to your iGPU driver's ICD file. You may also unset the variable completely, which seems to work, but is undefined behaviour and not recommended.
