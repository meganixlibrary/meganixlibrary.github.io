---
title: "The kernel's command-line parameters: nfsd.nfsd4_ssc_umount_timeout="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nfsd.nfsd4_ssc_umount_timeout%3D,-%5BNFSv4.2%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nfsd.nfsd4_ssc_umount_timeout=

```
nfsd.nfsd4_ssc_umount_timeout=
                [NFSv4.2] When used as the destination of a
                server-to-server copy, knfsd temporarily mounts
                the source server.  It caches the mount in case
                it will be needed again, and discards it if not
                used for the number of milliseconds specified by
                this parameter.
```
