---
title: "The kernel's command-line parameters: hibernate="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=hibernate%3D,-%5BHIBERNATION%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: hibernate=

```
hibernate=      [HIBERNATION]
        noresume        Don't check if there's a hibernation image
                        present during boot.
        nocompress      Don't compress/decompress hibernation images.
        no              Disable hibernation and resume.
        protect_image   Turn on image protection during restoration
                        (that will set all pages holding image data
                        during restoration read-only).
```
