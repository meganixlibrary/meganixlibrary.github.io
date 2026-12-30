---
title: "The kernel's command-line parameters: ekgdboc="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=ekgdboc%3D,-%5BX86%2CKGDB%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: ekgdboc=

```
ekgdboc=        [X86,KGDB,EARLY] Allow early kernel console debugging
                Format: ekgdboc=kbd

                This is designed to be used in conjunction with
                the boot argument: earlyprintk=vga

                This parameter works in place of the kgdboc parameter
                but can only be used if the backing tty is available
                very early in the boot process. For early debugging
                via a serial port see kgdboc_earlycon instead.
```
