---
title: "Acer Aspire E11 Series"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acer_Aspire_E11_Series"
license: "GFDL-1.3-or-later"
categories: ["Acer"]
revision: 886580
updated: "2026-10-01"
---

# Acer Aspire E11 Series

|  |  |
|---|---|
| **Device** | **Working** |
| [Intel graphics](Intel_graphics.md) | Yes |
| [Network](Network_configuration.md) | Yes |
| [Broadcom wireless](Broadcom_wireless.md) | Manual |
| Atheros Wireless | Yes |
| [ALSA](Advanced_Linux_Sound_Architecture.md) | Yes |
| [Touchpad](Laptop.md#touchpad) | Manual |
| [Webcam](Webcam_setup.md) | Yes |
| Card Reader | Yes |
| [Power management](Power_management.md) | No |

[Aspire E11 Series](https://us.acer.com/ac/en/US/content/models/laptops/aspire-e11)

## Installation

> **Warning:**
> - Should you wish to return to *Windows 8.1 with Bing*, it is imperative to [#Create a recovery drive](Acer_Aspire_E11_Series.md#create-a-recovery-drive). The correct installation medium is only available to system manufacturers, and you will have to either use this recovery drive, or send the device back for repair to return to the original state.
> - The BIOS firmware in Legacy mode (including latest versions) has several bugs (inability to turn off or suspend the computer, kernel panics, etc). Use UEFI instead.

Prior to installation, download and install the latest firmware update from [Acer](https://us.acer.com/ac/en/US/content/drivers) under Windows. Older versions of the firmware can only boot from the (black) USB 2.0 port.

To recover the Windows key at a later stage, run:

```
$ hexdump -C /sys/firmware/acpi/tables/MSDM
```

Note that this key is tied to the particular laptop model and [unusable elsewhere](https://arstechnica.com/civis/viewtopic.php?p=26623117#p26623117). See also [\[1\]](https://msdn.microsoft.com/en-us/library/windows/hardware/dn653305%28v=vs.85%29.aspx).

### Create a recovery drive

A recovery drive can made with the preinstalled *Acer eRecovery Management* application. This requires a USB-attached flash drive or hard disk with at least 16 GB free space available, and presence of the `C:/OEM` directory. All present data on the target drive will be lost.

Choose the option *Create Factory Default Backup*, select the partition Windows is installed on, and click *start*. Remove the drive afterwards - booting from the device will now start the recovery software. See [\[2\]](https://web.archive.org/web/20141201061449/http://acer--uk.custhelp.com/app/answers/detail/a_id/14303/~/create-a-recovery-usb-flash-drive-with-acer-erecovery-management-5.x) for more information.

### Booting

The Acer E3-111 does not have an optical drive.

Both [UEFI](Unified_Extensible_Firmware_Interface.md) and Legacy (BIOS) boot are supported. To switch modes, press `F2` at the boot splash screen to enter the EFI setup, then select the *Boot* tab. Alternatively, access the EFI setup by [rebooting in Windows](https://web.archive.org/web/20140815080244/http://acer-au.custhelp.com/app/answers/detail/a_id/32048/~/accessing-uefi-in-windows-8.1).

Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), then follow the [installation guide](https://wiki.archlinux.org/title/Installation_guide). An Ethernet connection is recommended, as the needed [wireless drivers](Acer_Aspire_E11_Series.md) are not included in the installation medium.

> **Note:**
> - eMMC device names start with `/dev/mmcblk` instead of the typical `/dev/sda`.
> - Use the `rootwait` [kernel parameter](Kernel_parameters.md) since the integrated flash storage is not available instantly after kernel startup.
> - Due to limited RAM, it is recommended to create a [swap](Swap.md) partition of at least 2 GB in size.
> - A UEFI boot entry may not appear upon booting the device. The solution is to copy the `.efi` file to the location Windows uses. See [UEFI#UEFI boot loader does not show up in firmware menu](Unified_Extensible_Firmware_Interface.md#uefi-boot-loader-does-not-show-up-in-firmware-menu) for details.

## Configuration

### Wi-Fi

To use the Broadcom BCM43142 chipset is, install the [broadcom-wl](Broadcom_wireless.md#broadcom-wl) driver, and load the module:

```
# modprobe wl
```

The system will now recognize the interface as `wlp2s0`, see [Network configuration/Wireless](Network_configuration/Wireless.md) for details.

### Touchpad

The E11 series include a [Precision Touchpad](https://windows.microsoft.com/en-us/windows-8/touchpad), which supports a variety of touch gestures. To enable the touchpad, append the `i8042.nopnp` [kernel parameter](Kernel_parameters.md). See [Touchpad Synaptics](Touchpad_Synaptics.md) for configuration details.

### Power management

> **The factual accuracy of this article or section is disputed.** **Reason:** The suggestion to use linux-lts was added in [2016](https://wiki.archlinux.org/title/Special:Diff/421138): we're in 2026 now. (Discuss in [Talk:Acer Aspire E11 Series](https://wiki.archlinux.org/title/Talk:Acer_Aspire_E11_Series))

You may need to use the linux-lts kernel for full support.

#### Suspend and hibernate

Suspend and hibernate should work after following [Power management/Suspend and hibernate](Power_management/Suspend_and_hibernate.md).

## Troubleshooting

### GPU

See [Intel graphics#AccelMethod](Intel_graphics.md#accelmethod).

### Start up and shutdown freeze

If you have an issue where the computer freezes during start up and shutdown, requiring multiple reboots, try adding the following to `/etc/modprobe.d/blacklist.conf`

```
blacklist dw_dmac
blacklist dw_dmac_core
```

See also [\[3\]](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/1341925) [\[4\]](https://bugzilla.redhat.com/show_bug.cgi?id=1213216)

## See also

- [Disassembly Acer E11 (RAM, HDD upgrade)](https://www.youtube.com/watch?v=5OT_RnjMess)
- [Installing Linux on Acer E11-111 (ES1-111-C3NT)](https://web.archive.org/web/20190911015438/http://blog.mdda.net/oss/2014/11/16/acer-e11-es1-111-c3nt-linux)
