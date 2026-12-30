---
title: "QEMU"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
---

# QEMU

**Related articles**

- [Category:Hypervisors](Category/Hypervisors.md)
- [Libvirt](Libvirt.md)
- [QEMU/Advanced networking](QEMU/Advanced_networking.md)
- [QEMU/Guest graphics acceleration](QEMU/Guest_graphics_acceleration.md)
- [QEMU/Troubleshooting](QEMU/Troubleshooting.md)
- [PCI passthrough via OVMF](PCI_passthrough_via_OVMF.md)

According to the [QEMU about page](https://wiki.qemu.org/Main_Page):

QEMU is a generic and open source machine emulator and virtualizer.

When used as a machine emulator, QEMU can run OSes and programs made for one machine (e.g. an ARM board) on a different machine (e.g. your x86 PC). By using dynamic translation, it achieves very good performance.

QEMU can use other hypervisors like [Xen](Xen.md) or [KVM](KVM.md) to use CPU extensions ([HVM](https://en.wikipedia.org/wiki/Hardware-assisted_virtualization)) for virtualization. When used as a virtualizer, QEMU achieves near native performance by executing the guest code directly on the host CPU.

## Parts of this page

- [Installation](QEMU/installation.md)
- [Front-ends for QEMU](QEMU/front-ends-for-qemu.md)
- [Creating a new virtualized system](QEMU/creating-a-new-virtualized-system.md)
- [Running a virtualized system](QEMU/running-a-virtualized-system.md)
- [Communication between host and guest](QEMU/communication-between-host-and-guest.md)
- [Networking](QEMU/networking.md)
- [Graphics card](QEMU/graphics-card.md)
- [SPICE](QEMU/spice.md)
- [VNC](QEMU/vnc.md)
- [Audio](QEMU/audio.md)
- [Using virtio drivers](QEMU/using-virtio-drivers.md)
- [QEMU monitor](QEMU/qemu-monitor.md)
- [QEMU machine protocol](QEMU/qemu-machine-protocol.md)
- [Tips and tricks](QEMU/tips-and-tricks.md)
- [Troubleshooting](QEMU/troubleshooting-2.md)
- [See also](QEMU/see-also.md)
