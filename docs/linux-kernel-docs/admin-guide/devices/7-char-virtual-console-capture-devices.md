---
title: "Linux allocated devices (4.x+ version): 7 char: Virtual console capture devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=7%20char,-Virtual"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 7 char: Virtual console capture devices

```
7 char       Virtual console capture devices
               0 = /dev/vcs          Current vc text (glyph) contents
               1 = /dev/vcs1         tty1 text (glyph) contents
                 ...
              63 = /dev/vcs63        tty63 text (glyph) contents
              64 = /dev/vcsu         Current vc text (unicode) contents
             65 = /dev/vcsu1         tty1 text (unicode) contents
                 ...
             127 = /dev/vcsu63       tty63 text (unicode) contents
             128 = /dev/vcsa         Current vc text/attribute (glyph) contents
             129 = /dev/vcsa1        tty1 text/attribute (glyph) contents
                 ...
             191 = /dev/vcsa63       tty63 text/attribute (glyph) contents

             NOTE: These devices permit both read and write access.
```
