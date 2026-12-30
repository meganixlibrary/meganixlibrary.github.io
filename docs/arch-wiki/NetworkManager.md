---
title: "NetworkManager"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
---

# NetworkManager

**Related articles**

- [Network configuration](Network_configuration.md)
- [Wireless network configuration](Network_configuration/Wireless.md)

[NetworkManager](https://en.wikipedia.org/wiki/NetworkManager) is a program for providing detection and configuration for systems to automatically connect to networks.

[NetworkManager](https://networkmanager.dev/) can be useful for both wireless and wired networks. For wireless networks, NetworkManager prefers known wireless networks and has the ability to switch to the most reliable network. NetworkManager-aware applications can switch from online and offline mode.

NetworkManager also prefers wired connections over wireless ones, has support for modem connections and certain types of VPN.

> **Warning:** By default, secrets—e.g. Wi-Fi passwords—are accessible to the root user in the filesystem and to users with access to settings via the GUI (e.g. via [#nm-applet](NetworkManager/front-ends.md#nm-applet)). For more information, see [#Encrypted network keyphrases](NetworkManager/tips-and-tricks.md#encrypted-network-keyphrases).

## Parts of this page

- [Installation](NetworkManager/installation.md)
- [Usage](NetworkManager/usage.md)
- [Front-ends](NetworkManager/front-ends.md)
- [Configuration](NetworkManager/configuration.md)
- [Network services with NetworkManager dispatcher](NetworkManager/network-services-with-networkmanager-dispatcher.md)
- [Testing](NetworkManager/testing.md)
- [Tips and tricks](NetworkManager/tips-and-tricks.md)
- [Troubleshooting](NetworkManager/troubleshooting.md)
- [See also](NetworkManager/see-also.md)
