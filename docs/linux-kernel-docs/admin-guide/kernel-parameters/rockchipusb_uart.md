---
title: "The kernel's command-line parameters: rockchip.usb_uart"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=rockchip.usb_uart,-%5BEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: rockchip.usb_uart

```
rockchip.usb_uart
                [EARLY]
                Enable the uart passthrough on the designated usb port
                on Rockchip SoCs. When active, the signals of the
                debug-uart get routed to the D+ and D- pins of the usb
                port and the regular usb controller gets disabled.
```
