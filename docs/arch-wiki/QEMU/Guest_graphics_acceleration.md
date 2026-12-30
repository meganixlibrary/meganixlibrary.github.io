---
title: "QEMU/Guest graphics acceleration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU/Guest_graphics_acceleration"
license: "GFDL-1.3-or-later"
categories: ["Virtualization", "Emulation"]
revision: 870993
updated: "2026-04-11"
---

# QEMU/Guest graphics acceleration

**Related articles**

- [PCI passthrough via OVMF](../PCI_passthrough_via_OVMF.md)
- [QEMU](../QEMU.md)
- [KVM](../KVM.md)

There are multiple methods for virtual machine graphics display which yield greatly accelerated or near bare metal performance.

## QXL video driver and SPICE client for display

[QXL/SPICE](graphics-card.md#qxl) is a high-performance display method. However, it is not designed to offer near-bare metal performance.

## PCI GPU passthrough

### PCI VGA/GPU passthrough via OVMF

[PCI passthrough](../PCI_passthrough_via_OVMF.md) currently seems to be the most popular method for optimal performance. [This forum thread](https://bbs.archlinux.org/viewtopic.php?id=162768&p=1) (now closed, and may be outdated) may be of interest for problem solving. You can use kvm switch to control desktops.

### Single GPU passthrough

Currently, [PCI passthrough](../PCI_passthrough_via_OVMF.md) works for multiple graphics cards only. However, there is a [workaround](https://gitlab.com/risingprismtv/single-gpu-passthrough/-/wikis/1%29-Preparations) for passing a single graphics card. The problem with this approach is that you have to detach the graphics card from the host and use ssh to control the host from the guest.

When you start the virtual machine, all your GUI apps will be force terminated. However, as a workaround, you can use [Xpra](../Xpra.md) to detach to another Display before starting the virtual machine and reattach the Apps to display after shutting down the virtual machine.

If you have [NVIDIA](../NVIDIA.md) GPU, you may need to dump your GPU's vBIOS using [nvflash](https://aur.archlinux.org/packages/nvflash/) (AUR) and patch it using [vBIOS Patcher](https://github.com/Matoking/NVIDIA-vBIOS-VFIO-Patcher).

### Looking Glass

There is a fairly recent passthrough method called [Looking Glass](https://looking-glass.io/). See [this guide to getting started](https://forum.level1techs.com/t/looking-glass-guides-help-and-support/122387), which provides some problem solving and user support. Looking Glass uses DXGI (MS DirectX Graphics Infrastructure) to pass complete frames captured from the virtual machine's passed-through video card, via shared memory, to the host system, where they are read (scraped) by a display client running on the bare-metal host.

Installation and configuration instructions may be found in [PCI passthrough via OVMF#Using Looking Glass to stream guest screen to the host](../PCI_passthrough_via_OVMF/special-procedures.md#using-looking-glass-to-stream-guest-screen-to-the-host).

## GPU virtualization

### LIBVF.IO

[LibVF.IO](https://github.com/Arc-Compute/libvf.io) is a Virtualization Framework (Libvirt's alternative) for simplifying the GPU Virtualization. It supports Intel (Intel GVT-g, SR-IOV), NVIDIA (NVIDIA vGPU, SR-IOV) and AMD (AMD SR-IOV). You have to create YAML configurations for each virtual machine. Currently, Intel and NVIDIA GPUs are tested, with limited support for AMD. You can follow this [setup guide](https://web.archive.org/web/20250610122846/https://arccompute.com/blog/libvfio-commodity-gpu-multiplexing/). You can also check their [Wiki](https://open-iov.org/index.php/Articles). For NVIDIA, you need to unlock the vGPU, see [#NVIDIA vGPU](Guest_graphics_acceleration.md#nvidia-vgpu) and putting it in LIBVF.IO's Optional Folder.

There is also LIME (*L*IME *I*s *M*ediated *E*mulation) for executing Windows programs in Linux.

This framework was [tested for gaming](https://www.youtube.com/watch?v=wqUjukaTqEg). By default, LibVF.IO uses Looking Glass as Virtual Display but you can change that through YAML configuration.

> **Tip:** In case you have a Ryzen CPU, you have to enable `ignore_msrs` to avoid a Windows BSOD. Always double check your guest driver version. For Nvidia GPUs, make sure `nvidia-vgpud.service` and `nvidia-vgpu-mgr.service` are [running](../Help/Reading.md#control-of-systemd-units)!

### NVIDIA vGPU

> **Warning:** According to many issues in <https://github.com/DualCoder/vgpu_unlock/issues> there is no support for recent graphics cards, as the project appears to have been abandoned. There are also open questions about the legality of this process in commercial settings.

By default, NVIDIA disabled the vGPU for consumer series (if you own an enterprise card [go ahead](https://documentation.suse.com/sles/15-SP3/html/SLES-all/article-nvidia-vgpu.html)). However, you can [unlock vGPU](https://krutavshah.github.io/GPU_Virtualization-Wiki/overview.html) for your consumer card.

You will also need a [vGPU license](https://www.nvidia.com/en-us/data-center/resources/vgpu-evaluation/), though there are some [workarounds](https://github.com/DualCoder/vgpu_unlock/issues/94#issuecomment-1072870857).

Follow [this guide](https://github.com/tuh8888/libvirt_win10_vm) to manually setup a Windows 10 guest with NVIDIA vGPU.

### SR-IOV

*S*ingle *R*oot *I/O* *V*irtualization is under development by Intel and NVIDIA New GPU Series. There are some AMD GPUs that support this technology such as [the W7100](https://forum.level1techs.com/t/how-to-sr-iov-mod-the-w7100-gpu).

#### Intel i915

The mainline Linux kernel does not yet support the feature, and you will have to install a [custom kernel from Intel](https://github.com/intel/linux-intel-lts) (also see [this GitHub issue](https://github.com/intel/linux-intel-lts/issues/33) for the current status on the mainlining efforts). There is also an i915 [DKMS](../Dynamic_Kernel_Module_Support.md) kernel module [i915-sriov-dkms](https://aur.archlinux.org/packages/i915-sriov-dkms/) (AUR) to simplify the process (also see [i915-sriov-dkms documentation](https://github.com/strongtz/i915-sriov-dkms/blob/master/docs/install-arch-host.md) for more information).

To enable the feature on the host you will have to :

- [setup IOMMU](../PCI_passthrough_via_OVMF/setting-up-iommu.md)
- [enable GuC](../Intel_graphics.md#enable-guc--huc-firmware-loading)
- proceed to [#Enabling virtual functions](Guest_graphics_acceleration.md)

#### Intel Xe

Intel GPUs based on [Xe architecture](https://en.wikipedia.org/wiki/Intel_Xe) and newer have SR-IOV with the mainline Xe kernel module.

To enable it on the host :

- [setup IOMMU](../PCI_passthrough_via_OVMF/setting-up-iommu.md)
- first [test the new experimental Xe driver](../Intel_graphics.md) to check compatibility
- proceed to [#Enabling virtual functions](Guest_graphics_acceleration.md)

#### Enabling Intel i915/Xe virtual functions

- add `i915.max_vfs=7` or `xe.max_vfs=7` (depending on your driver) [kernel parameter](../Kernel_parameters.md) where 7 is the maximum number of virtual function you will create
- edit (if you used the [i915-sriov-dkms](https://aur.archlinux.org/packages/i915-sriov-dkms/) (AUR) module) or create the file `/etc/tmpfiles.d/i915-set-sriov-numvfs.conf` to create the virtual functions on boot :

```
w /sys/devices/pci0000:00/0000:00:02.0/sriov_numvfs -    -    -    -   7
```

Don't forget to change `7` with the number of virtual functions you need.

> **Tip:** each virtual function will take memory so you might want to set this number as low as needed.

Don't forget to restart for changes on kernel and kernel parameters to take effect.

You can verify that you virtual functions have been created with `lspci`. If so, you can then use regular PCI Passthrough on the virtual functions and proceed to [#Guest setup](Guest_graphics_acceleration.md#guest-setup).

You might want to [disable the GPU virtual functions on the host](../PCI_passthrough_via_OVMF/isolating-the-gpu.md) to avoid conflict between host and guest (also see [i915-sriov-dkms documentation blocking VFs](https://github.com/strongtz/i915-sriov-dkms/blob/master/docs/block-vfs.md).

#### Guest setup

- For Xe driver on Linux Guests you will need to enable [enable GuC](../Intel_graphics.md#enable-guc--huc-firmware-loading) and [force probe the Xe driver](../Intel_graphics.md).
- For i915 driver on Linux guests you will also need to have the supporting i915 module installed using either the [intel-lts](https://github.com/intel/linux-intel-lts/tree/6.1/linux) kernel or [i915-sriov-dkms](https://aur.archlinux.org/packages/i915-sriov-dkms/) (AUR). You will also need to [enable GuC](../Intel_graphics.md#enable-guc--huc-firmware-loading).
- For Windows guests you must install the latest drivers and set the hypervisor's vendor ID to `GenuineIntel`.

### Intel-specific iGVT-g extension

iGVT-g is limited to integrated Intel graphics on past Intel CPUs (starting from Broadwell and ending with Comet Lake). This is a "software workaround" for older iGPUs that do not support SR-IOV [\[1\]](https://www.reddit.com/r/VFIO/comments/q9noan/comment/hgxlqch/?utm_source=share&utm_medium=web2x&context=3). Newer Intel iGPUs can use SR-IOV instead. For more information, see [Intel GVT-g](../Intel_GVT-g.md).

## Virgil3d virtio-gpu paravirtualized device driver

[\[2\]](https://docs.mesa3d.org/drivers/virgl.html) virtio-gpu is a paravirtualized 3d accelerated graphics driver, similar to [non-graphics virtio drivers](using-virtio-drivers.md) (see [virtio driver information](https://www.linux-kvm.org/page/Virtio) and [virtio Windows guest drivers](https://www.linux-kvm.org/page/WindowsGuestDrivers/Download_Drivers)). For Linux guests, [virtio-gpu](graphics-card.md#virtio) is fairly mature, having been available since Linux kernel version 4.4 and QEMU version 2.6. See [this Reddit Arch thread](https://www.reddit.com/r/archlinux/comments/7nmceg/kvmqemu_with_virtiogpu_virgl_support_enabled/) and [Gerd Hoffmann's blog for using this with libvirt and spice](https://www.kraxel.org/blog/2016/09/using-virtio-gpu-with-libvirt-and-spice/).

For Windows guests, there's currently an active work in progress on [a fully functional OpenGL and Direct3D10 driver](https://github.com/virtio-win/kvm-guest-drivers-windows/pull/943) on the main GitHub repo's pull request. There's also [a report that Red Hat also previously worked on the OpenGL driver](https://lists.freedesktop.org/archives/virglrenderer-devel/2021-January/001897.html), including [the project summary](https://gist.github.com/Keenuts/199184f9a6d7a68d9a62cf0011147c0b) but abandoned it soon after. Other drivers include [the DOD (Windows kernel) driver](https://gitlab.com/spice/win32/virtio-gpu-wddm-dod) and [the ICD (Windows userland) driver](https://github.com/Keenuts/virtio-gpu-win-icd) are available. In addition, see [this Phoronix article](https://www.phoronix.com/scan.php?page=news_item&px=QEMU-3D-Windows-Guests) and its comments.

[Venus](https://docs.mesa3d.org/drivers/venus.html) is a Virtio-GPU protocol for Vulkan command serialization. It is available since QEMU version 9.2.0 and Linux kernel version 6.13. See this [Github Gist](https://gist.github.com/peppergrayxyz/fdc9042760273d137dddd3e97034385f#file-qemu-vulkan-virtio-md) how to use it.
