---
title: "Linux allocated devices (4.x+ version): 4 char: TTY devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=4%20char,-TTY"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 4 char: TTY devices

```
4 char       TTY devices
               0 = /dev/tty0         Current virtual console

               1 = /dev/tty1         First virtual console
                 ...
              63 = /dev/tty63        63rd virtual console
              64 = /dev/ttyS0        First UART serial port
                 ...
             255 = /dev/ttyS191      192nd UART serial port

             UART serial ports refer to 8250/16450/16550 series devices.

             Older versions of the Linux kernel used this major
             number for BSD PTY devices.  As of Linux 2.1.115, this
             is no longer supported.  Use major numbers 2 and 3.
```
