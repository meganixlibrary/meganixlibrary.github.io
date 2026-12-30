---
title: "The kernel's command-line parameters: nomodeset"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nomodeset,-Disable"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nomodeset

```
nomodeset       Disable kernel modesetting. Most systems' firmware
                sets up a display mode and provides framebuffer memory
                for output. With nomodeset, DRM and fbdev drivers will
                not load if they could possibly displace the pre-
                initialized output. Only the system framebuffer will
                be available for use. The respective drivers will not
                perform display-mode changes or accelerated rendering.

                Useful as error fallback, or for testing and debugging.
```
