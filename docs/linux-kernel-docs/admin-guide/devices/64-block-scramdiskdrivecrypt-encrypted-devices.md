---
title: "Linux allocated devices (4.x+ version): 64 block: Scramdisk/DriveCrypt encrypted devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=64%20block,-Scramdisk%2FDriveCrypt"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 64 block: Scramdisk/DriveCrypt encrypted devices

```
64 block      Scramdisk/DriveCrypt encrypted devices
                0 = /dev/scramdisk/master    Master node for ioctls
                1 = /dev/scramdisk/1         First encrypted device
                2 = /dev/scramdisk/2         Second encrypted device
                ...
              255 = /dev/scramdisk/255       255th encrypted device

              The filename of the encrypted container and the passwords
              are sent via ioctls (using the sdmount tool) to the master
              node which then activates them via one of the
              /dev/scramdisk/x nodes for loop mounting (all handled
              through the sdmount tool).

              Requested by: andy@scramdisklinux.org
```
