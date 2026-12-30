---
title: "Dell XPS 13 (9380)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_13_(9380)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 858759
updated: "2025-12-24"
---

# Dell XPS 13 (9380)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Webcam |  | Yes |
| Infrared |  | Yes |
| Thunderbolt |  | Yes |
| Fingerprint sensor |  | No |

The Dell XPS 13 Early 2019 (9380) is the sixth-generation model of the XPS 13 line. The laptop was released in January 2019 in both a standard edition with Windows installed as well as a Developer Edition with Ubuntu 18.04 installed. There are only minor hardware differences between them, mostly in regards to the mainboard microchip manufacturers. [According to Dell](https://www.dell.com/community/Linux-Developer-Systems/XPS-13-Fingerprint-reader-Linux-support/m-p/5090726/highlight/true#M7295) the fingerprint reader is not present on the Linux variant. Just like the older versions ([9333](Dell_XPS_13_(9333).md), [9343](Dell_XPS_13_(9343).md), [9350](Dell_XPS_13_(9350).md), and [9360](Dell_XPS_13_(9360).md)) it is available in different hardware configurations as well.

The installation process for Arch on the XPS 13 does not differ from any other PC. For installation help, please see the [Installation guide](https://wiki.archlinux.org/title/Installation_guide) and [UEFI](Unified_Extensible_Firmware_Interface.md). This page covers the current status of hardware support on Arch, as well as post-installation recommendations.

## Installation

Before installing it is necessary to modify some UEFI Settings. They can be accessed by pressing the `F2` key repeatedly when booting.

- Change the SATA Mode from the default "RAID" to "AHCI". This will allow Linux to detect the NVMe SSD. If dual booting with an existing Windows installation, Windows will not boot after the change but [this can be fixed without a re-installation](https://triplescomputers.com/blog/uncategorized/solution-switch-windows-10-from-raidide-to-ahci-operation/).
- Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md).
- To boot from a USB device attached via the USB-C to USB-A adapter included in the box, you will need to enable Thunderbolt boot. Once enabled, F12 on boot will enter the boot menu.

It is also possible to use the right USB-C port directly without any UEFI adjustment.

Booting and installing from a micro SD card is also possible, as long as SD Card and SD Card Boot are both enabled in the UEFI setup.

## Content Adaptive Brightness Control

In the XPS 13 the display panels (both FHD and 4K UHD) come with Content Adaptive Brightness Control (usually referred to as CABC or DBC, sometimes also as "EcoPower") enabled by default. While disabling required flashing the display firmware in previous generations, DBC can now be disabled in recent BIOS versions in the *Video* section. To test if DBS is enabled, go to this [test page](https://web.archive.org/web/20201108115632/https://tylerwatt12.com/dc/).

## Display

The video should work with the `i915` driver of the current [linux](https://archlinux.org/packages/?name=linux) kernel. Consult [Intel graphics](Intel_graphics.md) for a detailed installation and configuration guide as well as for [Intel graphics#Troubleshooting](Intel_graphics.md#troubleshooting).

If you installed [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) and experienced hanging/freezing when launching [Xorg](Xorg.md), or when launching applications with GPU Acceleration (such as [kitty](https://archlinux.org/packages/?name=kitty) and [alacritty](https://archlinux.org/packages/?name=alacritty)), try uninstalling [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) and let Xorg fallback to modesetting driver.

When using modesetting driver, [xbacklight(1)](https://man.archlinux.org/man/xbacklight.1) may produce `No outputs have backlight property`. Replacing [xorg-xbacklight](https://archlinux.org/packages/?name=xorg-xbacklight) with [acpilight](https://aur.archlinux.org/packages/acpilight/) (AUR) fixes the problem.

If you have the 4K (3840x2160) model, also check out [HiDPI](HiDPI.md) for UI scaling configurations.

Note that the `enable_psr=1` kernel parameter appears not to work properly, at least on the touchscreen model.

## Wi-Fi

The Wi-Fi adapter contains a Qualcomm Atheros QCA6174 module. It should work out of the box with the `ath10k_pci` driver in recent [linux](https://archlinux.org/packages/?name=linux) kernels.

For any Wi-Fi issues [here](https://www.dell.com/support/article/at/de/atdhs1/sln309066/killer-wireless-firmware-update-guide-for-ubuntu-systems) is a guideline provided by Dell to install the latest Killer wireless drivers.

## Firmware

Dell provides firmware updates via Linux Vendor Firmware Service (LVFS). Refer to [Flashing BIOS from Linux#fwupd](Flashing_BIOS_from_Linux.md#fwupd) for additional information. A package is readily available at [fwupd](https://archlinux.org/packages/?name=fwupd). Updates are provided for the Thunderbolt controller as well. [There is an issue](https://github.com/dell/thunderbolt-nvm-linux/issues/10) where the Thunderbolt version number is detected as `00.00` after re-flashing (currently being investigated).

Alternatively, for the BIOS update, you can simply copy the *.exe* file from the Dell Support page to any FAT32 drive (even the boot partition seems to work). Then boot into the "BIOS Flash Update" utility by hitting `F12` at boot time.

Dell has also released updates to the SSD firmware, but these can only be updated from Windows, not from Linux.

## USB Type-C ports

The 9380 has only three Type-C ports (and no other ports, just an audio jack). Two of these (on the left side) support Thunderbolt 3. There is no power jack. A 45 W USB Type-C charger is included in the box. Any of the three Type-C ports can be used for charging. Since the laptop has no USB-A ports, one Dell-branded Type-C to A adapter is included.

Also all three Type-C ports support DisplayPort alternate mode. It is taken care of by the firmware, so it will work even with older kernels that do not otherwise support it. To the operating system it appears as if the laptop had two DisplayPort connectors (in addition to the embedded DP that the internal screen uses). So far I have tested the following adapters. All of these will appear to the operating system as if you plugged something into one of the DP connectors.

But sometime the USB Type-C port is stopped working unreasonably. You might find a temporary solution here: [\[1\]](https://www.dell.com/community/Linux-General/XPS-13-9380-Ubuntu-18-04-left-side-TB3-USB-Type-C-port-issue/td-p/7248637/page/4) Shutdown the system, unplug everything and wait for 5 minutes and the boot again.

- [\[2\]](https://www.dell.com/community/Linux-General/XPS-13-9380-Ubuntu-18-04-left-side-TB3-USB-Type-C-port-issue/td-p/7248637) (USB Type-C is stopped working).
- [\[3\]](https://www.dell.com/community/Linux-General/XPS-13-9380-Thunderbolt-3-USB-Type-C-port-not-working/td-p/7337987) XPS 13-9380 (Thunderbolt 3/USB Type-C port not working).
- [\[4\]](https://www.dell.com/community/Linux-General/XPS-13-9380-Ubuntu-18-04-left-side-TB3-USB-Type-C-port-issue/td-p/7248637/page/4) (Dell XPS 13 9380 Thunderbolt 3 (USB Type-C) stopped work).
