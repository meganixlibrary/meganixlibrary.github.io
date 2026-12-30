---
title: "Network configuration/Wireless"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
---

# Network configuration/Wireless

**Related articles**

- [Software access point](../Software_access_point.md)
- [Ad-hoc networking](../Ad-hoc_networking.md)
- [Internet sharing](../Internet_sharing.md)
- [Wireless bonding](../Wireless_bonding.md)
- [Network Debugging](https://wiki.archlinux.org/title/Network_Debugging)
- [Bluetooth](../Bluetooth.md)

The main article on network configuration is [Network configuration](../Network_configuration.md).

Configuring wireless is a two-part process; the first part is to identify and ensure the correct driver for your wireless device is installed (they are available on the installation media, but often have to be installed explicitly), and to configure the interface. The second is choosing a method of managing wireless connections. This article covers both parts, and provides additional links to wireless management tools.

The [#iw](Wireless/iw.md) section describes how to manually manage your wireless network interface / your wireless LANs using [iw](https://archlinux.org/packages/?name=iw). The [Network configuration#Network managers](../Network_configuration.md#network-managers) section describes several programs that can be used to automatically manage your wireless interface, some of which include a GUI and all of which include support for network profiles (useful when frequently switching wireless networks, like with laptops).

## Parts of this page

- [Device driver](Wireless/device-driver.md)
- [Utilities](Wireless/utilities.md)
- [iw](Wireless/iw.md)
- [Authentication](Wireless/authentication.md)
- [Tips and tricks](Wireless/tips-and-tricks.md)
- [Troubleshooting](Wireless/troubleshooting.md)
- [Troubleshooting drivers and firmware](Wireless/troubleshooting-drivers-and-firmware.md)
- [See also](Wireless/see-also.md)
