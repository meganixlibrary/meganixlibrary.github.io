---
title: "The kernel's command-line parameters: omap_mux="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=omap_mux%3D,-%5BOMAP%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: omap_mux=

```
omap_mux=       [OMAP] Override bootloader pin multiplexing.
                Format: <mux_mode0.mode_name=value>...
                For example, to override I2C bus2:
                omap_mux=i2c2_scl.i2c2_scl=0x100,i2c2_sda.i2c2_sda=0x100
```
