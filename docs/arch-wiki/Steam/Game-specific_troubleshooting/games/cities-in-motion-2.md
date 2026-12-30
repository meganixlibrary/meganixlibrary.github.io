---
title: "Steam/Game-specific troubleshooting: Games: Cities in Motion 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Cities_in_Motion_2"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Cities in Motion 2

## Dialog boxes fail to display properly

You will not be able to read or see anything, and you will have this in your logs:

```
Fontconfig error: "/etc/fonts/conf.d/10-scale-bitmap-fonts.conf", line 69: non-double matrix element
Fontconfig error: "/etc/fonts/conf.d/10-scale-bitmap-fonts.conf", line 69: wrong number of matrix elements
```

A workaround for the bug [FS#35039](https://bugs.archlinux.org/task/35039) is to remove line 69 from `/etc/fonts/conf.d/10-scale-bitmap-fonts.conf` (i.e. `<double>0</double> <name>pixelsizefixupfactor</name>`).
