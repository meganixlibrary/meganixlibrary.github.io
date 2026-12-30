---
title: "Cards List"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/media/cardlist.html"
license: "GPL-2.0-only"
---

# Cards List

The media subsystem provide support for lots of PCI and USB drivers, plus platform-specific drivers. It also contains several ancillary I²C drivers.

The platform-specific drivers are usually present on embedded systems, or are supported by the main board. Usually, setting them is done via OpenFirmware or ACPI.

The PCI and USB drivers, however, are independent of the system's board, and may be added/removed by the user.

You may also take a look at <https://linuxtv.org/wiki/index.php/Hardware_Device_Information> for more details about supported cards.

- [USB drivers](usb-cardlist.md)
- [PCI drivers](pci-cardlist.md)
- [Platform drivers](platform-cardlist.md)
- [Radio drivers](radio-cardlist.md)
- [I²C drivers](i2c-cardlist.md)
- [Firewire driver](misc-cardlist.md)
