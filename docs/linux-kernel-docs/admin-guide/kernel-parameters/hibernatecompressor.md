---
title: "The kernel's command-line parameters: hibernate.compressor="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hibernate.compressor%3D,-%5BHIBERNATION%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hibernate.compressor=

```
hibernate.compressor=   [HIBERNATION] Compression algorithm to be
                        used with hibernation.
                        Format: { lzo | lz4 }
                        Default: lzo

                        lzo: Select LZO compression algorithm to
                        compress/decompress hibernation image.

                        lz4: Select LZ4 compression algorithm to
                        compress/decompress hibernation image.
```
