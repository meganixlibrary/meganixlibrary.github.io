---
title: "The kernel's command-line parameters: ima_hash="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ima_hash%3D,-%5BIMA%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ima_hash=

```
ima_hash=       [IMA]
                Format: { md5 | sha1 | rmd160 | sha256 | sha384
                           | sha512 | ... }
                default: "sha1"

                The list of supported hash algorithms is defined
                in crypto/hash_info.h.
```
