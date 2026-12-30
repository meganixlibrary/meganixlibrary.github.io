---
title: "Chrome OS devices"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Chrome_OS_devices"
license: "GFDL-1.3-or-later"
aliases: ["Chromebook"]
categories: ["Chrome OS devices"]
revision: 866662
updated: "2026-02-21"
---

# Chrome OS devices

**Related articles**

- [Chrome OS devices/Crostini](Chrome_OS_devices/Crostini.md)
- [Chrome OS devices/Chromebook](Chrome_OS_devices/Chromebook.md)
- [Chrome OS devices/Custom firmware](Chrome_OS_devices/Custom_firmware.md)
- [Installation guide](https://wiki.archlinux.org/title/Installation_guide)
- [Laptop](Laptop.md)

> **Warning:** This article relies on third-party scripts and modifications, and may irreparably damage your hardware or data.

This article was created to provide information on how to get Arch installed on the series of Chrome OS devices built by Acer, HP, Samsung, Toshiba, and Google. Currently this page is being overhauled, and more model specific pages are being built with some of the information listed below.

> **Note:** This article describes how to install Arch Linux by activating developer mode. For instructions on how to install Arch Linux in a ChromeOS container without having to enable developer mode see [Crostini](Chrome_OS_devices/Crostini.md)

## Introduction

### Legacy Boot Mode

All recent Intel-based Chrome OS devices (starting with the 2013 Chromebook Pixel) feature a Legacy Boot Mode, designed to allow the user to boot Linux. Legacy Boot Mode has a dedicated firmware region, `RW_LEGACY`, which is designed to be user-writeable (hence the 'RW' notation) and is completely separate from the ChromeOS portion of the firmware (ie, it is safe to update and cannot brick the device). It is enabled by the [SeaBIOS](https://seabios.org/) payload of [coreboot](https://www.coreboot.org/), the open-source firmware used for all Chrome OS devices (with the exception of the first generation of Chromebooks and a few early ARM models). SeaBIOS behaves like a traditional BIOS that boots into the MBR of the disk, and from there into standard boot loaders like Syslinux and GRUB.

Models with a Core-i based SoC (Haswell, Broadwell, Skylake, KabyLake) mostly ship with a functional Legacy Boot Mode payload; updating to a 3rd party build can provide bug fixes and additional features. Models with an Atom-based SoC (Baytrail, Braswell, Apollolake) have Legacy Boot Mode capability, but do not ship with a RW_LEGACY/SeaBIOS payload (that part of the firmware is blank). These models require a 3rd party RW_LEGACY firmware to be loaded for Legacy Boot Mode to be functional.

#### Models without Legacy Boot Mode/SeaBIOS

One of the following approaches can be taken in order to install Arch Linux on Chrome OS devices which did not ship with SeaBIOS as part of the installed firmware:

- If the device supports Legacy Boot Mode, but does not ship with a functional `RW_LEGACY` payload (or does not ship with one at all), one can flash a SeaBIOS or edk2 payload to the `RW_LEGACY` part of the firmware. This is 100% safe, as it writes to a user-writeable area of the firmware image which is completely separate from/does not affect ChromeOS. The easiest way to install/update the RW_LEGACY firmware on your ChromeOS device is via MrChromebox's [Firmware Utility Script](Chrome_OS_devices/Custom_firmware.md#flashing-with-mrchromeboxs-firmware-utility-script), which supports the widest range of devices and offers the most up-to-date SeaBIOS and edk2 builds; one can also update the `RW_LEGACY` firmware manually with Chrome OS' `flashrom` (requires downloading/compiling your own build), or use John Lewis' `flash_chromebook_rom.sh` script (no longer supported). The MrChromebox script installs SeaBIOS for devices with older firmware, and edk2 for devices with newer firmware.
- Flash a full [custom firmware](Chrome_OS_devices/Custom_firmware.md) which includes either a SeaBIOS or UEFI payload, and removes all the ChromeOS-specific parts.
- Flash the `BOOT_STUB` part of the firmware. This method replaces the stock ChromeOS payload (depthcharge) with SeaBIOS. This is theoretically a safer approach than flashing the full firmware but there might be some limitations (e.g. no support in suspend or VMX). This is the `Modify ROM to run SeaBIOS exclusively` option in John Lewis' `flash_chromebook_rom.sh` script and `Flash BOOT_STUB firmware` option in MrChromebox's.
- Take the ChrUbuntu approach which uses the Chrome OS kernel and modules.
- Build and sign your own kernel, see [\[1\]](https://plus.google.com/+OlofJohansson/posts/34PYU79eUqP) [\[2\]](https://github.com/drsn0w/chromebook_kernel_tools/blob/master/install_arch_linux.md).

The [Installation](Chrome_OS_devices.md#installation) process described on this page tries to cover the method of installing Arch Linux on models without SeaBIOS by flashing a custom firmware.

### Firmware write protection intro

All Chrome OS devices features firmware write protection, which restricts write access to certain regions of the flash chip. It is important to be aware of it as one might need to disable the hardware write protection as part of the installation process (to update GBB flags or flash a custom firmware).

For more details see [Custom firmware for Chrome OS devices#Firmware write protection](Chrome_OS_devices/Custom_firmware.md#firmware-write-protection).

### Prerequisites

- Visit the ArchWiki page for your [Chrome OS device](Chrome_OS_devices.md#chrome-os-devices-1).
- If there is no ArchWiki page for your device then before proceeding, gather information about the device and if you succeed in installing Arch Linux, then consider adding a new ArchWiki page for your model (you can use existing pages in [Category:Chrome OS devices](Category/Chrome_OS_devices.md) as examples).
- Read this guide completely and make sure you understand all the steps before making any changes.

## Chrome OS devices

See [Chrome OS devices/Chromebook](Chrome_OS_devices/Chromebook.md) for hardware comparison with details about SeaBIOS availability and storage expansion.

### General hardware recommendations and remarks

- MyDigitalSSD M.2 NGFF SSD drives are probably the most popular choice when upgrading the internal SSD of a Chrome OS device. There are multiple accounts of failing MyDigitalSSD SSD drives at the Acer C720 topic on the Arch forums [\[3\]](https://bbs.archlinux.org/viewtopic.php?pid=1461993#p1461993) [\[4\]](https://bbs.archlinux.org/viewtopic.php?pid=1474680#p1474680) [\[5\]](https://bbs.archlinux.org/viewtopic.php?pid=1460460#p1460460) and much more on the web. If the SSD was upgraded to a MyDigitalSSD model then it is highly recommended to backup the system and data frequently. It might be advisable to upgrade the SSD with a different brand. Notice that this might be due to a SSD firmware issue so updating the SSD firmware is highly recommended.
- Transcend MTS400 M.2 NGFF SSD drives are failing (at least with stock Coreboot firmware) when ALPM is enabled, ATM there is no SSD firmware update that fixing this bug, so it is highly advisable to disabled ALPM if a power management daemon has been installed (which enabled it), see [Resolving SATA power management related errors](Solid_state_drive.md#resolving-sata-power-management-related-errors) and [how to disable ALPM in Chrome OS](https://superuser.com/questions/887916/transcend-mts400-ssd-crashes-my-acer-c720-chromebook-how-to-disable-sata-power).

## Installation

> **Warning:** Installation on ChromeOS devices that do not ship with SeaBIOS requires flashing a custom firmware, certain types of which have the potential to brick your device.

> **Note:** While the following information should fit all the ChromeOS devices with coreboot firmware (shipped with SeaBIOS payload or without), it is possible that with some models you may need to make further adjustments.

The general installation procedure:

- Enable developer mode.
- ChromeOS device with functional Legacy Boot Mode/SeaBIOS:
  - Enable Legacy Boot Mode.
  - Set SeaBIOS as default (optional but highly recommended, requires disabling the write protection).
- ChromeOS device without functional Legacy Boot Mode:
  - Flash one of the following types of custom firmware
    - Flash RW_LEGACY firmware (zero risk)
    - Flash BOOT_STUB firmware (very low risk).
    - Flash Full custom firmware (low risk).
- Prepare the installation media.
- Boot Arch Linux installation media and install Arch.

### Enabling developer mode

[Developer Mode](https://www.chromium.org/chromium-os/developer-library/guides/device/developer-mode/#enable-developer-mode) is necessary in order to access the superuser shell inside ChromeOS, which is required for making changes to the system like allow booting through SeaBIOS.

> **Warning:** Enabling Developer Mode will wipe all of your data.

To enable developer mode:

- Press and hold the `Esc+⟳` (where `F3` would normally be) keys, then press the `Power` button. This enters Recovery Mode.
  - Chromeboxes have a dedicated Recovery button, which should be pressed/held while powering on
- Press `Ctrl+d` (no prompt). It will ask you to confirm, then the system will revert its state and enable Developer Mode.

> **Note:**
> - Sometimes, pressing `Ctrl+d` will prompt you to turn off OS Verification. Do so, then press and hold `Ctrl+d` again, until the system reboots into a warning for developer mode.
> - Press `Ctrl+d` (or wait 30 seconds for the beep and boot) at the white boot splash screen to enter ChromeOS.

### Accessing the superuser shell

After you have enabled the Developer Mode, you will need to access the superuser shell. How you do this depends on whether you have configured ChromeOS or not.

#### Accessing the superuser shell without logging into ChromeOS

If you have not configured ChromeOS, just press `Ctrl+Alt+F2` (F2 is the "forward" arrow on the top row, →), you will see a login prompt.

- Use `chronos` as the username, it should not prompt you for a password.
- Become superuser with [sudo](Sudo.md), use the command `sudo su -`.

#### Accessing the superuser shell when logged into ChromeOS

> **Note:** As of ChromeOS version 117, this approach no longer works as using the `sudo` command in the crosh shell is not allowed. The other approach above is the only way to access the superuser shell.

If you have configured ChromeOS already:

- Open a crosh window with `Ctrl+Alt+t`.
- Open a bash shell with the `shell` command.
- Become superuser with [sudo](Sudo.md), use the command `sudo su -` to accomplish that.

### Enabling Legacy Boot Mode

If your ChromeOS device did not ship with Legacy Boot Mode support via SeaBIOS, or you prefer to install a custom firmware, then continue to [#Flashing a custom firmware](Chrome_OS_devices.md#flashing-a-custom-firmware).

This will enable the pre-installed version of SeaBIOS through the Developer Mode screen in coreboot.

- Inside your superuser shell enter:

```
# crossystem dev_boot_legacy=1
```

- Reboot the machine.

You can now start SeaBIOS by pressing `Ctrl+l` at the white boot splash screen.

> **Note:** If you intend to stay using pre-installed SeaBIOS route and think you will not appreciate having to press `Ctrl+l` every time you boot to reach SeaBIOS, then you can set coreboot to boot to SeaBIOS by default. This requires disabling the hardware firmware write protection.

You should now have SeaBIOS enabled on your ChromeOS device, if you choose to not set it as default then you can continue to [#Installing Arch Linux](Chrome_OS_devices.md#installing-arch-linux).

#### Boot to SeaBIOS by default

To boot SeaBIOS by default, you will need to run the [set_gbb_flags.sh](https://chromium.googlesource.com/chromiumos/platform/vboot_reference/+/master/scripts/image_signing/set_gbb_flags.sh) script, which is part of ChromeOS. The script uses flashrom and gbb_utility to read the RO_GBB firmware region, modify the flags, and write it back to flash. The GBB flags can also be set using MrChromebox's [Firmware Utility Script](https://mrchromebox.tech/#fwscript) under either ChromeOS or Arch (the latter requiring booting with specific kernel parameters to relax memory access restrictions).

> **Warning:** If you do not set the GBB flags, then a fully discharged or disconnected battery will reset `dev_boot_legacy` crossystem flag to its default value, removing the ability to boot in Legacy Boot Mode. While this used to require you to recover Chrome OS and wipe your Arch Linux installation on the internal storage, the GalliumOS developers have created a set of "fixflags" recovery images, which rather than wiping internal storage, will instead simply re-set the `dev_boot_legacy` crossystem flag. See [galliumos.org/fixflags](https://galliumos.org/fixflags)

- Disable the hardware write protection.
  To find the location of the hardware write-protect screw/switch/jumper and how to disable it, visit the ArchWiki page for your [ChromeOS device](Chrome_OS_devices.md#chrome-os-devices-1). If there is no information about your device on the ArchWiki then turn to [Developer Information for ChromeOS Devices](https://www.chromium.org/chromium-os/developer-information-for-chrome-os-devices) and [coreboot's Chromebooks page](https://web.archive.org/web/20190203184547/https://www.coreboot.org/Chromebooks).

  More information about the firmware protection available in [Chrome OS devices/Custom firmware#Firmware write protection](Chrome_OS_devices/Custom_firmware.md#firmware-write-protection).

- Switch to the [superuser shell](Chrome_OS_devices.md#accessing-the-superuser-shell).
- Disable the software write protection.

```
# flashrom --wp-disable
```

- Check that write protection is disabled.

```
# flashrom --wp-status
```

- Run `set_gbb_flags.sh` with no parameters.

```
# /usr/share/vboot/bin/set_gbb_flags.sh
```

- This will list all of the available flags. The ones of interest to us are:

```
GBB_FLAG_DEV_SCREEN_SHORT_DELAY 0x00000001
GBB_FLAG_FORCE_DEV_SWITCH_ON 0x00000008
GBB_FLAG_FORCE_DEV_BOOT_LEGACY 0x00000080
GBB_FLAG_DEFAULT_DEV_BOOT_LEGACY 0x00000400
```

- So, to set SeaBIOS as default, with a 1s timeout, prevent accidentally exiting Developer Mode via spacebar, and ensure Legacy Boot Mode remains enabled in the event of battery drain/disconnect, we set the flags as such:

```
# /usr/share/vboot/bin/set_gbb_flags.sh 0x489
```

- Enable back the software write protection.

```
# flashrom --wp-enable
```

> **Note:** All of these steps are automated by MrChromebox's Firmware Utility Script, so if using that to install/update your RW_LEGACY firmware, easiest to just set the flags via the script as well.

Your ChromeOS device now will boot to SeaBIOS by default, you can continue to [Installing Arch Linux](Chrome_OS_devices.md#installing-arch-linux), if your device is booting correctly then you can optionally re-enable the hardware write protection.

### Flashing a custom firmware

> **Note:** The following steps explain how to flash a custom firmware from ChromeOS, for information on how to flash a custom firmware from Arch Linux visit the [Chrome OS devices/Custom firmware](Chrome_OS_devices/Custom_firmware.md) page

- Disable the hardware write protection.
  You will need to disable hardware write-protect either using a switch, jumper or screw, or by disconnecting the battery. To find out how to disable it visit the ArchWiki page for your [ChromeOS device](Chrome_OS_devices.md#chrome-os-devices-1). If there is no information about your device on the ArchWiki then turn to [Developer Information for ChromeOS Devices](https://www.chromium.org/chromium-os/developer-information-for-chrome-os-devices) and [coreboot's Chromebooks page](https://web.archive.org/web/20190203184547/https://www.coreboot.org/Chromebooks).

  More information about the firmware protection available in [Chrome OS devices/Custom firmware#Firmware write protection](Chrome_OS_devices/Custom_firmware.md#firmware-write-protection).

- Enter the command to run either MrChromebox's or John Lewis's firmware script.

  > **Note:** The reason for not posting here is to force you to visit the site and read the instructions before proceeding.
- After the exiting the script, be sure to copy the backed up firmware to an external storage before rebooting the system (if the script does not provide that option for you).

You should now have a custom firmware installed on your device, cross your fingers and reboot.

After flashing the firmware you can continue to [#Installing Arch Linux](Chrome_OS_devices.md#installing-arch-linux).

### Installing Arch Linux

#### Preparing the installation media

Create an [Arch Linux Installer USB drive](USB_flash_installation_medium.md).

#### Booting the installation media

- Plug the USB drive to the ChromeOS device and start SeaBIOS with `Ctrl+l` at the white boot splash screen (if SeaBIOS is not set as default).
- Press `Esc` to get a boot menu and select the number corresponding to your USB drive.

The Arch Linux installer boot menu should appear and the [installation](https://wiki.archlinux.org/title/Installation_guide) process can proceed as normal.

> **Note:** For now choose [GRUB](GRUB.md) as your boot loader: you can choose MBR or GPT: see [Partitioning](Partitioning.md). If you choose GPT then do not forget to add a [BIOS Boot Partition](GRUB/bios-systems.md#guid-partition-table-gpt-specific-instructions). Also see [Known Issues](Chrome_OS_devices.md#syslinux).

After finishing installing Arch Linux continue by following the [Post Installation Configuration](Chrome_OS_devices.md#post-installation-configuration).

## Post installation configuration

### Patched kernels

> **Note:** You can most likely ignore this section unless your device requires patched kernel support.

It is recommended to use the official [linux](https://archlinux.org/packages/?name=linux) package for most Chrome OS devices with the exception being newer devices which might need patched kernel support.

If your devices requires a patched kernel, it is advised to review the list of patches and decide if the patch list is getting decidedly small enough that you no longer require a patched kernel and instead you can use the official [linux](https://archlinux.org/packages/?name=linux) package instead.

See [kernels](Kernel.md) for more information.

### Video driver

See [Intel graphics](Intel_graphics.md).

### Touchpad and touchscreen

See [Touchpad Synaptics](Touchpad_Synaptics.md), [libinput](Libinput.md), and [Touchscreen](Touchscreen.md).

#### Touchpad and touchscreen kernel modules

Since kernel 3.17 all the related patches merged into the upstream sources, meaning the [linux](https://archlinux.org/packages/?name=linux) package in core supports these devices.

##### What to do if your touchpad or touchscreen is not supported?

- Do not worry as the developers should be able to add it by request as the Chromium OS sources includes the related changes.
- You can also try to find the related commits by yourself and create a proper patch, some hints:
  - Dig into your Chrome OS system, look at the obvious suspects like boot log, `/proc/bus/input/devices` and `/sys/devices`.
  - The Linux kernel sources for Chromium OS are at [\[6\]](https://chromium.googlesource.com/chromiumos/third_party/kernel).
  - Each kernel source for the latest Chromium OS release has its own branch, name convention: `release-R*-*-chromeos-KERNELVER`, where `R*-*` is the Chromium OS release and `KERNELVER` is the kernel version.
  - Review the git log of `drivers/platform`, `drivers/i2c/busses` and `drivers/input/touchscreen`.

#### Touchpad configuration

There are few options how to set the touchpad:

- Visit the ArchWiki page for your Chromebook model (see [Chrome OS devices/Chromebook](Chrome_OS_devices/Chromebook.md)) for touchpad xorg.conf.d file.
- Use a [touchpad configuration tool](Touchpad_Synaptics.md#configuration-on-the-fly).

#### Chromium OS input drivers

> **This article or section is out of date.** **Reason:** `xf86-input-cmt` development is not active and it is probably not needed anymore in any case since [libinput](Libinput.md)'s compatibility with Chrome OS devices's touchpads is fairly good. (Discuss in [Talk:Chrome OS devices](https://wiki.archlinux.org/title/Talk:Chrome_OS_devices))

[xf86-input-cmt](https://aur.archlinux.org/packages/xf86-input-cmt/) (AUR) offers a port of the Chromium OS input driver: [xf86-input-cmt](https://github.com/hugegreenbug/xf86-input-cmt) as an alternative for the [Synaptics input driver](Touchpad_Synaptics.md). It provides tweaked configuration files for most devices, and provides functionality that the [Synaptics input driver](Touchpad_Synaptics.md) does not such as palm rejection. Additionally, it enables functionality not enabled by default in the Chromium OS input driver such as tap-to-drag.

Please note, the input driver does not work under [some circumstances](https://github.com/hugegreenbug/xf86-input-cmt/issues/5) where you have insufficient permissions to access `/dev/input/event` This will affect you if you use [startx](Xinit.md) to load a DE/WM session. If this is the case or if the driver does not load for any other cases, you should run:

```
# usermod -a -G input $USER
```

Where $USER is the current user wanting to use the input driver.

It should also be noted that some users have reported the driver does not work in [GDM](GDM.md) but works normally after log in. If you are affected by this, you should run:

```
# usermod -a -G input gdm
```

After reboot, you should be able to use the touchpad normally.

### Fixing suspend

> **Note:** Lid suspend might not work directly after boot, you might need to wait a little.

The following are instructions to fix the suspend functionality. Users of a pre-installed SeaBIOS or John Lewis' pre-built SeaBIOS you will need this fix. This procedure is not needed with Matt DeVillier's custom firmware since problematic ACPI wake devices (such as `TPAD`) are firmware-disabled.

There have been a few alternatives discussed and those may work better for some. [\[7\]](https://bbs.archlinux.org/viewtopic.php?pid=1364376#p1364376) [\[8\]](https://bbs.archlinux.org/viewtopic.php?pid=1364521#p1364521)

To fix suspend, the general idea is to disable the EHCI_PCI module, which interferes with the suspend cycle. There are multiple ways to achieve this.

#### With kernel parameters

Add the following to your GRUB configuration:-

`/etc/default/grub`
```
GRUB_CMDLINE_LINUX_DEFAULT="modprobe.blacklist=ehci_pci"
```

Then [rebuild your grub config](GRUB/configuration.md#generate-the-main-configuration-file). After rebuilding your GRUB config, reboot your computer.

User reports needing to blacklist `atmel_mxt_ts` and `cros_ec_typec` instead of the above module to get suspend & resume working on an 11th gen Acer Chromebook CX5500 running Arch Linux via SeaBIOS.

#### With systemd

Sometimes the synaptics touchpad, and various other parts of the laptop are used as wakeup devices causing certain movements of the laptop during suspend to end suspend. In order to disable all wakeup devices except for the laptop lid sensor, create the following `suspend-device-fix.sh` file.

`/usr/local/sbin/suspend-device-fix.sh`
```
#!/bin/bash

awk '{if ($1 != "LID0" && $3 == "*enabled") print $1}' < /proc/acpi/wakeup | while read NAME
do echo "$NAME" > /proc/acpi/wakeup
done

exit 0
```

Now make the file [executable](Help/Reading.md#make-executable)

Create a systemd service to execute the script on every boot.

`/etc/systemd/system/suspend-fix.service`
```
[Unit]
Description=Suspend Fix

[Service]
Type=simple
ExecStart=/usr/local/sbin/suspend-device-fix.sh

[Install]
WantedBy=multi-user.target
```

First [start](Help/Reading.md#control-of-systemd-units) `suspend-fix.service`. If it properly starts, then [enable](Help/Reading.md#control-of-systemd-units) it to be started on bootup.

> **The factual accuracy of this article or section is disputed.** **Reason:** Why do we need to use `rc.d` in a section about a systemd service ?! (Discuss in [Talk:Chrome OS devices](https://wiki.archlinux.org/title/Talk:Chrome_OS_devices))

Add the following line at the end of `/etc/rc.d/rc.local` (if it does not exist, just create it) to prevent bad handling of EHCI USB:

`/etc/rc.d/rc.local`
```
echo 1 > /sys/devices/pci0000\:00/0000\:00\:1d.0/remove
```

Then, create the following `cros-sound-suspend.sh` file. Only the Ath9k binding/unbinding lines are listed below; see the alternatives linked above for additional sound suspend handling if you experience issues.

`/usr/lib/systemd/system-sleep/cros-sound-suspend.sh`
```
#!/bin/bash

case $1/$2 in
  pre/*)
    # Unbind ath9k for preventing error and full sleep mode (wakeup by LID after hibernating)
    echo -n "0000:01:00.0" | tee /sys/bus/pci/drivers/ath9k/unbind
    # Unbind snd_hda_intel for sound
    echo -n "0000:00:1b.0" | tee /sys/bus/pci/drivers/snd_hda_intel/unbind
    echo -n "0000:00:03.0" | tee /sys/bus/pci/drivers/snd_hda_intel/unbind
    ;;
  post/*)
    # Bind ath9k for preventing error and and full sleep mode (wakeup by LID after hibernating)
    echo -n "0000:01:00.0" | tee /sys/bus/pci/drivers/ath9k/bind
    # bind snd_hda_intel for sound
    echo -n "0000:00:1b.0" | tee /sys/bus/pci/drivers/snd_hda_intel/bind
    echo -n "0000:00:03.0" | tee /sys/bus/pci/drivers/snd_hda_intel/bind
    ;;
esac
```

Make sure to make the script [executable](Help/Reading.md#make-executable).

Then [rebuild your grub config](GRUB/configuration.md#generate-the-main-configuration-file).

### Fixing audio

#### Apollolake based models

A potential solution for solving audio issues on Apollolake based models is using the [SOF DSP driver](https://thesofproject.github.io/latest/architectures/host/linux_driver/architecture/sof_driver_arch.html) and redefining the topology used in the audio processing pipeline by the firmware.

This will most likely solve issues relating to no audio devices being found or errors relating to topology in the kernel buffer.

The topology was created by a Sound Open Firmware maintainer and tested by MrChromebox (see [Github discussion](https://github.com/thesofproject/sof/issues/5361#issuecomment-1048040003)). As stated by MrChromebox, this may introduce audio scaling issues (E.g. audio output range is 0-10 instead of 0-100) and incorrect audio output device types (E.g. headphones instead of speaker).

> **This article or section is out of date.** **Reason:** `sof-apl-da7219.tplg` is currently provided by the [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) package, so this is probably no longer necessary. (Discuss in [Talk:Chrome OS devices](https://wiki.archlinux.org/title/Talk:Chrome_OS_devices))

- Install [sof-firmware](https://archlinux.org/packages/?name=sof-firmware).
- Download and uncompress [sof-apl-da7219.tplg.gz](https://mrchromebox.tech/files/misc/sof-apl-da7219.tplg.gz).
- Copy the `.tplg` topology file to `/lib/firmware/intel/sof-tplg`.
- Manually select the SOF DSP driver and specify an alternate path for the SOF firmware by editing two kernel module settings using either [modprobe](Kernel_module.md#using-modprobed) or another method (E.g. boot loader kernel parameters).

`/etc/modprobe.d/inteldspcfg.conf`
```
options snd-intel-dspcfg dsp_driver=3
options snd-sof-pci fw_path="intel/sof"
```

#### Baytrail based models

Audio on most Baytrail models should work on [linux](https://archlinux.org/packages/?name=linux) since fix merged into 4.19.7 [\[9\]](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/commit/?h=v4.19.7&id=f35f68c68ce48a8b70a4c3674663513825b7a1bc), to fix regression in 4.18.15, see bug report [\[10\]](https://lore.kernel.org/lkml/20181030143836.feo7zcxiestylxoo@picard/).

It is likely that you will also need to use `alsamixer` from [alsa-utils](https://archlinux.org/packages/?name=alsa-utils) to turn on "Left Speaker Mixer Left DAC" and "Right Speaker Mixer Right DAC". For more information, see [FS#48936](https://bugs.archlinux.org/task/48936).

> **This article or section is out of date.** **Reason:** Both `sof-cht-max98090.tplg` and `sof-byt-max98090.tplg` are currently provided by the [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) package, so creating a symbolic link is probably no longer necessary. (Discuss in [Talk:Chrome OS devices](https://wiki.archlinux.org/title/Talk:Chrome_OS_devices))

If you use max98090, you may also need to install [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) and symbolically link `/usr/lib/firmware/sof-cht-max98090.tplg` to `/usr/lib/firmware/sof-byt-max98090.tplg`.

#### Haswell based models

One or more of followings might help solving audio related issues, setting `snd_hda_intel` module index reported the most useful. It is highly possible that you will not need to make any change.

- Create `/etc/modprobe.d/alsa.conf`, the option `index` will make sure the analog output is the default (and not HDMI), the option `model` will notify the driver our board model which will make the built-in microphone usable (you can try instead `model=alc283-sense-combo` or `model=,alc283-dac-wcaps`).

`/etc/modprobe.d/alsa.conf`
```
options snd_hda_intel index=1 model=,alc283-chrome
```

- Use the `~/.asoundrc` file from [\[11\]](https://gist.githubusercontent.com/dhead666/52d6d7d97eff76935713/raw/5b32ee11a2ebbe7a3ee0f928e49b980361a57548/.asoundrc).

- If having problems with headphones (perhaps no audio playing), try `alsactl restore` (requires [alsa-utils](https://archlinux.org/packages/?name=alsa-utils)) in terminal. Now, ALSA should automatically switch between channels when using headphones/speakers.

### Hotkeys

[The Chromebook function keys](https://support.google.com/chromebook/answer/1047364?hl=en) recognized as standard `F1`–`F10` by the [kernel](Kernel.md), it is preferable to map them accordingly to their appearance. It would also be nice to get the keys `Delete`, `Home`, `End`, `PgUp`, `PgDown` which in Chrome OS mapped to `Alt+`: `BackSpace`, `Right`, `Left`, `Up`, `Down`.

#### Using xkeyboard

[xkeyboard-config](https://archlinux.org/packages/?name=xkeyboard-config) 2.16-1 added a `chromebook` model that enables the Chrome OS style functions for the function keys. You can, for example, set this using `localectl set-x11-keymap us chromebook`. See the `chromebook` definition in `/usr/share/X11/xkb/symbols/inet` for the full mappings.

#### Using keyd

[keyd](https://github.com/rvaiya/keyd) ([keyd](https://archlinux.org/packages/?name=keyd)) is a powerful low-level tool that intercepts evdev events and allows to remap them in a flexible way (e.g. using arbitrary key combinations or allowing different behaviors on key tap or hold). Unlike other tools the chosen keys are sent using an emulated evdev device, so it works transparently on shell, X11, or Wayland.

The main configuration file is stored on `/etc/keyd/default.conf`. To remap the upper row to send function key events if pressed by itself, and `F1-F10` when pressed together with the Meta key the following configuration may be used:

`/etc/keyd/default.conf`
```
[ids]
*

[main]
f1 = back
f2 = forward
f3 = f5
f4 = f11
f5 = M-f8
f6 = brightnessdown
f7 = brightnessup
f8 = mute
f9 = volumedown
f10= volumeup

[meta]
f1 = f1
f2 = f2
f3 = f3
f4 = f4
f5 = f5
f6 = f6
f7 = f7
f8 = f8
f9 = f9
f10= f10

left  = home
right = end
up    = pageup
down  = pagedown

backspace = delete

[shift]
meta = capslock
```

The last rows allows to remap `Meta+<arrow>` to `Home`, `End`, `PgUp`, `PgDown`, `Meta+Backspace` to `Delete`, and `Shift+Meta` to `Capslock`.

To invert the upper row behavior (i.e. `F1-F10` by default, multimedia keys if pressed together with `Meta`) it is sufficient to move the contenents of the two stanzas:

`/etc/keyd/default.conf`
```
[ids]
*

[meta]
f1 = back
f2 = forward
f3 = f5
f4 = f11
f5 = M-f8
f6 = brightnessdown
f7 = brightnessup
f8 = mute
f9 = volumedown
f10= volumeup

left  = home
right = end
up    = pageup
down  = pagedown

backspace = delete

[shift]
meta = capslock
```

It is also possible to use other keys instead of `Meta`, all is needed is to change the name of the stanza to the desired key (e.g. `control`, `alt`, or `shift` instead of `meta`).

#### Using Sxhkd

One way to set the hotkeys would be by using the [Sxhkd](Sxhkd.md) daemon. Besides [sxhkd](https://archlinux.org/packages/?name=sxhkd), this also requires [amixer(1)](https://man.archlinux.org/man/amixer.1), [xorg-xbacklight](https://archlinux.org/packages/?name=xorg-xbacklight), and [xautomation](https://archlinux.org/packages/?name=xautomation).

See [\[12\]](https://gist.github.com/dhead666/191722ec04842d8d330b) for an example configuration in `~/.config/sxhkd/sxhkdrc`.

#### Using Xbindkeys

Another way to configure hotkeys would be by using [Xbindkeys](Xbindkeys.md). Besides [xbindkeys](https://archlinux.org/packages/?name=xbindkeys) this also requires [amixer(1)](https://man.archlinux.org/man/amixer.1), [xorg-xbacklight](https://archlinux.org/packages/?name=xorg-xbacklight) and [xvkbd](https://aur.archlinux.org/packages/xvkbd/) (AUR).

- See [\[13\]](https://gist.github.com/dhead666/08562a9a760b18b6e758) for an example configuration in `~/.xbindkeysrc`.
- See [vilefridge's xbindkeys configuration](https://bbs.archlinux.org/viewtopic.php?id=173418&p=3) for another example.

##### Alternate xbindkeys configuration

[Volchange](https://gist.github.com/erus/1a83f18426ec4695f2e2d22506744295) (originated in the defunct Debian User Forums) can manipulate the volume with [PulseAudio](PulseAudio.md) instead of using [amixer(1)](https://man.archlinux.org/man/amixer.1). This requires [xorg-xbacklight](https://archlinux.org/packages/?name=xorg-xbacklight) and [xvkbd](https://aur.archlinux.org/packages/xvkbd/) (AUR).

- Download the [raw script](https://gist.githubusercontent.com/erus/1a83f18426ec4695f2e2d22506744295/raw/2811a95f706b26c6602256ef64fbd76f41c30a97/volchange.sh) of the gist.
- Make it [executable](Help/Reading.md#make-executable).

See [\[14\]](https://gist.github.com/dhead666/4e23b506441ad424e26e) for a matching `~/.xbindkeysrc`.

#### Mapping in GNOME with gsettings set

Some of the function keys can be mapped in Gnome with the advantage of HUD notifications on changes (like volume and brightness changes) which can supplement one of the mapping methods mentioned above. This [linked example](https://gist.github.com/dhead666/0b9c1cc9def939705594) maps the brightness and volume actions. Notice that [xdotool](https://archlinux.org/packages/?name=xdotool) is required.

### Power key and lid switch handling

#### Ignore using logind

Out of the box, `systemd-logind` will catch power key and lid switch events and handle them: it will shut down the Chromebook on a power key press, and a suspend on a lid close. However, this policy might be a bit harsh given that the power key is an ordinary key at the top right of the keyboard that might be pressed accidentally.

To configure logind to ignore power key presses and lid switches, add the lines to `logind.conf` below.

`/etc/systemd/logind.conf`
```
HandlePowerKey=ignore
HandleLidSwitch=ignore
```

Then [restart](Help/Reading.md#control-of-systemd-units) logind for the changes to take effect.

Power key and lid switch events will still be logged to journald by logind. See [Power management#ACPI events](Power_management.md#acpi-events).

#### Ignore by Gnome

[Install](Help/Reading.md#installation-of-packages) [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks), open the Tweak Tool and under Power change the Power Button Action.

## Known issues

### Syslinux

Follow Syslinux installation instructions carefully. Try manual installation to see where the problem comes from. If you see [Missing Operation System](Syslinux.md#missing-operating-system) then it may be because you need to use correct boot loader binary. If syslinux does not work try another [boot loader](Arch_boot_process.md#boot-loader) such as [GRUB](GRUB.md).

## See also

- [Chrultrabook](https://docs.chrultrabook.com/) Community driven site with up to date documentation for converting a Chromebook into an Ultrabook.
- [Developer Information for Chrome OS Devices at the Chromium Projects site](https://www.chromium.org/chromium-os/developer-information-for-chrome-os-devices)
- [BBS topic about the Acer C720](https://bbs.archlinux.org/viewtopic.php?id=173418) which include generic information on Haswell Based Chromebooks.
- Re-partitioning in Chrome OS [\[15\]](https://chromeos-cr48.blogspot.co.uk/2012/04/chrubuntu-1204-now-with-double-bits.html), [\[16\]](https://web.archive.org/web/20151230152834/http://cr-48-ubuntu.googlecode.com/files/install-ubuntu-1204-7.sh)
