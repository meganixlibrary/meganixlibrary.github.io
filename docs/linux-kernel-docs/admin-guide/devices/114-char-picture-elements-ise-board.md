---
title: "Linux allocated devices (4.x+ version): 114 char: Picture Elements ISE board"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=114%20char,-Picture"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 114 char: Picture Elements ISE board

```
114 char       Picture Elements ISE board
                 0 = /dev/ise0         First ISE board
                 1 = /dev/ise1         Second ISE board
                   ...
               128 = /dev/isex0        Control node for first ISE board
               129 = /dev/isex1        Control node for second ISE board
                   ...

               The ISE board is an embedded computer, optimized for
               image processing. The /dev/iseN nodes are the general
               I/O access to the board, the /dev/isex0 nodes command
               nodes used to control the board.
```
