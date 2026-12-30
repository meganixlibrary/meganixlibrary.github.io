---
title: "Microsoft Surface Pro 3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Microsoft_Surface_Pro_3"
license: "GFDL-1.3-or-later"
categories: ["Microsoft", "Tablet PCs"]
revision: 837188
updated: "2025-06-15"
---

# Microsoft Surface Pro 3

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU | `8086:0a16` | Yes |
| Wi-Fi | `11ab:2b38` | Yes |
| Bluetooth | `1286:204b` | Yes |
| Webcam (front) | `045e:07be` | Yes |
| Webcam (rear) | `045e:07bf` | Yes |

> **Warning:** The warranty of the device is only valid if the OEM image of Windows is still present. A dual boot, however, will not invalidate the warranty as explained [here](https://answers.microsoft.com/en-us/surface/forum/surfpro-surfusingpro/would-dual-booting-the-surface-pro-void-its/da549e24-f986-4984-b081-25c029882163).

This page aims to document all relevant information on getting Arch Linux working on the Microsoft Surface Pro 3 tablet.

## Booting into the installer

To boot from USB, you will need to instruct the tablet to boot from USB or SD Card. Also, you may want to avoid disabling [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) as this will cause each boot to display an ugly bright red background intentionally clashing with the "Surface" splash logo.

There are three types of boots in the Surface Pro 3 [explained here](https://www.microsoft.com/surface/en-us/support/storage-files-and-folders/boot-surface-pro-from-usb-recovery-device):

1. Normal mode
   1. Just leave the computer go. You can change it from "Alternate Boot order" in the UEFI Setup
2. Boot into the UEFI Setup
   1. With the device powered off (or rebooting, but better play safe)
   2. Press & hold Volume up
   3. Press power button
   4. Wait until the surface logo appears
   5. Release Volume up
   6. You will be presented with the UEFI Setup Menu
3. Boot into the USB/SD card
   1. Power off the device
   2. Press & hold Volume down
   3. Press power button
   4. Wait until the surface logo appears
   5. Release Volume down

### Disable Secure Boot

> **Note:** This will cause a red background before the logo when booting.

> **Warning:** If your drive is BitLocker encrypted, you might lose access to its data if you disable secure boot, even if you later re-enable it, **unless** you backup your recovery key or suspend the protection before disabling secure boot.

Boot into the UEFI setup, and select *Secure Boot Control > Disable*. Now continue with the installation. See the [Microsoft steps](https://www.microsoft.com/surface/en-sg/support/warranty-service-and-recovery/how-to-use-the-bios-uefi) for more information.

### Boot with Secure Boot

See [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md).

## Installation

> **This article or section is a candidate for merging with [UEFI#Secure Boot](Unified_Extensible_Firmware_Interface.md).** **Notes:** These steps are on how to support Secure Boot for Arch Linux, need to try it in a regular computer. (Discuss in [Talk:Microsoft Surface Pro 3](https://wiki.archlinux.org/title/Talk:Microsoft_Surface_Pro_3))

I have done the installation with systemd's bootctl [Systemd-boot](Systemd-boot.md) (old [Gummiboot](Systemd-boot.md)). After completing the [Installation guide](https://wiki.archlinux.org/title/Installation_guide), you should do two more things. Booting in Secure Boot will not work for the new installation, as the vmlinuz has not been registered within its loader.

The easiest way is to do all the setup is the following, just before rebooting:

1. Exit from the chroot but do not umount anything
2. Move /mnt/boot/EFI/boot/bootx64.efi to /mnt/boot/EFI/boot/loader.efi
3. Copy /boot/EFI/boot/bootx64.efi and HashTool.efi to /mnt/boot/EFI/boot/

(If you are unable to find HashTool in /boot, try in /usr/run)

Here, we have enabled Preloader to boot our gummiboot loader, and if it detects that something has not been signed, it will boot the HashTool.efi to sign the vmlinuz-image binary.

The idea is, we take the systemd [boot loader](Arch_boot_process.md#boot-loader) and make it the one that PreLoader will boot (the one in its same folder, named loader.efi). Then, we copy both the PreLoader (which is the archiso's bootx64.efi) and the HashTool (already with that name).

This way, with Secure Boot enabled, you will be able to boot your kernel whenever you wish to, signed or not, repeating the hash storing procedure on the next boot.

## Extra steps

### Enabling Touchpad

Ref: [GitHub](https://github.com/matthewwardrop/linux-surfacepro3/issues/1) In order to enable full functionality of the touchpad (e.g. two-finger scrolling, right click), you need to [Install](Help/Reading.md#installation-of-packages) the [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) package, have the kernel patch applied as well as add the following to `/etc/X11/xorg.conf.d/10-multitouch.conf`:

```
Section "InputClass"
  Identifier "Default clickpad buttons"
  MatchDriver "synaptics"
  Option "ClickPad" "true"
  Option "SoftButtonAreas" "50% 0 82% 0 0 0 0 0"
  Option "SecondarySoftButtonAreas" "58% 0 0 15% 42% 58% 0 15%"
EndSection
```

### Tuning the Pen

The pen buttons might not work out of the box. [Install](Help/Reading.md#installation-of-packages) the [xf86-input-wacom](https://archlinux.org/packages/?name=xf86-input-wacom) package and comment the `MatchIsTablet` section in `/usr/share/X11/xorg.conf.d/10-evdev.conf`. Furthermore add `1B96:1B05 Pen` in the `MatchProduct` line of N-Trig in `/usr/share/X11/xorg.conf.d/50-wacom.conf`. Note that the purple bluetooth button is recognized but able to be bound to an action. Ref:[Reddit](https://www.reddit.com/r/SurfaceLinux/comments/3mu28a/sp3_pen_tip_button_working/)

### Virtual Keyboard

Depending on the desktop environment you are using, you might want to use different virtual keyboard. [onboard](https://archlinux.org/packages/?name=onboard) provides a reliable and comfortable experience. A guide for optical tweaking is provided [here](https://github.com/Vistaus/surface3-arch-antergoslinux/issues/5). If you are using [GNOME](GNOME.md), these two extension ([1](https://extensions.gnome.org/extension/992/onboard-integration/), [2](https://extensions.gnome.org/extension/993/slide-for-keyboard/)) provide a better integration.

### Booting with Secure Boot Enabled

> **This article or section is a candidate for merging with [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md).** **Notes:** This duplicates parts of the page as some of this is not really specific to the device. (Discuss in [Talk:Microsoft Surface Pro 3](https://wiki.archlinux.org/title/Talk:Microsoft_Surface_Pro_3))

The recommended [boot loader](Arch_boot_process.md#boot-loader) for UEFI with Secure Boot enabled is [systemd-boot](Systemd-boot.md).

To boot with Secure Boot, you will need the following packages: [efibootmgr](https://archlinux.org/packages/?name=efibootmgr) and [efitools](https://archlinux.org/packages/?name=efitools).

See [Surface Pro 3 and Secure Boot post-install](https://bbs.archlinux.org/viewtopic.php?pid=1570523#p1570523) for more information.

- Copy `/boot/EFI/systemd/systemd-bootx64.efi` to `/boot/EFI/systemd/loader.EFI`.
- Copy `/usr/lib/prebootloader/HashTool.efi` and `/usr/lib/prebootloader/PreLoader.efi` to `/boot/EFI/systemd/`.
- Create an NVRAM entry for PreLoader.efi:

```
 efibootmgr -d /dev/sdX -p Y -c -L Preloader -l /EFI/systemd/PreLoader.efi
```

- Verify the entry was made and that it is first in the boot order:

```
efibootmgr
```

- Enroll your kernel in the boot loader: [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md).
- Enroll `HashTool.efi` and `vmlinuz-linux`, and then reboot to system.

You should now be able to boot with Secure Boot enabled.

> **Note:**
> - Since PreLoader.efi is the default boot option per [efibootmgr](https://archlinux.org/packages/?name=efibootmgr), if you change the kernel you will be presented with PreLoader to enroll the new kernel with HashTool again.
> - Ensure that you add the entry in `/boot/loader/entries/` so that you are presented the option to boot with the new kernel.

### Enabling Wi-Fi and Bluetooth

The package [linux-firmware-marvell](https://archlinux.org/packages/?name=linux-firmware-marvell) is required for the Wi-Fi and Bluetooth since the [linux-firmware 20220119 update](https://archlinux.org/news/linux-firmware-202201190c6a7b3-2-requires-kernel-53-and-package-splitting/).

## Accessibility

The appearance of the BIOS is pretty simple and not very colorful, so it might work well with OCR software.

The BIOS can be configured with a keyboard, mouse, or using the touch screen.

## Troubleshooting

### Invalid signature detected check secure boot policy in setup

This happened to me after deleting the Secure Boot database and initializing it with Microsoft & CAs. I also had to do the recovery of the BitLocker partition, but I would follow these steps:

1. After the reset, switch off and try to boot from the SD/USB. If you do not succeed and get the message many times:
   1. Leaving all TPM & Secure Boot enabled and SSD Only alternate system order
   2. Do another database reset
   3. Enroll the Microsoft and CAs again
   4. reboot into SD/USB with volume down
   5. It should work now
2. Follow steps in the Secure Boot installation
3. After the full installation of Arch Linux, when you have it working, do the BitLocker recovery

If after doing these steps does not still work. Flash the Archiso image once more and try again,

### Keyboard Cover not working

This can happen sometimes when you restart. The solution was to shutdown and reboot. (not restart)

### Pen/Touchscreen issues in Xournal

When using the [xf86-input-wacom](https://archlinux.org/packages/?name=xf86-input-wacom) package there is a bug in the last official release of [xournal](https://aur.archlinux.org/packages/xournal/) (AUR) (0.48.2) where it will incorrectly detect the Surface Pen as the touchscreen device. However it has been fixed in the latest Xournal source as per this [bug](https://sourceforge.net/p/xournal/bugs/144/). Installing the AUR package [xournal-git](https://aur.archlinux.org/packages/xournal-git/) (AUR) builds the latest source including this fix. Note that you will need to select 'NTRG0001:01 1B96:1B05' as the touchscreen device (Options > Pen and Touch).
