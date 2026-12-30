---
title: "QEMU: VNC"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#VNC"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: VNC

One can add the `-vnc :X` option to have QEMU redirect the VGA display to the VNC session. Substitute `X` for the number of the display (0 will then listen on 5900, 1 on 5901...).

```
$ qemu-system-x86_64 -vnc :0
```

An example is also provided in the [#Starting QEMU virtual machines on boot](tips-and-tricks.md#starting-qemu-virtual-machines-on-boot) section.

> **Warning:** The default VNC server setup does not use any form of authentication. Any user can connect from any host.

## Basic password authentication

An access password can be setup easily by using the `password` option. The password must be indicated in the QEMU monitor and connection is only possible once the password is provided.

```
$ qemu-system-x86_64 -vnc :0,password -monitor stdio
```

In the QEMU monitor, password is set using the command `change vnc password` and then indicating the password.

The following command line directly runs vnc with a password:

```
$ printf "change vnc password\n%s\n" MYPASSWORD | qemu-system-x86_64 -vnc :0,password -monitor stdio
```

> **Note:** The password is limited to 8 characters and can be guessed through brute force attack. More elaborated protection is strongly recommended for public network.
