---
title: "Linux allocated devices (4.x+ version): 136-143 char: Unix98 PTY slaves"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=136%2D143%20char,-Unix98"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 136-143 char: Unix98 PTY slaves

```
136-143 char   Unix98 PTY slaves
                 0 = /dev/pts/0        First Unix98 pseudo-TTY
                 1 = /dev/pts/1        Second Unix98 pseudo-TTY
                   ...

               These device nodes are automatically generated with
               the proper permissions and modes by mounting the
               devpts filesystem onto /dev/pts with the appropriate
               mount options (distribution dependent, however, on
               *most* distributions the appropriate options are
               "mode=0620,gid=<gid of the "tty" group>".)
```
