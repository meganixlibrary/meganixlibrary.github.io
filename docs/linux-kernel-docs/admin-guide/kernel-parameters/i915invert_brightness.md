---
title: "The kernel's command-line parameters: i915.invert_brightness="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=i915.invert_brightness%3D,-%5BDRM%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: i915.invert_brightness=

```
i915.invert_brightness=
                [DRM] Invert the sense of the variable that is used to
                set the brightness of the panel backlight. Normally a
                brightness value of 0 indicates backlight switched off,
                and the maximum of the brightness value sets the backlight
                to maximum brightness. If this parameter is set to 0
                (default) and the machine requires it, or this parameter
                is set to 1, a brightness value of 0 sets the backlight
                to maximum brightness, and the maximum of the brightness
                value switches the backlight off.
                -1 -- never invert brightness
                 0 -- machine default
                 1 -- force brightness inversion
```
