---
title: "Firewire driver"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/media/misc-cardlist.html"
license: "GPL-2.0-only"
---

# Firewire driver

The media subsystem also provides a firewire driver for digital TV:

| Driver  | Name                  |
|---------|-----------------------|
| firedtv | FireDTV and FloppyDTV |

## Test drivers

In order to test userspace applications, there's a number of virtual drivers, with provide test functionality, simulating real hardware devices:

| Driver  | Name                                   |
|---------|----------------------------------------|
| vicodec | Virtual Codec Driver                   |
| vim2m   | Virtual Memory-to-Memory Driver        |
| vimc    | Virtual Media Controller Driver (VIMC) |
| vivid   | Virtual Video Test Driver              |
