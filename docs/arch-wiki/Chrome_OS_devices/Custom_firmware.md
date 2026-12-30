---
title: "Chrome OS devices/Custom firmware"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Chrome_OS_devices/Custom_firmware"
license: "GFDL-1.3-or-later"
aliases: ["Custom firmware for Chrome OS devices"]
categories: ["Chrome OS devices"]
revision: 875693
updated: "2026-05-18"
---

# Chrome OS devices/Custom firmware

**Related articles**

- [Chromebook](../Chrome_OS_devices.md)
- [Chromebook Pixel 2](../Chromebook_Pixel_2.md)

> **Warning:** This article relies on third-party scripts and modifications, and may irreparably damage your hardware or data.

## Why flash a custom firmware?

### Pros

- Allows the use of a [UEFI](../Unified_Extensible_Firmware_Interface.md) coreboot payload (with MrChromebox's custom firmware).
- May reduce boot time.
- Removes the Developer Mode screen that some users find annoying.
- Enables VMX in models in which it is not active by default.
- Fixes some issues (like suspend).

### Cons

- Dangerous, and has the potential to render a device unusable.
- Cannot boot stock Chrome OS (you can compile [Arnold the Bat’s Chromium OS](https://github.com/arnoldthebat/chromiumos) and it should be possible to upgrade it to full blown Chrome OS with a script if the user desires).
- Custom-BIOS specific bugs may occur.

## Flashing the custom firmware

There are several approaches for flashing a custom firmware:

- Use MrChromebox's [Firmware Utility Script](https://mrchromebox.tech/#fwscript).
- Manually with `flashrom`, in this case you will need to obtain the firmware by yourself or to compile it from the coreboot sources ([official](https://doc.coreboot.org/distributions.html) or [Chromium OS fork](https://chromium.googlesource.com/chromiumos/third_party/coreboot/)).

> **Note:** With Linux kernel versions greater than 4.4, CONFIG_IO_STRICT_DEVMEM a new kernel security measure can make flashrom stop working, in that case you can try adding `iomem=relaxed` to your kernel parameters. [\[1\]](https://wiki.flashrom.org/FAQ#What_can_I_do_about_.2Fdev.2Fmem_errors.3F)

### Disable the hardware write protection

See the [Disabling the hardware write protection](Custom_firmware.md#disabling-the-hardware-write-protection) at the [Firmware write protection](Custom_firmware.md#firmware-write-protection).

### Flashing with MrChromebox's Firmware Utility Script

#### Introduction to the firmware

MrChromebox's firmware for Chromebooks and Chromeboxes has some differences compared to other third-party custom firmware, namely:

- A [UEFI](../Unified_Extensible_Firmware_Interface.md) implementation via the Tianocore coreboot payload.

- Updates for the Embedded Controller (EC) of some of the devices it supports, solving some bugs associated with other custom firmware.

- Built based on the latest coreboot upstream, rather than on the frozen source snapshot provided by Google.

- Source code and build scripts available on [github](https://github.com/MrChromebox)

#### Understanding the script

##### What MrChromebox's Firmware Utility Script script does ?

- Automatically downloads statically compiled 64-bit versions of chromium `flashrom`, `cbfstool`, and `gbb_utility`.
- Automatically detects your device/board name, current firmware, and hardware write-protect state
- Provides the option to backup your current firmware on USB (when flashing full/custom UEFI firmware).
- Automatically disables, clears, sets, and enables the software write protection as needed.
- Provides choice between RW_LEGACY, BOOT_STUB, and UEFI Full ROM firmware (types available vary based on device).
- Provides the ability to set the stock firmware's GBB flags outside of ChromeOS
- Provides the ability to remove the white Developer Mode splash screen (select models only)
- Writes and verifies the custom firmware.

##### What the script does not do ?

- Does not make you a sandwich.

> **Warning:** If you are flashing a custom firmware be prepared to the possibility that you might brick your device and make yourself familiar with the [unbricking methods](Custom_firmware.md#unbricking-your-chrome-os-device).

#### Flashing the firmware

Ensure that your device is supported by looking at the [supported device list](https://mrchromebox.tech/#devices). For some devices there is a legacy SeaBIOS (non-UEFI) firmware also available, although those are [deprecated](https://github.com/MrChromebox/firmware/issues/46) and will generally not receive further updates. Legacy firmware images also do not provide Embedded Controller updates.

If a UEFI ROM for your device is available, you can flash the Full ROM firmware using the [Firmware Utility Script](https://mrchromebox.tech/#fwscript) (after ensuring that you have removed your device's firmware write-protection screw). After successfully flashing the firmware, you can follow the [Installation guide](https://wiki.archlinux.org/title/Installation_guide) and install Arch Linux just like on any UEFI computer. [Systemd-boot](../Systemd-boot.md) is the recommended [boot loader](../Arch_boot_process.md#boot-loader) since it installs itself by default in `esp/EFI/Boot/BOOTX64.EFI`, the path that this firmware tries to boot from by default.

#### Using the script from Arch Linux

You will need to install [dmidecode](https://archlinux.org/packages/?name=dmidecode) and [which](https://archlinux.org/packages/?name=which). Furthermore, to ensure that `flashrom` can correctly flash the firmware it is necessary to boot with both the `nopat` and the `iomem=relaxed` [Kernel parameters](../Kernel_parameters.md). This is due to an [issue](https://wiki.flashrom.org/FAQ#What_can_I_do_about_.2Fdev.2Fmem_errors.3F) with the chromium build of `flashrom` used by the script, which is required since upstream `flashrom` cannot be used to set/clear the software write-protect state or range.

### Manually with flashrom

The use of the upstream [flashrom](https://archlinux.org/packages/?name=flashrom) package is discouraged as it is missing operations like `--wp-disable`, `--wp-status` and it will not write firmware successfully to the ROM of the Chromebook unless it already been programmed externally (i.e. flashing by another device over SPI with SOIC clip), this is why it is recommended to use Chromium OS's `flashrom`.

#### Get flashrom for Arch Linux

> **This article or section is out of date.** **Reason:** John Lewis has abandoned the project in 2017. Instructions use a nonexistent ChromeOS firmware from John Lewis. (Discuss in [Talk:Chrome OS devices/Custom firmware](https://wiki.archlinux.org/title/Talk:Chrome_OS_devices/Custom_firmware))

Download a 64-bit statically linked Chromium OS's `flashrom` version from <https://johnlewis.ie/flashrom> \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-15—SSL error\] and make it [executable](../Help/Reading.md#make-executable).

#### Get flashrom for Chrome OS

Chrome OS already includes `flashrom`.

#### Basic use of flashrom

> **Note:** Do not forget that `flashrom`'s location is not in `$PATH`, to execute it you will need to precede the command with `./`, i.e. `./flashrom`.

- Disable software write protection before writing to the firmware chip.

```
# flashrom --wp-disable
```

- Backup firmware from the firmware chip.

```
# flashrom -r old_firmware.bin
```

- Write firmware to the firmware chip.

```
# flashrom -w new_firmware.bin
```

> **Tip:** Find your firmware chip by running the command `flashrom -V|grep 'Found' |grep 'flash chip'`

## Flashing back stock firmware

> **Note:** The following assumes that your device is not bricked, if it does bricked then jump to [Unbricking your Chrome OS device](Custom_firmware.md#unbricking-your-chrome-os-device)

[Disable the hardware write protection](Custom_firmware.md#disabling-the-hardware-write-protection) and follow the how to [manually flash firmware with `flashrom`](Custom_firmware.md#manually-with-flashrom) to flash the backup of your stock firmware.

## Unbricking your Chrome OS device

> **Note:** This does not intended to be a thorough guide but just give you a basic understanding of the process of flashing a firmware to a bricked Chromebook. The ArchWiki is not the place for detailed hardware hacking guides so there is no sense in expanding this topic.

### Required tools

- Programmer, both the [Raspberry Pi](https://wiki.flashrom.org/RaspberryPi) and the [Bus Pirate](https://wiki.flashrom.org/Bus_Pirate) are mentioned as compatible devices on the [flashrom wiki](https://wiki.flashrom.org/). The [Bus Pirate](https://wiki.flashrom.org/Bus_Pirate) preferable as it will allow you to use Chromium OS's version of `flashrom` that supports `--wp-disable` and `--wp-status` flags.
- SOIC clip is recommended, see [\[2\]](https://wiki.flashrom.org/ISP).
- Female jumper wires.
- If you want to use Chromium OS's `flashrom` another Linux machine (32bit or 64bit) is required.

### General idea on the unbricking process

- Connect the jumper wires to the programmer and the SOIC clip.
- Connect the SOIC clip to the ROM chip.
- If your programmer is running Linux (Raspberry Pi) then modprobe the spi modules.
- If your programmer is not running Linux then connect it to your Linux machine.
- Write the firmware with `flashrom`, you might need to disable software write protection by running `flashrom` with the `--wp-disable` flag (this is why Chromium OS's `flashrom` is handy).

### Recommended reading about unbricking

- Flashrom's wiki pages on [ISP](https://wiki.flashrom.org/ISP), [Bus Pirate](https://wiki.flashrom.org/Bus_Pirate), [Raspberry Pi](https://wiki.flashrom.org/RaspberryPi) and [SOIC8](https://wiki.flashrom.org/Technology#SO8.2FSOIC8:_Small-Outline_Integrated_Circuit.2C_8_pins).
- [coreboot's wiki page on Chromebooks](https://web.archive.org/web/20190203184547/https://www.coreboot.org/Chromebooks).
- Examples of unbricking the C720: [guide](https://www.tnhh.net/posts/unbricking-chromebook-with-beaglebone.html), [pictures](https://drive.google.com/folderview?id=0B9f62MH0umbmRTA2Xzd5WHhjWEU&usp=sharing).
- Example of unbricking HP Chromebox: [guide](https://pomozok.wordpress.com/2015/01/10/chromebook-vivisection-readingwriting-rom-chip-data/)

## Firmware write protection

> **Note:** The information on this topic only intended to give you the basic understanding on the write protection feature in your Chromebook. The ArchWiki is not the place for detailed hardware hacking guides so there is no sense in expanding this topic.

The firmware (coreboot and its payloads) is stored on a SPI flash chip (usually SOIC8), portions of which are protected from writing by a combination of hardware and software measures.

As long as the write protection has not been disabled and the protected range not cleared (set to 0,0), any changes made to the unprotected (RW) parts of the firmware (mainly SeaBIOS) can be reverted via either a booted Chrome OS install or Chrome OS recovery media.

There are two parts to the firmware write protection: hardware and software.

### Hardware write protection

The hardware write protection is an electrical circuit which prevents writing to the software protection special registers; it is normally enforced by the grounding of the !WP pin on the SOIC8 chip. Thus the hardware write protection only protects directly these special registers, but indirectly also the data in the firmware chip.

Early Chromebook models (2012-2013) used a jumper or switch to implement hardware write protection. Most models from 2014-2017 used a screw, and Kabylake/Apollolake (and newer) models from 2017 on use the battery sense line (so disconnecting the battery is necessary to disable the hardware write protect).

### Software write protection

The software write protection is implemented via a special register on the firmware chip, which contain an enabled/disabled flag, as well as one or more ranges of addresses to be protected / marked as read-only.

### Understanding the Process of Disabling the Write Protection

To fully disable the write protection one would need to:

- Disable the hardware write protection of the special software register.
- Change the value of the special software register to disable software write protection, and clear the range of the protected addresses so no data will be protected (start and end at 0).

Conclusion: If one disables the software write protection and does not enable it back, then even if the hardware write protection is re-enabled, the firmware chip will remain unprotected.

#### Disabling the hardware write protection

To find the location of the hardware write-protect screw/switch/jumper and how to disable it visit the ArchWiki page for your Chromebook model (see [Chromebook Models](Chromebook.md)). If there is no information about your device on the ArchWiki then turn to [Developer Information for Chrome OS Devices](https://www.chromium.org/chromium-os/developer-information-for-chrome-os-devices) and [coreboot's Chromebooks page](https://web.archive.org/web/20190203184547/https://www.coreboot.org/Chromebooks).

#### Disabling the software write protection

> **Note:** If using MrChromebox's Firmware Utility Script to flash the firmware or set the GBB flags on your device, it is not necessary (nor recommended) to manually disable the software write protection. The Firmware Utility Script will automatically disable/clear/set/enable the software write protection as required.

Chromium OS's `flashrom` can manipulate the software write protection special registers.

- Read the status of the software write protection special registers.

```
# flashrom --wp-status
```

- Disable or enable the software write protection.

```
# flashrom --wp-disable
```

- Change software write protection addresses range.

```
# flashrom --wp-range 0 0
```

For more details on Chromium OS's `flashrom` and how to obtain it, see [#Manually with flashrom](Custom_firmware.md#manually-with-flashrom).
