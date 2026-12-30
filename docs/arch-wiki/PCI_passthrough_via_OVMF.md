---
title: "PCI passthrough via OVMF"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PCI_passthrough_via_OVMF"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 883556
updated: "2026-08-18"
---

# PCI passthrough via OVMF

**Related articles**

- [Intel GVT-g](Intel_GVT-g.md)
- [PCI passthrough via OVMF/Examples](PCI_passthrough_via_OVMF/Examples.md)
- [QEMU/Guest graphics acceleration](QEMU/Guest_graphics_acceleration.md)

The Open Virtual Machine Firmware ([OVMF](https://github.com/tianocore/tianocore.github.io/wiki/OVMF)) is a project to enable UEFI support for virtual machines. Starting with Linux 3.9 and recent versions of [QEMU](QEMU.md), it is now possible to passthrough a graphics card, offering the virtual machine native graphics performance which is useful for graphic-intensive tasks.

Provided you have a desktop computer with a spare GPU you can dedicate to the host (be it an integrated GPU or an old OEM card, the brands do not even need to match) and that your hardware supports it (see [#Prerequisites](PCI_passthrough_via_OVMF/prerequisites.md)), it is possible to have a virtual machine of any OS with its own dedicated GPU and near-native performance. For more information on techniques see the background [presentation (pdf)](https://www.linux-kvm.org/images/b/b3/01x09b-VFIOandYou-small.pdf).

## Parts of this page

- [Prerequisites](PCI_passthrough_via_OVMF/prerequisites.md)
- [Setting up IOMMU](PCI_passthrough_via_OVMF/setting-up-iommu.md)
- [Isolating the GPU](PCI_passthrough_via_OVMF/isolating-the-gpu.md)
- [Setting up an OVMF-based guest virtual machine](PCI_passthrough_via_OVMF/setting-up-an-ovmf-based-guest-virtual-machine.md)
- [Performance tuning](PCI_passthrough_via_OVMF/performance-tuning.md)
- [Special procedures](PCI_passthrough_via_OVMF/special-procedures.md)
- [Plain QEMU without libvirt](PCI_passthrough_via_OVMF/plain-qemu-without-libvirt.md)
- [Passing through other devices](PCI_passthrough_via_OVMF/passing-through-other-devices.md)
- [Complete setups and examples](PCI_passthrough_via_OVMF/complete-setups-and-examples.md)
- [Troubleshooting](PCI_passthrough_via_OVMF/troubleshooting-2.md)
- [See also](PCI_passthrough_via_OVMF/see-also.md)
