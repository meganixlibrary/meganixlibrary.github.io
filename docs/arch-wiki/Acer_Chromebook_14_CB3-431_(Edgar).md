---
title: "Acer Chromebook 14 CB3-431 (Edgar)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Acer_Chromebook_14_CB3-431_(Edgar)"
license: "GFDL-1.3-or-later"
categories: ["Acer", "Chrome OS devices"]
revision: 864187
updated: "2026-02-06"
---

# Acer Chromebook 14 CB3-431 (Edgar)

> **Note:** This article assumes the reader is willing to replace ChromeOS with Arch Linux if following the coreboot method. The SeaBios method will preserve ChromeOS.

The following article briefly explains all necessary procedures to install a fully-functional Arch Linux configuration on the Acer Chromebook 14 cb3-431 (Edgar).

## Write Protection

### Option with SeaBios

This laptop does not come preloaded with SeaBios. Attempting to flash it if not already flashed will cause an error message due to it having reached End of Life. If SeaBios is already installed, no additional steps are necessary. Reboot into Developer Mode if not already done and continue with [#Installation](Acer_Chromebook_14_CB3-431_(Edgar).md#installation).

### Option with coreboot

Another option would be by using the third party [coreboot Script](https://mrchromebox.tech/#fwscript) where you need to disable write protection by removing the screws nearby the Wi-Fi chip and battery which are marked with a white arrow first.

## Developer Mode

Prior to the installation, certain actions must be taken to grant bios reading permission on unsigned installation mediums. This includes enabling [Developer Mode](https://www.chromium.org/chromium-os/developer-library/reference/development/developer-information-for-chrome-os-devices/acer-c720-chromebook/#developer-mode), and flashing a custom SeaBios or coreboot.

> **Warning:** Enabling Developer Mode will wipe all of your data.

Enabling Developer Mode:

1. Enter recovery mode by pressing the power button while holding down `Esc+F3` (Refresh).
2. Once greeted in recovery mode (large yellow exclamation mark) press `Ctrl+d`.
3. You will be prompted for confirmation, press enter to confirm developer mode.
4. The device will reset and greet the user with a warning screen on every boot, that can be skipped by pressing `Ctrl+d`.

## Flashing a custom SeaBios

See [Chrome OS devices/Custom firmware#Flashing the custom firmware](Chrome_OS_devices/Custom_firmware.md#flashing-the-custom-firmware).

Select option 1 to Install RW_LEGACY, permitting booting from an external installation media from SeaBios.

Before selecting the reboot option and proceeding to the next part, ensure a [USB flash installation medium](USB_flash_installation_medium.md) is inserted.

## Flashing with the [Coreboot Script](https://mrchromebox.tech/#fwscript)

Download the file with `cd;curl -LO mrchromebox.tech/firmware-util.sh` , view it: `cat firmware-util.sh` , and run the script `sudo install -Dt /usr/local/bin -m 755 firmware-util.sh && sudo firmware-util.sh` to execute the script. Choose the option of

```
Install/Update UEFI (FUll ROM) Firmware  
```

When the installation is finished you can reboot, where you have UEFI with coreboot.

## Installation

### Booting the Installation Media

#### Using SeaBios

During the white "OS verification disabled" screen, toggle `Ctrl+l` to enter SeaBios. Then press the `Esc` key to load the boot menu, and select your external installation media.

Unless the installation media runs on a Linux version 4.8.14 or prior, the internal keyboard, sound, and trackpad will not function during the installation. From this point on, proceed with the official [Arch Linux Installation Guide](https://wiki.archlinux.org/title/Installation_guide).

> **Note:** If SeaBios has immediately attempted to load from the internal disk, or simply ignored the `Esc` key boot menu request, the device has been fully shut down prior to the SeaBios load. SeaBios must be entered on reboot from ChromeOS to enter the Boot Menu

#### Using Coreboot

In default it would boot into UEFI if you have no OS which supports UEFI on the drive which includes ChromeOS. In UEFI you can select the [USB flash installation medium](USB_flash_installation_medium.md).

### Post installation

Unless RW protection has been voided and SeaBios has been set to boot as default, booting into grub is only possible by toggling `Ctrl+l` during the white "OS verification disabled" screen on boot.

## Fixes

### Sound

See [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware).

### Internal Keyboard

The internal keyboard should be fully functional when using the latest kernel, with the exception of the top row hotkeys which are mapped to the function keys by default. See [Chrome OS devices#Hotkeys](Chrome_OS_devices.md#hotkeys) for methods to implement the Chrome OS keyboard hotkeys.

### Trackpad

To fix trackpad pressure sensitivity issues for the [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) driver, add the following configuration file under `/etc/X11/xorg.conf.d/10-synaptics.conf`

`/etc/X11/xorg.conf.d/10-synaptics.conf`
```
Section "InputClass"
	Identifier "touchpad catchall"
	Driver "synaptics"
	MatchIsTouchpad "on"
	MatchDevicePath "/dev/input/event*"
	Option "FingerLow" "1"
	Option "FingerHigh" "5"
EndSection
```

To fix trackpad sensitivity issues when using the [libinput](https://archlinux.org/packages/?name=libinput) driver, add the following local device quirk under `/etc/libinput/local-overrides.quirks`

`/etc/libinput/local-overrides.quirks`
```
[Touchpad pressure override]
MatchUdevType=touchpad
MatchName=*Elan Touchpad
MatchDMIModalias=dmi:*svnGOOGLE:*pnEdgar*
AttrPressureRange=4:3
```

After the XServer has been restarted, the changes will take place.

When using hibernation ([Suspend and hibernate#Hibernation](Power_management/Suspend_and_hibernate.md#hibernation)) an issue may be encountered where the module required for the touchpad `elan_i2c` is not loaded on resuming, meaning that the touchpad will not be operable. A workaround for this is to enable the required module during the [initramfs stage](Arch_boot_process.md#initramfs).

`/etc/mkinitcpio.conf`
```
MODULES=(... elan_i2c ...)
```

After the recreating the initramfs image and rebooting the touchpad should now be working on resuming from hibernation.
