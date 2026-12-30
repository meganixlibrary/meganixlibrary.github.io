---
title: "Graphics processing unit"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Graphics_processing_unit"
license: "GFDL-1.3-or-later"
aliases: ["GPU"]
categories: ["Graphics"]
revision: 881516
updated: "2026-07-15"
---

# Graphics processing unit

**Related articles**

- [NVIDIA](NVIDIA.md)
- [AMDGPU](AMDGPU.md)
- [Intel](Intel_graphics.md)
- [Wayland](Wayland.md)
- [Xorg](Xorg.md)
- [OpenGL](OpenGL.md)
- [Vulkan](Vulkan.md)
- [Hardware video acceleration](Hardware_video_acceleration.md)
- [External GPU](External_GPU.md)

A [graphics processing unit](https://en.wikipedia.org/wiki/Graphics_processing_unit) (GPU) is the hardware in your computer that generates the video feed that appears on your display. They are present in two device types: [Integrated Graphics Processors](https://en.wikipedia.org/wiki/Graphics_processing_unit#Integrated_graphics_processing_unit) (IGP) and dedicated (or discrete) graphics, also known as [graphics cards](https://en.wikipedia.org/wiki/Graphics_card). The acronym is often abused to refer to the graphics card as a whole.

Their ease to perform parallel calculation has given birth to [general-purpose computing on graphics processing units](General-purpose_computing_on_graphics_processing_units.md) (GPGPU).

## Installation

The Linux kernel includes open-source video drivers and support for hardware accelerated framebuffers. However, userland support is required for [OpenGL](OpenGL.md), [Vulkan](Vulkan.md), 2D acceleration in [Xorg](Xorg.md) and [hardware video acceleration](Hardware_video_acceleration.md).

First, identify the graphics card (the *Subsystem* output shows the specific model):

```
$ lspci -vnnd ::03xx
```

> **Tip:** `::03` here means "[Display controller](https://admin.pci-ids.ucw.cz/read/PD/03) PCI device class", and `xx` stands for "any subclass of the class".

Then, installing its video driver is required. See the tables below for the three major vendors.

For 32-bit software, enable the [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) repository and install *lib32-* prefixed userspace drivers, such as [lib32-mesa](https://archlinux.org/packages/?name=lib32-mesa), [lib32-vulkan-radeon](https://archlinux.org/packages/?name=lib32-vulkan-radeon), [lib32-nvidia-utils](https://archlinux.org/packages/?name=lib32-nvidia-utils), etc.

For X11, other [Device Dependent X (DDX)](https://dri.freedesktop.org/wiki/DDX/) drivers can be found in the [xorg-drivers](https://archlinux.org/groups/x86_64/xorg-drivers/) group or searching for [xf86-video](https://aur.archlinux.org/packages?K=xf86-video). In most cases, you do not need to install any DDX drivers; see [Xorg#Drivers](Xorg.md#drivers) for details.

### AMD

AMD supports the open source driver. A proprietary driver was provided before but it is no longer packaged. [\[1\]](https://www.amd.com/en/resources/support-articles/release-notes/RN-AMDGPU-UNIFIED-LINUX-25-10-1.html)[\[2\]](https://lists.archlinux.org/archives/list/aur-requests@lists.archlinux.org/thread/P5XHCIBVBY7PBPUC7AV3QD4CTROCRYSG/#KPTEHMZ2GPTRMXR37D25HJ4HY2KYPVKJ)

> **Tip:** For a translation of model names (e.g. *Radeon RX 6600*) to GPU family (e.g. *RDNA 2*), see [Wikipedia:List of AMD graphics processing units#Features overview](https://en.wikipedia.org/wiki/List_of_AMD_graphics_processing_units#Features_overview).

See [Hardware video acceleration#Comparison tables](Hardware_video_acceleration.md#comparison-tables) for details on [VA-API](Hardware_video_acceleration.md) support per GPU family.

| Documentation | GPU family | DRM driver | OpenGL | Vulkan | VA-API |
|---|---|---|---|---|---|
| [AMDGPU](AMDGPU.md) | GCN 3 and later (e.g. RDNA 1-4) | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | [vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon) | [mesa](https://archlinux.org/packages/?name=mesa) |
| [AMDGPU](AMDGPU.md)¹ / [ATI](ATI.md) | GCN 1&2 | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | Depends on the chosen driver | [mesa](https://archlinux.org/packages/?name=mesa) |
| [ATI](ATI.md) | TeraScale 1-3 | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | None | [mesa](https://archlinux.org/packages/?name=mesa) |
| [ATI](ATI.md) | R300 through R500 | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | None | None |
| [ATI](ATI.md) | R100 & R200 | Included in [Linux](Kernel.md) | [mesa-amber](https://archlinux.org/packages/?name=mesa-amber) | None | None |
| [ATI](ATI.md) | Rage 4 and older | Not available [\[3\]](https://www.x.org/wiki/RadeonFeature/)[\[4\]](https://www.phoronix.com/news/Linux-6.3-Dropping-Old-DRM) |  |  |  |

1. Enabled by default since [linux](https://archlinux.org/packages/?name=linux)≥6.19, can be manually chosen otherwise.

### Intel

Intel provides and supports open source drivers, except for PowerVR-based graphics (GMA 3600 series) which are not supported.

> **Tip:** Intel's Gen *N* hardware does not refer to the generation of the CPU, it refers to the [generation of the GPU](https://en.wikipedia.org/wiki/List_of_Intel_graphics_processing_units), which is different from the generation of the CPU.

See [Hardware video acceleration#Comparison tables](Hardware_video_acceleration.md#comparison-tables) for more details on [VA-API](Hardware_video_acceleration.md) support per GPU family, only the packages are listed below.

| Documentation | GPU family | DRM driver | OpenGL | Vulkan | VA-API |
|---|---|---|---|---|---|
| [Intel graphics](Intel_graphics.md) | Gen 12.1 and later | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel)¹ | [intel-media-driver](https://archlinux.org/packages/?name=intel-media-driver) |
| [Intel graphics](Intel_graphics.md) | Gen 8 through 11 | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel)¹ | [intel-media-driver](https://archlinux.org/packages/?name=intel-media-driver)<br>or legacy [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver) |
| [Intel graphics](Intel_graphics.md) | Gen 7 & 7.5 | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel)¹ | [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver) |
| [Intel graphics](Intel_graphics.md) | Gen 5 & 6 | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | None | [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver) |
| [Intel graphics](Intel_graphics.md) | Gen 3 through 4.5 | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | None | None |
| [Intel graphics](Intel_graphics.md) | Gen 2 | Included in [Linux](Kernel.md) | [mesa-amber](https://archlinux.org/packages/?name=mesa-amber) | None | None |
| [Intel graphics](Intel_graphics.md) | Gen 1 | Not available [\[5\]](https://www.phoronix.com/news/Linux-6.3-Dropping-Old-DRM) |  |  |  |

1. Gen 7 and 7.5 have [incomplete support](https://gitlab.freedesktop.org/mesa/mesa/-/blob/d067d6e16335c5f2697f14f396c9f62fee649fdc/src/intel/vulkan_hasvk/anv_device.c#L1614), Gen 8 is limited to Vulkan 1.3.

### NVIDIA

NVIDIA does not support the fully open driver. They switched to a hybrid approach (with an open DRM driver and closed userland) in 2022.

> **Tip:** For a translation of model names (e.g. *RTX 4060*) to GPU family (e.g. *NV190*), see [nouveau wiki's code names page](https://nouveau.freedesktop.org/CodeNames.html).

See [Hardware video acceleration#NVIDIA](Hardware_video_acceleration.md#nvidia) for details on which APIs are supported, and [Hardware video acceleration#VDPAU drivers](Hardware_video_acceleration.md#vdpau-drivers) for details per GPU family.

| License | Documentation | GPU family | DRM driver | OpenGL | Vulkan |
|---|---|---|---|---|---|
| Open | [Nouveau](Nouveau.md)¹ | [Kepler (NVE0/GKXXX)](https://nouveau.freedesktop.org/CodeNames.html#NVE0) and newer | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | [vulkan-nouveau](https://archlinux.org/packages/?name=vulkan-nouveau) |
| Open | [Nouveau](Nouveau.md)¹ | [Rankine (NV30)](https://nouveau.freedesktop.org/CodeNames.html#NV30) through [Fermi (NVC0/GF1XX)](https://nouveau.freedesktop.org/CodeNames.html#NVC0) | Included in [Linux](Kernel.md) | [mesa](https://archlinux.org/packages/?name=mesa) | None |
| Open | [Nouveau](Nouveau.md)¹ | [Fahrenheit (NV04/05)](https://nouveau.freedesktop.org/CodeNames.html#NV04) through [Kelvin (NV20)](https://nouveau.freedesktop.org/CodeNames.html#NV20) | Included in [Linux](Kernel.md) | [mesa-amber](https://archlinux.org/packages/?name=mesa-amber) | None |
| Open DRM driver, proprietary userland | [NVIDIA](NVIDIA.md)¹ | [Turing (NV160/TUXXX)](https://nouveau.freedesktop.org/CodeNames.html#NV160) and newer | [nvidia-open](https://archlinux.org/packages/?name=nvidia-open) | [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) |  |
| Proprietary | [NVIDIA](NVIDIA.md)¹ | [Maxwell (NV110/GMXXX)](https://nouveau.freedesktop.org/CodeNames.html#NV110) through<br>[Ada Lovelace (NV190/ADXXX)](https://nouveau.freedesktop.org/CodeNames.html#NV190) | [nvidia-580xx-dkms](https://aur.archlinux.org/packages/nvidia-580xx-dkms/) (AUR) | [nvidia-580xx-utils](https://aur.archlinux.org/packages/nvidia-580xx-utils/) (AUR) |  |
| Proprietary | [NVIDIA](NVIDIA.md)¹ | [Kepler (NVE0/GKXXX)](https://nouveau.freedesktop.org/CodeNames.html#NVE0) | [nvidia-470xx-dkms](https://aur.archlinux.org/packages/nvidia-470xx-dkms/) (AUR) | [nvidia-470xx-utils](https://aur.archlinux.org/packages/nvidia-470xx-utils/) (AUR) |  |
| Proprietary | [NVIDIA](NVIDIA.md)¹ | [Fermi (NVC0/GF1XX)](https://nouveau.freedesktop.org/CodeNames.html#NVC0) | [nvidia-390xx-dkms](https://aur.archlinux.org/packages/nvidia-390xx-dkms/) (AUR) | [nvidia-390xx-utils](https://aur.archlinux.org/packages/nvidia-390xx-utils/) (AUR) | None |
| Proprietary | [NVIDIA](NVIDIA.md)¹ | [Tesla (NV50/G80-90-GT2XX)](https://nouveau.freedesktop.org/CodeNames.html#NV50) | [nvidia-340xx-dkms](https://aur.archlinux.org/packages/nvidia-340xx-dkms/) (AUR) | [nvidia-340xx-utils](https://aur.archlinux.org/packages/nvidia-340xx-utils/) (AUR) | None |
| Proprietary | [NVIDIA](NVIDIA.md)¹ | [Curie (NV40/G70)](https://nouveau.freedesktop.org/CodeNames.html#NV40) and older | No longer packaged |  |  |

1. For NVIDIA Optimus enabled laptop which uses an integrated video card combined with a dedicated GPU, see [NVIDIA Optimus](NVIDIA_Optimus.md).

## Loading

Most driver kernel modules should load automatically on system boot.

If it does not happen, then:

- Make sure you do **not** have `nomodeset` or `vga=` as a [kernel parameter](Kernel_parameters.md), since they require [KMS](Kernel_mode_setting.md).
- Also, check that you have not disabled the driver by using any [kernel module blacklisting](Kernel_module.md#blacklisting).

## Monitoring

Monitoring your GPU is often used to check the temperature, core and VRAM utilization, and the P-states of your GPU.

#### CLI

- **amdgpu_top** — Tool to display AMDGPU usage
  <https://github.com/Umio-Yasuno/amdgpu_top> || [amdgpu_top](https://archlinux.org/packages/?name=amdgpu_top)

- **nvtop** — GPUs process monitoring for AMD, Intel and NVIDIA
  <https://github.com/Syllo/nvtop> || [nvtop](https://archlinux.org/packages/?name=nvtop)

- **radeontop** — A GPU utilization viewer, both for the total activity percent and individual blocks. Works with ATI's R600 and newer GPUs as well as cards using the [AMDGPU](AMDGPU.md) driver
  <https://github.com/clbr/radeontop> || [radeontop](https://archlinux.org/packages/?name=radeontop)

- **nvidia-smi** — CLI monitoring tool for Fermi and newer [NVIDIA](NVIDIA.md) GPUs bundled in with NVIDIA's proprietary drivers
  <https://docs.nvidia.com/deploy/nvidia-smi/index.html> || [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils)

#### GUI

- **amdgpu_top** — Tool to display AMDGPU usage
  <https://github.com/Umio-Yasuno/amdgpu_top> || [amdgpu_top](https://archlinux.org/packages/?name=amdgpu_top)

- **AmdGuid** — A basic fan control GUI fully written in Rust.
  <https://github.com/Eraden/amdgpud> || [amdguid-wayland-bin](https://aur.archlinux.org/packages/amdguid-wayland-bin/) (AUR), [amdguid-glow-bin](https://aur.archlinux.org/packages/amdguid-glow-bin/) (AUR)

- **Radeon Profile** — A Qt5 tool to read and change current clocks of AMD Radeon cards.
  <https://github.com/emerge-e-world/radeon-profile> || [radeon-profile-git](https://aur.archlinux.org/packages/radeon-profile-git/) (AUR)

- **TuxClocker** — A Qt5 monitoring and overclocking tool.
  <https://github.com/Lurkki14/tuxclocker> || [tuxclocker](https://aur.archlinux.org/packages/tuxclocker/) (AUR)

- **Plasma System Monitor** — An interface for monitoring system sensors, process information and other system resources. Bundled in with [KDE Plasma](KDE.md).
  <https://apps.kde.org/plasma-systemmonitor/> || [plasma-systemmonitor](https://archlinux.org/packages/?name=plasma-systemmonitor)

- **LACT** — Control your AMD, Nvidia or Intel GPU on a Linux system.
  <https://github.com/ilya-zlobintsev/LACT> || [lact](https://archlinux.org/packages/?name=lact)
