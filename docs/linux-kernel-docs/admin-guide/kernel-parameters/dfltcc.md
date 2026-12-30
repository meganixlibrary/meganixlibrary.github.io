---
title: "The kernel's command-line parameters: dfltcc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=dfltcc%3D,-%5BHW%2CS390%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: dfltcc=

```
dfltcc=         [HW,S390]
                Format: { on | off | def_only | inf_only | always }
                on:       s390 zlib hardware support for compression on
                          level 1 and decompression (default)
                off:      No s390 zlib hardware support
                def_only: s390 zlib hardware support for deflate
                          only (compression on level 1)
                inf_only: s390 zlib hardware support for inflate
                          only (decompression)
                always:   Same as 'on' but ignores the selected compression
                          level always using hardware support (used for debugging)
```
