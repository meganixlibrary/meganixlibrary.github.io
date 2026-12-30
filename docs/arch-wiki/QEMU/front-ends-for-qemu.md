---
title: "QEMU: Front-ends for QEMU"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Front-ends_for_QEMU"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Front-ends for QEMU

## Console

- **kudu** — A TUI VM Manager on Linux.
  <https://github.com/pythops/kudu> || [kudu](https://archlinux.org/packages/?name=kudu)

## Graphical

Unlike other virtualization programs such as [VirtualBox](../VirtualBox.md) and [VMware](../VMware.md), QEMU does not provide a GUI to manage virtual machines (other than the window that appears when running a virtual machine), nor does it provide a way to create persistent virtual machines with saved settings. All parameters to run a virtual machine must be specified on the command line at every launch, unless you have created a custom script to start your virtual machine(s).

[Libvirt](../Libvirt.md) provides a convenient way to manage QEMU virtual machines. See [list of libvirt clients](../Libvirt/installation.md#client) for available front-ends.
