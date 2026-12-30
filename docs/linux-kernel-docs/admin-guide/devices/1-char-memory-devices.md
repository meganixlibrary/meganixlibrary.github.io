---
title: "Linux allocated devices (4.x+ version): 1 char: Memory devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=1%20char,-Memory"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 1 char: Memory devices

```
1 char       Memory devices
               1 = /dev/mem          Physical memory access
               2 = /dev/kmem         OBSOLETE - replaced by /proc/kcore
               3 = /dev/null         Null device
               4 = /dev/port         I/O port access
               5 = /dev/zero         Null byte source
               6 = /dev/core         OBSOLETE - replaced by /proc/kcore
               7 = /dev/full         Returns ENOSPC on write
               8 = /dev/random       Nondeterministic random number gen.
               9 = /dev/urandom      Faster, less secure random number gen.
              10 = /dev/aio          Asynchronous I/O notification interface
              11 = /dev/kmsg         Writes to this come out as printk's, reads
                                     export the buffered printk records.
              12 = /dev/oldmem       OBSOLETE - replaced by /proc/vmcore
```
