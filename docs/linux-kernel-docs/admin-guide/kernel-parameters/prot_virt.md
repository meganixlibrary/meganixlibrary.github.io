---
title: "The kernel's command-line parameters: prot_virt="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=prot_virt%3D,-%5BS390%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: prot_virt=

```
prot_virt=      [S390] enable hosting protected virtual machines
                isolated from the hypervisor (if hardware supports
                that). If enabled, the default kernel base address
                might be overridden even when Kernel Address Space
                Layout Randomization is disabled.
                Format: <bool>
```
