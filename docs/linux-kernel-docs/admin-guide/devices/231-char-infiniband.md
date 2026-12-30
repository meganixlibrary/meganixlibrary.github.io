---
title: "Linux allocated devices (4.x+ version): 231 char: InfiniBand"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=231%20char,-InfiniBand"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 231 char: InfiniBand

```
231 char       InfiniBand
               0 = /dev/infiniband/umad0
               1 = /dev/infiniband/umad1
                 ...
               63 = /dev/infiniband/umad63    63rd InfiniBandMad device
               64 = /dev/infiniband/issm0     First InfiniBand IsSM device
               65 = /dev/infiniband/issm1     Second InfiniBand IsSM device
                 ...
               127 = /dev/infiniband/issm63    63rd InfiniBand IsSM device
               192 = /dev/infiniband/uverbs0   First InfiniBand verbs device
               193 = /dev/infiniband/uverbs1   Second InfiniBand verbs device
                 ...
               223 = /dev/infiniband/uverbs31  31st InfiniBand verbs device
```
