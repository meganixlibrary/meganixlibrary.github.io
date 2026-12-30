---
title: "iSCSI"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ISCSI"
license: "GFDL-1.3-or-later"
categories: ["Storage", "Networking"]
revision: 756665
updated: "2022-11-11"
---

# iSCSI

With [iSCSI](https://en.wikipedia.org/wiki/iSCSI) you can access storage over an IP-based network.

The exported storage entity is the **target** and the importing entity is the **initiator**.

Since Linux 2.6.38 [LIO](ISCSI/LIO.md) is the in-kernel iSCSI target. Before that it was tgt. [SCST](https://scst.sourceforge.net/) was another candidate for kernel inclusion.[\[1\]](https://lwn.net/Articles/424004/)

The current initiator is [Open-iSCSI](Open-iSCSI.md).

It is possible to [boot Arch Linux via iSCSI](ISCSI/Boot.md).

## See also

- [Gentoo:iSCSI](https://wiki.gentoo.org/wiki/iSCSI)
