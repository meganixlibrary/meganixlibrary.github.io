---
title: "Linux allocated devices (4.x+ version): 3 char: Pseudo-TTY slaves"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=3%20char,-Pseudo%2DTTY"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 3 char: Pseudo-TTY slaves

```
3 char       Pseudo-TTY slaves
               0 = /dev/ttyp0        First PTY slave
               1 = /dev/ttyp1        Second PTY slave
                 ...
             255 = /dev/ttyef        256th PTY slave

             These are the old-style (BSD) PTY devices; Unix98
             devices are on major 136 and above.
```
