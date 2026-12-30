---
title: "Lenovo IdeaPad Flex 5 14IAU7"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_IdeaPad_Flex_5_14IAU7"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 882088
updated: "2026-07-22"
---

# Lenovo IdeaPad Flex 5 14IAU7

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Bluetooth | `8087:0026` | Yes |
| Webcam | `04f2:b71f` | Yes |
| Wi-Fi | `8086:51f0` | Yes |
| GPU | `8086:46a8` | Yes |
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| Fingerprint reader | `27c6:55b4` | Yes |
| SD card reader | `1217:8621` | Yes |
| Audio | `8086:51c8` | Yes |
| Accelerometer |  | Yes |
| TPM |  | Yes |

The [Lenovo IdeaPad Flex 5 14IAU7](https://psref.lenovo.com/syspool/Sys/PDF/IdeaPad/IdeaPad_Flex_5_14IAU7/IdeaPad_Flex_5_14IAU7_Spec.pdf) is a convertible 2-in-1 laptop computer with a 14" touch enabled display, powered by a 12th Gen Intel CPU with integrated graphics.

## Installation

To boot into BIOS: `F2`

To bring up the boot entry selection menu: `F12`

Remember that in order to be able to boot from external USB, the following BIOS settings have to temporarily be adjusted as follows:

- *Security > Device Guard (Disabled)*
- *Security > Natural File Guard (Disabled)*
- *Boot > USB boot (Enabled)*

## Touch screen and pen

The touchscreen and pen are recognized by the [input-wacom](https://github.com/linuxwacom/input-wacom) driver. For setup information look at [Wacom](Graphics_tablet.md). Pens that use the MPP 2.0 (Microsoft Pen Protocol 2.0) are not compatible with this device.

## Firmware

Lenovo provides *.exe* files for updating the BIOS and the Intel ME firmware. There is no way to update these through BIOS itself. These firmware updates are not available through LVFS so updating through fwupd is not an option. The only update that comes through LVFS is the UEFI keys database (for device: UEFI dbx).

As of March 2024 and fwupd version 1.9.15, flashing the BIOS update through Linux is not working. Using `innoextract BIOS.exe` to extract the contents of the BIOS firmware update file and trying to flash the .CAP file with `fwupdtool install-blob BIOS.CAP DEVICE-ID` would be an idea of doing this, but is still failing after rebooting to fwupd for the update process.

The easiest way to update is by booting a Windows OS and running the *.exe* files. For example:

- Dual Boot Windows 10/11, then run the update.
- Have Windows 11 installed in an external SSD or USB-stick and boot from it, then run the update.
- Create your own Windows PE USB-stick (or image and use it for example with [Ventoy](Ventoy.md)), boot it, then run the update.
- Grab a ready Windows PE image (like [Hiren's BootCD](https://www.hirensbootcd.org/download/)) and flash it to a USB-stick (or use it for example with [Ventoy](Ventoy.md)), boot it, then run the update.

Keep in mind that the "Intel Management Engine Interface Driver" needs to be installed before running the Intel ME firmware update, so remember to download it and have it accessible for install to the temporary Windows PE environment, every time you intent to update the Intel ME firmware.

The BIOS update has no driver prerequisites.

## Fingerprint sensor

The fingerprint sensor is currently not supported by the official libfprint driver. However, there is a custom libfprint build that supports it ([libfprint-goodixtls-55x4](https://aur.archlinux.org/packages/libfprint-goodixtls-55x4/) (AUR), [Source code](https://github.com/TheWeirdDev/libfprint). A prerequisite for the custom driver to work is to flash the fingerprint sensor with [goodix-fp-dump](https://github.com/mpi3d/goodix-fp-dump), which is a custom firmware for it.

Remember that, if you dual boot Windows 10 or 11, Windows is going to replace the original firmware of the fingerprint sensor at boot. If you want to disable this behavior, you can go to Device Manager in Windows and disable the fingerprint sensor device. This way, the fingerprint sensor firmware is going to remain untouched by Windows and the sensor is going to continue working on Linux. So, in practice, one has to choose which OS the fingerprint sensor is going to work with.

## Function keys

| Key | Visible?¹ | Marked?² | Effect |
|---|---|---|---|
| `Fn+Esc` | No | Yes | Toggles Fn lock |
| `Fn+F1` | Yes | Yes | `XF86AudioMute` |
| `Fn+F2` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F3` | Yes | Yes | `XF86AudioRaiseVolume` |
| `Fn+F4` | Yes | Yes | `XF86AudioMicMute` |
| `Fn+F5` | Yes | Yes | `XF86MonBrightnessDown` |
| `Fn+F6` | Yes | Yes | `XF86MonBrightnessUp` |
| `Fn+F7` | Yes | Yes | `Super_L`+`p` |
| `Fn+F8` | Yes | Yes | `XF86RFKill` |
| `Fn+F9` | Yes | Yes | `Super_L`+`i` |
| `Fn+F10` | Yes | Yes | `Super_L`+`l` |
| `Fn+F11` | Yes | Yes | `Control_L`+`Alt_L`+`Tab` |
| `Fn+F12` | Yes | Yes | `XF86Calculator` |
| `Fn+Insert` | Yes | Yes | `XF86Favorites` |
| `Fn+PrtSc` | Yes | Yes | `Super_L`+`Shift_L`+`S` |
| `Fn+t` | Yes | No | `Print` |
| `Fn+i` | Yes | No | `Insert` |
| `Fn+p` | Yes | No | `Pause` |
| `Fn+s` | Yes | No | `Print` |
| `Fn+k` | Yes | No | `Scroll_Lock` |
| `Fn+b` | Yes | No | `Pause` |
| `Fn+n` | Yes | No | `XF86RootMenu` |
| `Fn+Space` | No | Yes | Keyboard Backlight Brightness |
| `Fn+Left` | Yes | Yes | `Home` |
| `Fn+Right` | Yes | Yes | `End` |
| `Fn+Up` | Yes | Yes | `Prior` |
| `Fn+Down` | Yes | Yes | `Next` |

1. The key is visible to `xev` and similar tools.
2. The physical key has a symbol on it, which describes its function.

## See also

- [Flashing BIOS from Linux](Flashing_BIOS_from_Linux.md)
- [Windows PE](Windows_PE.md)
