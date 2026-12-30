---
title: "The kernel's command-line parameters: usbcore.autosuspend="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=usbcore.autosuspend%3D,-%5BUSB%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: usbcore.autosuspend=

```
usbcore.autosuspend=
                [USB] The autosuspend time delay (in seconds) used
                for newly-detected USB devices (default 2).  This
                is the time required before an idle device will be
                autosuspended.  Devices for which the delay is set
                to a negative value won't be autosuspended at all.
```
