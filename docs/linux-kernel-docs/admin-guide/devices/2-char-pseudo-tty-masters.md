---
title: "Linux allocated devices (4.x+ version): 2 char: Pseudo-TTY masters"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=2%20char,-Pseudo%2DTTY"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 2 char: Pseudo-TTY masters

```
2 char       Pseudo-TTY masters
               0 = /dev/ptyp0        First PTY master
               1 = /dev/ptyp1        Second PTY master
                 ...
             255 = /dev/ptyef        256th PTY master

             Pseudo-tty's are named as follows:
             * Masters are "pty", slaves are "tty";
             * the fourth letter is one of pqrstuvwxyzabcde indicating
               the 1st through 16th series of 16 pseudo-ttys each, and
             * the fifth letter is one of 0123456789abcdef indicating
               the position within the series.

             These are the old-style (BSD) PTY devices; Unix98
             devices are on major 128 and above and use the PTY
             master multiplex (/dev/ptmx) to acquire a PTY on
             demand.
```
