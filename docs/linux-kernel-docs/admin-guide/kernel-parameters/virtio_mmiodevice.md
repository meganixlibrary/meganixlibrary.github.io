---
title: "The kernel's command-line parameters: virtio_mmio.device="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=virtio_mmio.device%3D,-%5BVMMIO%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: virtio_mmio.device=

```
virtio_mmio.device=
                [VMMIO] Memory mapped virtio (platform) device.

                        <size>@<baseaddr>:<irq>[:<id>]
                where:
                        <size>     := size (can use standard suffixes
                                        like K, M and G)
                        <baseaddr> := physical base address
                        <irq>      := interrupt number (as passed to
                                        request_irq())
                        <id>       := (optional) platform device id
                example:
                        virtio_mmio.device=1K@0x100b0000:48:7

                Can be used multiple times for multiple devices.
```
