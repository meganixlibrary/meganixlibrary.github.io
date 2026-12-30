---
title: "Linux allocated devices (4.x+ version): 43 block: Network block devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=43%20block,-Network"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 43 block: Network block devices

```
43 block      Network block devices
                0 = /dev/nb0          First network block device
                1 = /dev/nb1          Second network block device
                  ...

              Network Block Device is somehow similar to loopback
              devices: If you read from it, it sends packet across
              network asking server for data. If you write to it, it
              sends packet telling server to write. It could be used
              to mounting filesystems over the net, swapping over
              the net, implementing block device in userland etc.
```
