---
title: "supergfxctl"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Supergfxctl"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 886732
updated: "2026-10-04"
---

# supergfxctl

**Related articles**

- [ASUS Linux](ASUS_Linux.md)
- [asusctl](Asusctl.md)

> **Warning:** supergfxctl is abandoned. Consider using [cardwire](ASUS_Linux.md#cardwire) as an alternative, as it appears to have most if not all features of supergfxctl.

[supergfxctl](https://aur.archlinux.org/packages/supergfxctl/) (AUR) is a useful utility provided by [ASUS Linux](ASUS_Linux.md). It helps with managing GPU switching functionality on hybrid laptops.

While supergfxctl was originally designed with ASUS [Optimus](NVIDIA_Optimus.md) laptops in mind, it has since evolved into a standalone tool that functions with any laptops with [hybrid graphics](Hybrid_graphics.md).

## Pre-installation

For Optimus laptops make sure that the [NVIDIA](NVIDIA.md) drivers are installed. Do not install [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel). Remove [optimus-manager-git](https://aur.archlinux.org/packages/optimus-manager-git/) (AUR) and [bumblebee](https://archlinux.org/packages/?name=bumblebee) if they are installed and make sure no residual configs for [NVIDIA](NVIDIA.md), [Intel](Intel_graphics.md) and/or any PRIME managers are located in the following locations:

- `/etc/X11/xorg.conf.d/`
- `/etc/modprobe.d/`
- `/etc/udev/rules.d/`

### Initramfs and kernel parameters

If your laptop has a dedicated NVIDIA GPU then you need to set some [kernel parameters](Kernel_parameters.md), see [NVIDIA#DRM kernel mode setting](NVIDIA.md#drm-kernel-mode-setting) for instructions. If your laptop has a dedicated AMD GPU then no extra steps are required.

## Installation

Installation can be done through ASUS Linux's own [repository](https://wiki.archlinux.org/title/Unofficial_user_repositories#g14). You can also [install](Help/Reading.md#installation-of-packages) the [supergfxctl](https://aur.archlinux.org/packages/supergfxctl/) (AUR) package. Then, [enable](Help/Reading.md#control-of-systemd-units) `supergfxd.service`.

## Configuration

Settings are stored at `/etc/supergfxd.conf`. An example configuration file is as follows:

`/etc/supergfxd.conf`
```
{
  "mode": "Hybrid",
  "vfio_enable": false,
  "vfio_save": false,
  "always_reboot": false,
  "no_logind": false,
  "logout_timeout_s": 180,
  "hotplug_type": "None"
}
```

## Usage

Supergfxctl supports the following modes, `Integrated`, `Hybrid` and `VFIO`. It has the ability to detect if a mux switch is in use for `AsusMuxDgpu` mode. There is also an `NvidiaNoModeSet` option that reboots the system with the [NVIDIA](NVIDIA.md) GPU [kernel module](Kernel_module.md) disabled.

Using the MUX switch requires that you are running [asusctl](Asusctl.md), for details please see [asusctl#Using the MUX switch](Asusctl.md#using-the-mux-switch).

### Show supported modes

The following command is used to display all the modes your laptop supports:

```
$ supergfxctl -s
```

### Get current mode

The following command is used to query the current GPU mode:

```
$ supergfxctl -g
```

### Switch modes

The following command is used to switch the current GPU mode to `Hybrid`:

```
$ supergfxctl -m Hybrid
```

## Post launch configuration

### Using supergfxctl for GPU passthrough (VFIO)

[VFIO](PCI_passthrough_via_OVMF.md) GPU passthrough can be enabled by editing `/etc/supergfxd.conf`. In this configuration file, it is also recommended to change the `hotplug_type` value to `Asus`, instead of `None` as is documented [upstream](https://gitlab.com/asus-linux/supergfxctl).

`/etc/supergfxd.conf`
```
{
"vfio_enable": true,
"hotplug_type": "Asus"
}
```

See the [ASUS Linux VFIO guide](https://asus-linux.org/guides/vfio-guide/) for details.

### Using supergfxctl and the MUX switch

If the system is in `Hybrid` mode, *prime-run* from [nvidia-prime](https://archlinux.org/packages/?name=nvidia-prime) can be used to run programs on the discrete GPU. This does not break applications while the MUX switch is enabled, so it can be used wherever more graphics performance is needed.

### Using supergfxctl with a Wayland client

Since [Wayland](Wayland.md) supports multiple GPUs simultaneously, users do not need to install supergfxctl unless they want to use VFIO or further limit power consumption. `AsusMuxDgpu` mode can be switched with asusctl, see [asusctl#Using the MUX switch](Asusctl.md#using-the-mux-switch) for details.

## Graphical utilities

Users of [GNOME](GNOME.md) & [KDE](KDE.md) can make use of desktop environment add-ons to control *supergfxctl* from their desktop. The following is a list of these including links:

| Name | Desktop | Link |
|---|---|---|
| GPU Supergfxctl Switch | Gnome (46+) | <https://extensions.gnome.org/extension/7018/gpu-supergfxctl-switch/> |
| supergfxctl-gex | Gnome | <https://extensions.gnome.org/extension/5344/supergfxctl-gex/> |
| plasma6-applets-supergfxctl | KDE Plasma | [plasma6-applets-supergfxctl](https://aur.archlinux.org/packages/plasma6-applets-supergfxctl/) (AUR) |
| rog-control-center | Any | [rog-control-center](https://archlinux.org/packages/?name=rog-control-center) |
