---
title: "libvirt: Hyper-V enlightenments"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Hyper-V_enlightenments"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Hyper-V enlightenments

QEMU supports various [Hyper-V](https://en.wikipedia.org/wiki/Hyper-V) compatible enlightenments that improve performance for Windows guests and add some additional features, see the [QEMU documentation](https://www.qemu.org/docs/master/system/i386/hyperv.html).

These enlightenments can also be activated through libvirt, depending on the QEMU and libvirt version present. The upstream documentation listing the currently supported enlightenments can be found [in this section of the libvirt documentation](https://libvirt.org/formatdomain.html#id25). In general, they can all be enabled, but doing so will put requirements on the QEMU and libvirt versions used, which can be an issue if domain migration is desired.

> **Note:** It is also possible but not recommended to use `passthrough` instead of specifying features. Doing so will enable all enlightenments the QEMU version supports, but will make migration dangerous and unreliable. This is not a particular issue if only one host will be used, however this is still discouraged.
>
> Libvirt usually takes some time to implement the most recent QEMU enlightenments, so this can be useful if a particular new feature is desired. Nevertheless, for most users this approach is not recommended.
