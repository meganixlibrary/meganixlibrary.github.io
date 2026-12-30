---
title: "The kernel's command-line parameters: parport_init_mode="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=parport_init_mode%3D,-%5BHW%2CPPT%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: parport_init_mode=

```
parport_init_mode=      [HW,PPT]
                Configure VIA parallel port to operate in
                a specific mode. This is necessary on Pegasos
                computer where firmware has no options for setting
                up parallel port mode and sets it to spp.
                Currently this function knows 686a and 8231 chips.
                Format: [spp|ps2|epp|ecp|ecpepp]
```
