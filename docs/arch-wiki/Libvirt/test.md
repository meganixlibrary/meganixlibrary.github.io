---
title: "libvirt: Test"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Test"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Test

To test if libvirt is working properly on a *system* level:

```
$ virsh -c qemu:///system
```

To test if libvirt is working properly for a user-*session*:

```
$ virsh -c qemu:///session
```
