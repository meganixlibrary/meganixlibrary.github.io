---
title: "Network configuration/Wireless: Utilities"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless#Utilities"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
part_of: "Network_configuration/Wireless.md"
---

# Network configuration/Wireless: Utilities

Just like other network interfaces, the wireless ones are controlled with *ip* from the [iproute2](https://archlinux.org/packages/?name=iproute2) package.

Managing a wireless connection can be accomplished using a [network manager](../../Network_configuration.md#network-managers) which will use [wpa_supplicant](../../Wpa_supplicant.md) or [iwd](../../Iwd.md) for wireless authentication, or using *wpa_supplicant* or *iwd* directly. For lower level configuring, or if you are using a legacy driver or a legacy authentication method, there are [iw](https://archlinux.org/packages/?name=iw) and the deprecated [wireless_tools](https://archlinux.org/packages/?name=wireless_tools).

## iw and wireless_tools comparison

| Software | Package | [WEXT](https://wireless.wiki.kernel.org/en/developers/documentation/wireless-extensions)² | [nl80211](https://wireless.wiki.kernel.org/en/developers/documentation/nl80211) | WEP | WPA/WPA2/WPA3 | [Archiso](https://wiki.archlinux.org/title/Archiso) |
|---|---|---|---|---|---|---|
| [iw](https://wireless.wiki.kernel.org/en/users/documentation/iw) | [iw](https://archlinux.org/packages/?name=iw) | No | Yes | Yes | No | Yes |
| [wireless_tools](https://hewlettpackard.github.io/wireless-tools/Tools.html)¹ | [wireless_tools](https://archlinux.org/packages/?name=wireless_tools) | Yes | No | Yes | No | Yes |

1. Deprecated.
2. Note that some ancient drivers only support WEXT.

The table below gives an overview of comparable commands for *iw* and *wireless_tools*. See [Replacing iwconfig with iw](https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw/replace-iwconfig.html) for more examples.

| *iw* command | *wireless_tools* command | Description |
|---|---|---|
| iw dev *wlan0* link | iwconfig *wlan0* | Getting link status. |
| iw dev *wlan0* scan | iwlist *wlan0* scan | Scanning for available access points. |
| iw dev *wlan0* set type ibss | iwconfig *wlan0* mode ad-hoc | Setting the operation mode to *ad-hoc*. |
| iw dev *wlan0* connect *your_essid* | iwconfig *wlan0* essid *your_essid* | Connecting to open network. |
| iw dev *wlan0* connect *your_essid* 2432 | iwconfig *wlan0* essid *your_essid* freq 2432M | Connecting to open network specifying channel. |
| iw dev *wlan0* connect *your_essid* key 0:*your_key* | iwconfig *wlan0* essid *your_essid* key *your_key* | Connecting to WEP encrypted network using hexadecimal key. |
| iw dev *wlan0* connect *your_essid* key 0:*your_key* | iwconfig *wlan0* essid *your_essid* key s:*your_key* | Connecting to WEP encrypted network using ASCII key. |
| iw dev *wlan0* set power_save on | iwconfig *wlan0* power on | Enabling power save. |
