---
title: "Linux allocated devices (4.x+ version): 180 char: USB devices"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=180%20char,-USB"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 180 char: USB devices

```
180 char       USB devices
                 0 = /dev/usb/lp0      First USB printer
                   ...
                15 = /dev/usb/lp15     16th USB printer
                48 = /dev/usb/scanner0 First USB scanner
                   ...
                63 = /dev/usb/scanner15 16th USB scanner
                64 = /dev/usb/rio500   Diamond Rio 500
                65 = /dev/usb/usblcd   USBLCD Interface (info@usblcd.de)
                66 = /dev/usb/cpad0    Synaptics cPad (mouse/LCD)
                96 = /dev/usb/hiddev0  1st USB HID device
                   ...
               111 = /dev/usb/hiddev15 16th USB HID device
               112 = /dev/usb/auer0    1st auerswald ISDN device
                   ...
               127 = /dev/usb/auer15   16th auerswald ISDN device
               128 = /dev/usb/brlvgr0  First Braille Voyager device
                   ...
               131 = /dev/usb/brlvgr3  Fourth Braille Voyager device
               132 = /dev/usb/idmouse  ID Mouse (fingerprint scanner) device
               133 = /dev/usb/sisusbvga1       First SiSUSB VGA device
                   ...
               140 = /dev/usb/sisusbvga8       Eighth SISUSB VGA device
               144 = /dev/usb/lcd      USB LCD device
               160 = /dev/usb/legousbtower0    1st USB Legotower device
                   ...
               175 = /dev/usb/legousbtower15   16th USB Legotower device
               176 = /dev/usb/usbtmc1  First USB TMC device
                  ...
               191 = /dev/usb/usbtmc16 16th USB TMC device
               192 = /dev/usb/yurex1   First USB Yurex device
                  ...
               209 = /dev/usb/yurex16  16th USB Yurex device
```
