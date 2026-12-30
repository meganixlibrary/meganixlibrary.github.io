---
title: "libvirt"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
---

# libvirt

**Related articles**

- [Category:Hypervisors](Category/Hypervisors.md)
- [PCI passthrough via OVMF](PCI_passthrough_via_OVMF.md)

Libvirt is a collection of software that provides a convenient way to manage virtual machines and other virtualization functionality, such as storage and network interface management. These software pieces include a long term stable C API, a daemon (libvirtd), and a command line utility (virsh). A primary goal of libvirt is to provide a single way to manage multiple different virtualization providers/hypervisors, such as the [KVM/QEMU](QEMU.md), [Xen](Xen.md), [LXC](Linux_Containers.md), [OpenVZ](https://openvz.org) or [VirtualBox](VirtualBox.md) [hypervisors](Category/Hypervisors.md) ([among others](https://libvirt.org/drivers.html)).

Some of the major libvirt features are:

- **Virtual machine management**: Various domain lifecycle operations such as start, stop, pause, save, restore, and migrate. Hotplug operations for many device types including disk and network interfaces, memory, and CPUs.
- **Remote machine support**: All libvirt functionality is accessible on any machine running the libvirt daemon, including remote machines. A variety of network transports are supported for connecting remotely, with the simplest being SSH, which requires no extra explicit configuration.
- **Storage management**: Any host running the libvirt daemon can be used to manage various types of storage: create file images of various formats (qcow2, vmdk, raw, ...), mount NFS shares, enumerate existing LVM volume groups, create new LVM volume groups and logical volumes, partition raw disk devices, mount iSCSI shares, and much more.
- **Network interface management**: Any host running the libvirt daemon can be used to manage physical and logical network interfaces. Enumerate existing interfaces, as well as configure (and create) interfaces, bridges, vlans, and bond devices.
- **Virtual NAT and Route based networking**: Any host running the libvirt daemon can manage and create virtual networks. Libvirt virtual networks use firewall rules to act as a router, providing virtual machines transparent access to the host machines network.

## Parts of this page

- [Installation](Libvirt/installation.md)
- [Configuration](Libvirt/configuration.md)
- [Test](Libvirt/test.md)
- [Management](Libvirt/management.md)
- [Hooks](Libvirt/hooks.md)
- [Sharing data between host and guest](Libvirt/sharing-data-between-host-and-guest.md)
- [UEFI support](Libvirt/uefi-support.md)
- [TPM support](Libvirt/tpm-support.md)
- [Hyper-V enlightenments](Libvirt/hyper-v-enlightenments.md)
- [Tips and tricks](Libvirt/tips-and-tricks.md)
- [Troubleshooting](Libvirt/troubleshooting.md)
- [See also](Libvirt/see-also.md)
