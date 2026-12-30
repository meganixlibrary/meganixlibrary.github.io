---
title: "The kernel's command-line parameters: kgdboc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kgdboc%3D,-%5BKGDB%2CHW%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kgdboc=

```
kgdboc=         [KGDB,HW] kgdb over consoles.
                Requires a tty driver that supports console polling,
                or a supported polling keyboard driver (non-usb).
                 Serial only format: <serial_device>[,baud]
                 keyboard only format: kbd
                 keyboard and serial format: kbd,<serial_device>[,baud]
                Optional Kernel mode setting:
                 kms, kbd format: kms,kbd
                 kms, kbd and serial format: kms,kbd,<ser_dev>[,baud]
```
