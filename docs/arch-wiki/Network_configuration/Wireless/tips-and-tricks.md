---
title: "Network configuration/Wireless: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless#Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
part_of: "Network_configuration/Wireless.md"
---

# Network configuration/Wireless: Tips and tricks

## Respecting the regulatory domain

The [regulatory domain](https://en.wikipedia.org/wiki/IEEE_802.11#Regulatory_domains_and_legal_compliance), or "regdomain", is used to reconfigure wireless drivers to make sure that wireless hardware usage complies with local laws set by the FCC, ETSI and other organizations. In practice the allowed wireless channels and radiated power are set:

- Regdomains affect the availability of wireless channels. In the 2.4GHz band, the allowed channels are 1-11 for the US, 1-14 for Japan, and 1-13 for most of the rest of the world. In the 5GHz band, the rules for allowed channels are much more complex. In either case, consult [this list of WLAN channels](https://en.wikipedia.org/wiki/List_of_WLAN_channels) for more detailed information. See [MT7922 6GHz Debacle](https://www.michaelstinkerings.org/the-mt7922-6ghz-debacle-why-linux-users-cant-use-wifi-6e-and-how-i-fixed-it/) for more details on 6GHz / Wi-Fi 6E.

- Regdomains also affect the limit on the [effective isotropic radiated power (EIRP)](https://en.wikipedia.org/wiki/Equivalent_isotropically_radiated_power) from wireless devices. This is derived from transmit power/"tx power", and is measured in [dBm/mBm (1dBm=100mBm) or mW (log scale)](https://en.wikipedia.org/wiki/DBm). In the 2.4GHz band, the maximum is 30dBm in the US and Canada, 20dBm in most of Europe, and 20dBm-30dBm for the rest of the world. In the 5GHz band, maximums are usually lower. Consult the [wireless-regdb](https://git.kernel.org/cgit/linux/kernel/git/wens/wireless-regdb.git/tree/db.txt) for more detailed information (EIRP dBm values are in the second set of brackets for each line).

Misconfiguring the regdomain **is not recommended** as it could break local laws and cause interference with other radio devices.

The kernel loads the database directly when [wireless-regdb](https://archlinux.org/packages/?name=wireless-regdb) is [installed](../../Help/Reading.md#installation-of-packages). (If it is not installed, the kernel should log something like `cfg80211: failed to load regulatory.db` into the [journal](../../Systemd/Journal.md) during boot.) For direct loading, the kernel should, for security's sake, be configured with `CONFIG_CFG80211_USE_KERNEL_REGDB_KEYS` set to yes to allow for cryptographic verification of the database. This is true of the stock Arch kernel, but if you are using an alternate kernel, or compiling your own, you should verify this. More information is available at [this guide](http://docker.hd-wireless.com/Support/WifiRegulatoryDomainsinLinux) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-07-30—domain name not resolved\].

To configure the regdomain, install [wireless-regdb](https://archlinux.org/packages/?name=wireless-regdb), then [edit](../../Help/Reading.md#append-add-create-edit) `/etc/conf.d/wireless-regdom` and uncomment the appropriate domain, and reboot the system. Regdomains use [ISO 3166-1 alpha-2 country codes](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). For example, the regdomain of the United States would be "US", China would be "CN", etc.

The current regdomain can be temporarily set to the United States with:

```
# iw reg set US
```

And queried with:

```
$ iw reg get
```

> **Note:** Your device may be set to country "00", which is the "world regulatory domain" and contains generic settings. If this cannot be unset, check your configuration as detailed below.

However, setting the regdomain may not alter your settings. Some devices have a regdomain set in firmware/EEPROM, which dictates the limits of the device, meaning that setting regdomain in software [can only increase restrictions](https://wiki.openwrt.org/doc/howto/wireless.utilities#iw), not decrease them. For example, a CN device could be set in software to the US regdomain, but because CN has an EIRP maximum of 20dBm, the device will not be able to transmit at the US maximum of 30dBm.

For example, to see if the regdomain is being set in firmware for an Atheros device:

```
# journalctl -kg ath:
```

For other chipsets, it may help to search for "EEPROM", "regdomain", or simply the name of the device driver.

To see if your regdomain change has been successful, and to query the number of available channels and their allowed transmit power:

```
$ iw list | grep -A 15 Frequencies:
```

[wpa_supplicant](../../Wpa_supplicant.md) can also use a regdomain in the `country=` line of `/etc/wpa_supplicant/wpa_supplicant.conf`.

It is also possible to configure the [cfg80211](https://wireless.wiki.kernel.org/en/developers/documentation/cfg80211) kernel module to use a specific regdomain by adding, for example, `options cfg80211 ieee80211_regdom=JP` as [module options](../../Kernel_module.md#setting-module-options). The module option is inherited from the [old regulatory implementation](https://wireless.wiki.kernel.org/en/developers/regulatory#the_ieee80211_regdom_module_parameter) and in modern kernels act as a userspace regulatory hint as if it came through `nl80211` through utilities like `iw` and `wpa_supplicant`.

## Rfkill caveat

Many laptops have a hardware button (or switch) to turn off the wireless card; however, the card can also be blocked by the kernel. This can be handled by [rfkill(8)](https://man.archlinux.org/man/rfkill.8). To show the current status:

`$ rfkill`
```
ID TYPE      DEVICE      SOFT      HARD
 0 bluetooth hci0   unblocked unblocked
 1 wlan      phy0   unblocked unblocked
```

If the card is *hard-blocked*, use the hardware button (switch) to unblock it. If the card is not *hard-blocked* but *soft-blocked*, use the following command:

```
# rfkill unblock wlan
```

> **Note:** It is possible that the card will go from *hard-blocked* and *soft-unblocked* state into *hard-unblocked* and *soft-blocked* state by pressing the hardware button (i.e. the *soft-blocked* bit is just switched no matter what). This can be adjusted by tuning some options of the `rfkill` [kernel module](../../Kernel_module.md).

Hardware buttons to toggle wireless cards are handled by a vendor specific [kernel module](../../Kernel_module.md). Frequently, these are [WMI](https://lwn.net/Articles/391230/) modules. Particularly for very new hardware models, it happens that the model is not fully supported in the latest stable kernel yet. In this case, it often helps to search the kernel bug tracker for information and report the model to the maintainer of the respective vendor kernel module, if it has not happened already.

See also [\[3\]](https://askubuntu.com/questions/62166/siocsifflags-operation-not-possible-due-to-rf-kill).

## Power saving

See [Power saving#Network interfaces](../../Power_management.md#network-interfaces).
