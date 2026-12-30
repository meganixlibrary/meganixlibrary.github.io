---
title: "Network configuration/Wireless: Troubleshooting drivers and firmware"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless#Troubleshooting_drivers_and_firmware"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
part_of: "Network_configuration/Wireless.md"
---

# Network configuration/Wireless: Troubleshooting drivers and firmware

This section covers methods and procedures for installing kernel modules and *firmware* for specific chipsets, that differ from generic method.

See [Kernel modules](../../Kernel_module.md) for general information on operations with modules.

## Ralink/MediaTek

Some chipsets require additional firmware: [linux-firmware-mediatek](https://archlinux.org/packages/?name=linux-firmware-mediatek)

### rt2x00

Unified driver for Ralink chipsets (it replaces `rt2500`, `rt61`, `rt73`, etc). This driver has been in the Linux kernel since 2.6.24, you only need to load the right module for the chip: `rt2400pci`, `rt2500pci`, `rt2500usb`, `rt61pci` or `rt73usb` which will autoload the respective `rt2x00` modules too.

A list of devices supported by the modules is available at the project's [homepage](https://web.archive.org/web/20150507023412/http://rt2x00.serialmonkey.com/wiki/index.php/Hardware).

**Additional notes**

- Since kernel 3.0, rt2x00 includes also these drivers: `rt2800pci`, `rt2800usb`.
- Since kernel 3.0, the staging drivers `rt2860sta` and `rt2870sta` are replaced by the mainline drivers `rt2800pci` and `rt2800usb` [\[6\]](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=fefecc6989b4b24276797270c0e229c07be02ad3).
- Some devices have a wide range of options that can be configured with `iwpriv`. These are documented in the [source tarballs](https://web.archive.org/web/20111105120212/http://web.ralinktech.com:80/ralink/Home/Support/Linux.html) available from Ralink.

### rt3090

For devices which use the rt3090 chipset, it should be possible to use the `rt2800pci` driver; however, it does not work with this chipset very well (e.g. sometimes it is not possible to use higher rate than 2Mb/s).

### rt3290

The rt3290 chipset is recognised by the kernel `rt2800pci` module. However, some users experience problems and reverting to a patched Ralink driver seems to be beneficial in these [cases](https://bbs.archlinux.org/viewtopic.php?id=161952).

### rt3573

New chipset as of 2012. It may require proprietary drivers from Ralink. Different manufacturers use it; see the [Belkin N750 DB wireless usb adapter](https://bbs.archlinux.org/viewtopic.php?pid=1164228#p1164228) forums thread.

### mt7612u

New chipset as of 2014, released under their new commercial name MediaTek. It is an AC1200 or AC1300 chipset. Manufacturer provides drivers for Linux on their [support page](https://www.mediatek.com/products/broadband-Wifi/mt7612u). As of kernel 5.5 it should be supported by the included `mt76` driver.

[DFS channels are currently not supported in 5 GHz AP mode](https://github.com/morrownr/7612u/blob/main/README.md#known-issues).

### mt7921 / mt7922

There are some high latency problems with these MediaTek chipsets. To fix this, the only solution is to disable ASPM:

`/etc/modprobe.d/wifi.conf`
```
options mt7921e disable_aspm=1
```

This configuration file will take effect on next reboot or after reloading the module with [modprobe](../../Kernel_module.md):

```
# modprobe -r mt7921e && modprobe mt7921e
```

These are also sometimes branded as AMD RZ608 (mt7921) and RZ616 (mt7922).

## Realtek

> **This article or section is out of date.** **Reason:** Need complete reorganisation: most drivers are now in kernel, and covered by rtw88 and rtw89 series. However there is useful information or alternative out-of-tree drivers that could help those who experience difficulties. (Discuss in [Talk:Network configuration/Wireless](https://wiki.archlinux.org/title/Talk:Network_configuration/Wireless))

See [\[7\]](https://wikidevi.wi-cat.ru/Realtek) for a list of Realtek chipsets and specifications.

### rtl8192cu

The driver is now in the kernel, but many users have reported being unable to make a connection although scanning for networks does work.

[8192cu-dkms](https://aur.archlinux.org/packages/8192cu-dkms/) (AUR) includes many patches; try this if it does not work fine with the driver in kernel.

### rtl8723ae/rtl8723be

The `rtl8723ae` and `rtl8723be` modules are included in the mainline Linux kernel.

Some users may encounter errors with powersave on this card. This is shown with occasional disconnects that are not recognized by high level network managers ([netctl](../../Netctl.md), [NetworkManager](../../NetworkManager.md)). This error can be confirmed by running `dmesg -w` as root or `journalctl -f` as root and looking for output related to powersave and the `rtl8723ae`/`rtl8723be` module. If you have this issue, use the `fwlps=0` [kernel module parameter](../../Kernel_module.md#setting-module-options) which should prevent the Wi-Fi card from automatically sleeping and halting connection.

If you have poor signal, perhaps your device has only one physical antenna connected, and antenna autoselection is broken. You can force the choice of antenna with `ant_sel=1` or `ant_sel=2` kernel option. [\[8\]](https://bbs.archlinux.org/viewtopic.php?id=208472)

### rtl88xxau

Realtek chipsets rtl8811au, rtl8812au, rtl8814au and rtl8821au designed for various USB adapters ranging from AC600 to AC1900. Several packages provide various kernel drivers, these require [DKMS](../../Dynamic_Kernel_Module_Support.md) (the [dkms](https://archlinux.org/packages/?name=dkms) package and the kernel headers installed):

| Chipset | Package | Notes |
|---|---|---|
| rtl88xxyy | [rtw88-dkms-git](https://aur.archlinux.org/packages/rtw88-dkms-git/) (AUR) | A backport of the Realtek Wi-Fi 5 drivers from the wireless-next repo. Supports:<br>- PCIe: RTL8723DE, RTL8814AE, RTL8821CE, RTL8822BE, RTL8822CE<br>- SDIO: RTL8723CS, RTL8723DS, RTL8821CS, RTL8822BS, RTL8822CS<br>- USB : RTL8723DU, RTL8811AU, RTL8811CU, RTL8812AU, RTL8812BU, RTL8812CU, RTL8814AU, RTL8821AU, RTL8821CU, RTL8822BU, RTL8822CU |
| rtl8812au | [rtl8812au-dkms-git](https://aur.archlinux.org/packages/rtl8812au-dkms-git/) (AUR) | (probably deprecated) Alternative official Realtek driver version for rtl8812au **only**. |
| rtl8811au, rtl8821au | [rtl8821au-dkms-git](https://aur.archlinux.org/packages/rtl8821au-dkms-git/) (AUR) | (probably deprecated) Alternative driver version for rtl8821au. |
| rtl8814au | [rtl8814au-dkms-git](https://aur.archlinux.org/packages/rtl8814au-dkms-git/) (AUR) | (probably deprecated) Possibly works for rtl8813au too. |

### rtl8811cu/rtl8821cu

[rtl8821cu-dkms-git](https://aur.archlinux.org/packages/rtl8821cu-dkms-git/) (AUR) provides a kernel module for the Realtek 8811cu and 8821cu chipset.

This requires [DKMS](../../Dynamic_Kernel_Module_Support.md), so make sure you have your proper kernel headers installed.

If no wireless interface shows up even though the `8821cu` module is loaded, you may need to manually specify the `rtw_RFE_type` [kernel module parameter](../../Kernel_module.md#setting-module-options) [\[9\]](https://forums.linuxmint.com/viewtopic.php?p=1913190&sid=68f2d6eff91cd47e184ae5a56385dc02#p1913190)[\[10\]](https://github.com/brektrou/rtl8821CU/issues/83). Try e.g. `rtw_RFE_type=0x26`, other values might also work.

### rtl8821ce

[rtl8821ce-dkms-git](https://aur.archlinux.org/packages/rtl8821ce-dkms-git/) (AUR) provides a kernel module for the Realtek 8821ce chipset found in the Asus X543UA.

This requires [DKMS](../../Dynamic_Kernel_Module_Support.md), so make sure you have your proper kernel headers installed.

> **Note:** It has been reported [\[11\]](https://bbs.archlinux.org/viewtopic.php?id=273440) that the default `rtl8821ce` module provided by Realtek is broken for Linux kernel ≥ 5.9, which may lead to low connectivity. The AUR version above should be preferred. See [the statement on GitHub.](https://github.com/tomaspinho/rtl8821ce#wi-fi-not-working-for-kernel--59) Use `lspci -k` to check whether the default kernel driver (`rtw88_8821ce`) is in use. If it is, [blacklist](../../Kernel_module.md#blacklisting) it and reboot your system.

### rtl8822bu

[rtl88x2bu-dkms-git](https://aur.archlinux.org/packages/rtl88x2bu-dkms-git/) (AUR) provides a kernel module for the Realtek 8822bu chipset found in the Edimax EW7822ULC USB3, Asus AC53 Nano USB 802.11ac and TP-Link Archer T3U adapter.

This requires [DKMS](../../Dynamic_Kernel_Module_Support.md), so make sure you have your proper kernel headers installed.

### rtl8xxxu

> **This article or section needs expansion.** **Reason:** Specific issues with the mainline module and kernel versions should be stated. (Discuss in [Talk:Network configuration/Wireless](https://wiki.archlinux.org/title/Talk:Network_configuration/Wireless))

Issues with the `rtl8xxxu` mainline kernel module may be solved by compiling a third-party module for the specific chipset. The source code can be found in [GitHub repositories](https://github.com/lwfinger?tab=repositories).

Some drivers may be already prepared in the AUR, e.g. [rtl8723bu-dkms-git](https://aur.archlinux.org/packages/rtl8723bu-dkms-git/) (AUR), [rtl8852au-dkms-git](https://aur.archlinux.org/packages/rtl8852au-dkms-git/) (AUR), [rtl8852bu-dkms-git](https://aur.archlinux.org/packages/rtl8852bu-dkms-git/) (AUR), [rtl8852cu-dkms-git](https://aur.archlinux.org/packages/rtl8852cu-dkms-git/) (AUR).

### RTW88

RWT88 kernel module is included in all [officially supported](../../Kernel.md#officially-supported-kernels) Arch Linux kernels. The number of supported devices grew over time, currently it supports most RTW88 chip devices if configured and compiled to do so.

As of Linux 6.10.3, the driver supports: 882BE (*possibly*), 8703B, 8723CS, 8723D, 8723DE, 8723DS, 8723DU, 8723X, 8821C, 8821CE, 8821CS, 8821CU, 8822B, 8822BE, 8822BS, 8822BU, 8822C, 8822CE, 8822CS, 8822CU.

To get more up-to-date list, Ctrl+F `CONFIG_RTW88_` [linux](https://archlinux.org/packages/?name=linux)'s [config](https://gitlab.archlinux.org/archlinux/packaging/packages/linux/-/blob/main/config) or check out [wireless-next upstream](https://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless-next.git/tree/drivers/net/wireless/realtek/rtw88/Kconfig).

**Make sure** that [wireless-regdom is configured](../../NetworkManager.md). Otherwise, you will be **able to see** all Wi-Fi networks, but **will not be able to connect**. Out-of-tree driver [rtl88x2bu-dkms-git](https://aur.archlinux.org/packages/rtl88x2bu-dkms-git/) (AUR) can connect without such configuration, so it's important to set regulatory domain when switching from it.

Here is how those symptoms look in dmesg:

```
[ +13.369951] wlan0: send auth to *WiFi_AP_mac* (try 1/3)
[  +0.000685] wlan0: authenticated
[  +0.000449] wlan0: associate with *WiFi_AP_mac* (try 1/3)
[  +0.000866] wlan0: RX AssocResp from *router_mac* (capab=0x1011 status=0 aid=2)
[  +0.323058] wlan0: associated
[  +0.000046] wlan0: deauthenticating from *WiFi_AP_mac* by local choice (Reason: 3=DEAUTH_LEAVING)
```

And in iwd log:

```
event: state, old: autoconnect_full, new: connecting
event: connect-timeout, reason: 0
event: connect-failed, status: 1
```

### RTW89

The RTW89 kernel module has been merged into the upstream kernel and provides support for newer Realtek wireless chipsets.

This driver supports: 8852AE, 8851BE, 8852BE, and 8852CE.

On some computers, you may experience unstable connections. It seems like a common issue on late models from HP and Lenovo. Try disabling ASPM-related features using the config below.

`/etc/modprobe.d/70-rtw89.conf`
```
options rtw89_pci disable_aspm_l1=y disable_aspm_l1ss=y
options rtw89_core disable_ps_mode=y
```

See also:

- <https://github.com/lwfinger/rtw89#option-configuration>
- <https://github.com/lwfinger/rtw89/issues/275#issuecomment-1784155449>

## Qualcomm Atheros

There are different drivers for devices with Qualcomm Atheros chipset:

- `ath5k` is a driver which replaces the obsolete `madwifi` driver. Currently a better choice for some chipsets, but not all chipsets are supported (see below).
- `ath9k` is intended for newer Atheros chipsets. All of the chips with 802.11n capabilities are supported.
- `ath12k` is a Linux driver for Qualcomm Wi-Fi 7 (IEEE 802.11be) devices. ath12k uses mac80211.

There are some other drivers for some Atheros devices. See [Linux Wireless documentation](https://wireless.docs.kernel.org/en/latest/en/users/drivers/atheros.html#pci-pci-e-ahb-drivers) for details.

### ath5k

External resources:

- <https://wireless.docs.kernel.org/en/latest/en/users/drivers/ath5k.html>
- [Debian:ath5k](https://wiki.debian.org/ath5k)

If you find web pages randomly loading very slow, or if the device is unable to lease an IP address, try to switch from hardware to software encryption by loading the `ath5k` module with `nohwcrypt=1` option. See [Kernel modules#Setting module options](../../Kernel_module.md#setting-module-options) for details.

Some laptops may have problems with their wireless LED indicator flickering red and blue. To solve this problem, do:

```
# echo none > /sys/class/leds/ath5k-phy0::tx/trigger
# echo none > /sys/class/leds/ath5k-phy0::rx/trigger
```

For alternatives, see [this bug report](https://bugzilla.redhat.com/show_bug.cgi?id=618232).

### ath9k

External resources:

- <https://wireless.wiki.kernel.org/en/users/drivers/ath9k>
- [Debian:ath9k](https://wiki.debian.org/ath9k)

As of Linux 3.15.1, some users have been experiencing a decrease in bandwidth. In some cases, this can fixed by setting the `nohwcrypt=1` [kernel module parameter](../../Kernel_module.md#setting-module-options) for the `ath9k` module.

> **Note:** Use the command `lsmod` to see what modules are in use and change `ath9k` if it is named differently (e.g. `ath9k_htc`).

#### Power saving

Although [Linux Wireless](https://wireless.docs.kernel.org/en/latest/en/users/documentation/dynamic-power-save.html) says that dynamic power saving is enabled for Atheros ath9k single-chips newer than AR9280, for some devices (e.g. AR9285), [powertop](https://archlinux.org/packages/?name=powertop) might still report that power saving is disabled. In this case, enable it manually.

On some devices (e.g. AR9285), enabling the power saving might result in the following error:

`# iw dev wlan0 set power_save on`
```
command failed: Operation not supported (-95)
```

The solution is to set the `ps_enable=1` [kernel module parameter](../../Kernel_module.md#setting-module-options) for the `ath9k` module.

## Intel

### iwlegacy

[iwlegacy](https://wireless.docs.kernel.org/en/latest/en/users/drivers/iwlegacy.html) is the wireless driver for Intel's 3945 and 4965 wireless chips. The firmware is included in the [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel) package.

[udev](../../Udev.md) should load the driver automatically, otherwise load `iwl3945` or `iwl4965` manually. See [Kernel modules](../../Kernel_module.md) for details.

If you have problems connecting to networks in general (e.g. random failures with your card on bootup or your link quality is very poor), try to disable 802.11n:

`/etc/modprobe.d/iwl4965.conf`
```
options iwl4965 11n_disable=1
```

### iwlwifi

[iwlwifi](https://wireless.wiki.kernel.org/en/users/drivers/iwlwifi) is the wireless driver for Intel's current wireless chips, such as 5100AGN, 5300AGN, and 5350AGN. See the [full list of supported devices](https://wireless.wiki.kernel.org/en/users/drivers/iwlwifi#supported_devices).

If you have problems connecting to networks in general or your link quality is very poor, try to disable 802.11n, and perhaps also enable software encryption:

`/etc/modprobe.d/iwlwifi.conf`
```
options iwlwifi 11n_disable=1 swcrypto=1
```

If you have a problem with slow uplink speed you may try disabling [power saving](../../Power_management.md#network-interfaces) for your wireless adapter.

If you have an 802.11ax (Wi-Fi 6) access point and have problems detecting the beacons or an unreliable connection, review [Intel Article 54799](https://www.intel.com/content/www/us/en/support/articles/000054799/network-and-i-o/wireless.html).

> **Note:** Using `11n_disable=1` will also prevent 802.11ac and only allow connection with slower protocols (802.11a in the 5GHz band or 802.11b/g in the 2.4 GHz band).

#### Bluetooth coexistence

> **This article or section is out of date.** **Reason:** Since kernel version 5.8, the `bt_coex_active` and `sw_crypto` module options have been disabled for the hardware handled by the `iwlmvm` kernel module. For older hardware handled by the `iwldvm` module, the options are still enabled. (Discuss in [Talk:Network configuration/Wireless](https://wiki.archlinux.org/title/Talk:Network_configuration/Wireless))

If you have difficulty connecting a bluetooth headset and maintaining good downlink speed, try disabling [Bluetooth coexistence](https://wireless.docs.kernel.org/en/latest/en/users/drivers/iwlwifi.html#wi-fi-bluetooth-coexistence):

`/etc/modprobe.d/iwlwifi.conf`
```
options iwlwifi bt_coex_active=0
```

#### Firmware issues

Make sure your [firmware is fully updated](../../Fwupd.md#setup-for-uefi-upgrade) before trying anything else.

You may have some issue where the driver outputs stack traces & errors, which can cause some stuttering.

`# dmesg`
```
Microcode SW error detected.  Restarting 0x2000000.
```

Alternatively, you may simply experience miscellaneous issues (e.g. [connection issues on 5GHz, random disconnections, no connection on resume](https://web.archive.org/web/20221119172710/https://www.reddit.com/r/archlinux/comments/x0v5jj/rant_intel_wifi_firmwares_are_utter_garbage/)).

To confirm it is the cause of the issues, [downgrade](https://wiki.archlinux.org/title/Downgrading_packages) the package [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel).

If confirmed, move the buggy firmware files so that an older version is loaded (to be able to have an up to date [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel) since it is not only providing firmware updates for your Intel Wi-Fi card):

```
# for i in {64..73} ; do mv /usr/lib/firmware/iwlwifi-ty-a0-gf-a0-$i.ucode.xz /usr/lib/firmware/iwlwifi-ty-a0-gf-a0-$i.ucode.xz.bak ; done
```

To avoid having to repeat these steps manually after each update, use the [NoExtract](https://wiki.archlinux.org/title/Pacman#Skip_files_from_being_installed_to_system) and [NoUpgrade](https://wiki.archlinux.org/title/Pacman#Skip_file_from_being_upgraded) arrays in `pacman.conf` with a wildcard to block their installation.

#### Adapter not detected after booting from Windows

If the Wi-Fi adapter is not getting detected after finishing a session in Windows, this might be due to Windows' **Fast Startup** feature which is enabled by default. Try [disabling Fast Startup](../../Dual_boot_with_Windows.md#windows-settings). The [iwlwifi kernel driver wiki has an entry for this](https://wireless.wiki.kernel.org/en/users/drivers/iwlwifi#about_dual-boot_with_windows_and_fast-boot_enabled).

### Disabling LED blink

> **Note:** This works with the `iwlegacy` and `iwlwifi` drivers.

The default settings on the module are to have the LED blink on activity. Some people find this extremely annoying. To have the LED on solid when Wi-Fi is active, you can use the [systemd-tmpfiles](../../Systemd.md#systemd-tmpfiles---temporary-files):

`/etc/tmpfiles.d/phy0-led.conf`
```
w /sys/class/leds/phy0-led/trigger - - - - phy0radio
```

Run `systemd-tmpfiles --create phy0-led.conf` for the change to take effect, or reboot.

To see all the possible trigger values for this LED:

```
# cat /sys/class/leds/phy0-led/trigger
```

> **Tip:** If you do not have `/sys/class/leds/phy0-led`, you may try to use the `led_mode="1"` [module option](../../Kernel_module.md#setting-module-options). It should be valid for both `iwlwifi` and `iwlegacy` drivers.

## Aicsemi

### AIC8800/8801/8800DC/8800DW/8800FC

The [aic8800-dkms](https://aur.archlinux.org/packages/aic8800-dkms/) (AUR) package should be used with these devices. These drivers are out of the mainline Linux kernel and require [DKMS](../../Dynamic_Kernel_Module_Support.md).

### AIC8800D80

For this chip variant, [aic8800d80-dkms](https://aur.archlinux.org/packages/aic8800d80-dkms/) (AUR) package should be used instead of the one mentioned above.

## Broadcom

See [Broadcom wireless](../../Broadcom_wireless.md).

## Other drivers/devices

### Tenda w322u

Treat this Tenda card as an `rt2870sta` device. See [#rt2x00](troubleshooting-drivers-and-firmware.md#rt2x00).

### orinoco

This should be a part of the kernel package and be installed already.

Some Orinoco chipsets are Hermes II. You can use the `wlags49_h2_cs` driver instead of `orinoco_cs` and gain WPA support. To use the driver, [blacklist](../../Kernel_module.md#blacklisting) `orinoco_cs` first.

### prism54

The driver `p54` is included in kernel, but you have to download the appropriate firmware for your card from [this site](https://wireless.wiki.kernel.org/en/users/drivers/p54#firmware) and install it into the `/usr/lib/firmware` directory.

> **Note:** There is also an older, deprecated driver `prism54`, which might conflict with the newer driver (`p54pci` or `p54usb`). Make sure to [blacklist](../../Kernel_module.md#blacklisting) `prism54`.

### zd1211rw

[zd1211rw](https://sourceforge.net/projects/zd1211/) is a driver for the ZyDAS ZD1211 802.11b/g USB WLAN chipset, and it is included in recent versions of the Linux kernel. See [\[12\]](https://wireless.docs.kernel.org/en/latest/en/users/drivers/zd1211rw/devices.html) for a list of supported devices. You only need to [install](../../Help/Reading.md#installation-of-packages) the firmware for the device, provided by the [zd1211-firmware](https://aur.archlinux.org/packages/zd1211-firmware/) (AUR) package.

### hostap_cs

[Host AP](https://hostap.epitest.fi/) is a Linux driver for wireless LAN cards based on Intersil's Prism2/2.5/3 chipset. The driver is included in Linux kernel.

> **Note:** Make sure to [blacklist](../../Kernel_module.md#blacklisting) the `orinico_cs` driver, it may cause problems.

## ndiswrapper

Ndiswrapper is a wrapper script that allows you to use some Windows drivers in Linux. You will need the *.inf* and *.sys* files from your Windows driver.

> **Tip:** If you need to extract these files from an *.exe* file, you can use [cabextract](https://archlinux.org/packages/?name=cabextract).

Follow these steps to configure ndiswrapper.

1. Install [ndiswrapper](https://archlinux.org/packages/?name=ndiswrapper).
2. Install the driver to `/etc/ndiswrapper/`:
   ```
   # ndiswrapper -i filename.inf
   ```
3. List all installed drivers for ndiswrapper:
   ```
   $ ndiswrapper -l
   ```
4. Let ndiswrapper write its configuration in `/etc/modprobe.d/ndiswrapper.conf`:
   ```
   # ndiswrapper -m
   # depmod -a
   ```

The ndiswrapper install is almost finished; you can [load the module at boot](../../Kernel_module.md#automatic-module-loading).

Test that ndiswrapper will load now:

```
# modprobe ndiswrapper
```

See [Network configuration#Listing network interfaces](../../Network_configuration.md#listing-network-interfaces) for more assurance the wireless interface now exists.

If you have problems, some help is available at: [ndiswrapper howto](https://sourceforge.net/p/ndiswrapper/ndiswrapper/HowTos/) and [ndiswrapper FAQ](https://sourceforge.net/p/ndiswrapper/ndiswrapper/FAQ/).
