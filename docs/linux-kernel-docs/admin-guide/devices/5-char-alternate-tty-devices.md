---
title: "Linux allocated devices (4.x+ version): 5 char: Alternate TTY devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=5%20char,-Alternate"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 5 char: Alternate TTY devices

```
5 char       Alternate TTY devices
               0 = /dev/tty          Current TTY device
               1 = /dev/console      System console
               2 = /dev/ptmx         PTY master multiplex
               3 = /dev/ttyprintk    User messages via printk TTY device
              64 = /dev/cua0         Callout device for ttyS0
                 ...
             255 = /dev/cua191       Callout device for ttyS191

             (5,1) is /dev/console starting with Linux 2.1.71.  See
             the section on terminal devices for more information
             on /dev/console.
```
