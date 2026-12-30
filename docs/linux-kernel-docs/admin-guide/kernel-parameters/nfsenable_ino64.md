---
title: "The kernel's command-line parameters: nfs.enable_ino64="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nfs.enable_ino64%3D,-%5BNFS%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nfs.enable_ino64=

```
nfs.enable_ino64=
                [NFS] enable 64-bit inode numbers.
                If zero, the NFS client will fake up a 32-bit inode
                number for the readdir() and stat() syscalls instead
                of returning the full 64-bit number.
                The default is to return 64-bit inode numbers.
```
