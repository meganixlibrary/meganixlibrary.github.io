---
title: "QEMU: Graphics card"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Graphics_card"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Graphics card

QEMU can emulate a standard graphics card text mode using `-display curses` command line option. This allows to type text and see text output directly inside a text terminal. Alternatively, `-nographic` serves a similar purpose.

QEMU can emulate several types of VGA card. The card type is passed in the `-vga type` command line option and can be `std`, `qxl`, `vmware`, `virtio`, `cirrus` or `none`.

## std

With `-vga std` you can get a resolution of up to 2560 x 1600 pixels without requiring guest drivers. This is the default since QEMU 2.2.

## qxl

QXL is a paravirtual graphics driver with 2D support. To use it, pass the `-vga qxl` option and install drivers in the guest. You may want to use [#SPICE](spice.md) for improved graphical performance when using QXL.

On Linux guests, the `qxl` and `bochs_drm` kernel modules must be loaded in order to gain a decent performance.

Default VGA memory size for QXL devices is 16M which is sufficient to drive resolutions approximately up to QHD (2560x1440). To enable higher resolutions, [increase vga_memmb](tips-and-tricks.md#multi-monitor-support).

## vmware

Although it is a bit buggy, it performs better than std and cirrus. Install the VMware drivers [xf86-video-vmware](https://aur.archlinux.org/packages/xf86-video-vmware/) (AUR) and [xf86-input-vmmouse](https://archlinux.org/packages/?name=xf86-input-vmmouse) for Arch Linux guests.

## virtio

`virtio-vga` / `virtio-gpu` is a paravirtual 3D graphics driver based on [virgl](https://docs.mesa3d.org/drivers/virgl/). It's mature, currently supporting only Linux guests with [mesa](https://archlinux.org/packages/?name=mesa) compiled with the option `gallium-drivers=virgl`.

To enable 3D acceleration on the guest system, select this vga with `-device virtio-vga-gl` and enable the OpenGL context in the display device with `-display sdl,gl=on` or `-display gtk,gl=on` for the SDL and GTK display output respectively. Successful configuration can be confirmed looking at the kernel log in the guest:

`# dmesg | grep drm`
```
[drm] pci: virtio-vga detected
[drm] virgl 3d acceleration enabled
```

To enable [Vulkan](../Vulkan.md) support in the guest, use options like `-device virtio-vga-gl,hostmem=2G,blob=true,venus=true` and [install](../Help/Reading.md#installation-of-packages) the [vulkan-virtio](https://archlinux.org/packages/?name=vulkan-virtio) in the guest system [\[5\]](https://gist.github.com/peppergrayxyz/fdc9042760273d137dddd3e97034385f).

DRM native context is also available since QEMU 11.0. The usage is `-device virtio-vga-gl,hostmem=8G,blob=on,drm_native_context=on`.

## cirrus

The cirrus graphical adapter was the default [before 2.2](https://wiki.qemu.org/ChangeLog/2.2#VGA). It [should not](https://www.kraxel.org/blog/2014/10/qemu-using-cirrus-considered-harmful/) be used on modern systems.

## none

This is like a PC that has no VGA card at all. You would not even be able to access it with the `-vnc` option. Also, this is different from the `-nographic` option which lets QEMU emulate a VGA card, but disables the SDL display.
