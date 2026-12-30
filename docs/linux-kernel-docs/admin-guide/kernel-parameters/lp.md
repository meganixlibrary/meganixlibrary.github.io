---
title: "The kernel's command-line parameters: lp="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=lp%3D0,-%5BLP%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: lp=

```
lp=0            [LP]    Specify parallel ports to use, e.g,
lp=port[,port...]       lp=none,parport0 (lp0 not configured, lp1 uses
lp=reset                first parallel port). 'lp=0' disables the
lp=auto                 printer driver. 'lp=reset' (which can be
                        specified in addition to the ports) causes
                        attached printers to be reset. Using
                        lp=port1,port2,... specifies the parallel ports
                        to associate lp devices with, starting with
                        lp0. A port specification may be 'none' to skip
                        that lp device, or a parport name such as
                        'parport0'. Specifying 'lp=auto' instead of a
                        port specification list means that device IDs
                        from each port should be examined, to see if
                        an IEEE 1284-compliant printer is attached; if
                        so, the driver will manage that printer.
                        See also header of drivers/char/lp.c.
```
