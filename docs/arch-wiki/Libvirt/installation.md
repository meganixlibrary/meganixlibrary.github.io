---
title: "libvirt: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Installation"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Installation

Because of its daemon/client architecture, libvirt needs only be installed on the machine which will host the virtualized system. Note that the server and client can be the same physical machine.

## Server

[Install](../Help/Reading.md#installation-of-packages) the [libvirt](https://archlinux.org/packages/?name=libvirt) package, as well as at least one hypervisor:

- The [libvirt KVM/QEMU driver](https://libvirt.org/drvqemu.html) is the primary *libvirt* driver and if [KVM is enabled](../QEMU/running-a-virtualized-system.md#enabling-kvm), fully virtualized, hardware accelerated guests will be available. See the [QEMU](../QEMU.md) article for more information.
- Other [supported hypervisors](https://libvirt.org/drivers.html) include [LXC](../Linux_Containers.md), [VirtualBox](../VirtualBox.md) and [Xen](../Xen.md). See the respective articles for installation instructions. With respect to `libvirtd` installation note:
  - The [libvirt LXC driver](https://libvirt.org/drvlxc.html) has no dependency on the [LXC](../Linux_Containers.md) userspace tools provided by [lxc](https://archlinux.org/packages/?name=lxc), therefore there is no need to install the package if planning on using the driver. `libvirtd` needs to be running to use `libvirt-lxc` connection.
  - [Xen](../Xen.md) support is available, but not by default ([FS#27356](https://bugs.archlinux.org/task/27356)). You need to use the [ABS](https://wiki.archlinux.org/title/Arch_build_system) to modify [libvirt](https://archlinux.org/packages/?name=libvirt)'s [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) and build it without the `-Ddriver_libxl=disabled` option.

For network connectivity, install:

- [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) for the [default](https://wiki.libvirt.org/VirtualNetworking.html#the-default-configuration) NAT/DHCP networking.
- [openbsd-netcat](https://archlinux.org/packages/?name=openbsd-netcat) for remote management over [SSH](../Secure_Shell.md).

Other optional dependencies may provide desired or extended features, such as [dmidecode](https://archlinux.org/packages/?name=dmidecode) for DMI system info support. Install the ones you may need [as dependencies](https://wiki.archlinux.org/title/Pacman#Installation_reason) after reading pacman's output for [libvirt](https://archlinux.org/packages/?name=libvirt).

> **Note:** If you are using [firewalld](../Firewalld.md), as of `libvirt` 5.1.0 and [firewalld](../Firewalld.md) 0.7.0 you no longer need to change the firewall backend to [iptables](../Iptables.md). `libvirt` now installs a zone called 'libvirt' in [firewalld](../Firewalld.md) and manages its required network rules there. See [Firewall and network filtering in libvirt](https://libvirt.org/firewall.html).

## Client

The client is the user interface that will be used to manage and access the virtual machines.

- **virsh** — Command line program for managing and configuring domains.
  <https://libvirt.org/> || [libvirt](https://archlinux.org/packages/?name=libvirt)

- **[Boxes](https://en.wikipedia.org/wiki/GNOME_Boxes)** — Simple GNOME application to access virtual systems. Part of [gnome-extra](https://archlinux.org/groups/x86_64/gnome-extra/).
  <https://apps.gnome.org/Boxes/> || [gnome-boxes](https://archlinux.org/packages/?name=gnome-boxes)

- **Libvirt Sandbox** — Application sandbox toolkit.
  <https://sandbox.libvirt.org/> || [libvirt-sandbox](https://aur.archlinux.org/packages/libvirt-sandbox/) (AUR)

- **Virt Viewer** — Simple remote display client.
  <https://gitlab.com/virt-viewer/virt-viewer> || [virt-viewer](https://archlinux.org/packages/?name=virt-viewer)

- **[virt-manager](../Virt-manager.md)** — Graphically manage KVM, Xen, or LXC via libvirt.
  <https://virt-manager.org/> || [virt-manager](https://archlinux.org/packages/?name=virt-manager)

- **[Cockpit](../Cockpit.md)** — Web-based system administration tool with plugin to manage virtual machines.
  <https://cockpit-project.org/> || [cockpit-machines](https://archlinux.org/packages/?name=cockpit-machines)

A list of libvirt-compatible software can be found [here](https://libvirt.org/apps.html).
