---
title: "Lenovo ThinkPad T14s (AMD) Gen 1"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_T14s_(AMD)_Gen_1"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 885568
updated: "2026-09-12"
---

# Lenovo ThinkPad T14s (AMD) Gen 1

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wi-Fi |  | Yes |
| Audio |  | Yes |
| TrackPoint |  | Yes |
| Touchpad |  | Yes |
| Webcam | `13d3:5405` | Yes |
| Fingerprint reader | `06cb:00bd` | Yes |
| Mobile broadband |  | Untested |
| Bluetooth | `8087:0029` | Yes |
| Smartcard reader | `058f:9540` | Yes |

This article covers the installation and configuration of Arch Linux on a Lenovo Thinkpad T14s (AMD) Gen 1 laptop.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Firmware

Updating the firmware using the [fwupd](Fwupd.md) utility works as long as all the relevant options are enabled in the BIOS (Enable Windows Update UEFI Update). A BIOS update Bootable CD ISO that is OS agnostic may be downloaded from <https://pcsupport.lenovo.com/>.

The UEFI BIOS can also be updated without using *fwupd*; see [Flashing BIOS from Linux#Bootable optical disk emulation](Flashing_BIOS_from_Linux.md#bootable-optical-disk-emulation) for more information (and heed the warning at the top of the article). A charged battery and AC power are required for a successful update. Avoid having any addons/docks plugged in when performing the BIOS update.

### Secure boot

> **Warning:** As of August 2021 deleting [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) keys and installing your own keys (for example by using [KeyTool](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#using-keytool)) will brick the device.

This is a problem that is similar to one which [has been reported on some other Lenovo laptops](https://forums.lenovo.com/t5/ThinkPad-X-Series-Laptops/BIOS-BUG-X1C7-quot-Configuration-changed-restart-system-quot-loop-after-enrolled-my-own-secureboot-key/m-p/4607484) and is likely due to a faulty firmware. If the device is stuck in a boot loop after replacing the Secure Boot keys, the only way to repair it is by replacing the mainboard of the device. Hopefully, the issue will get fixed with a firmware update in the future.

## Fingerprint sensor

The fingerprint sensor works: use [fwupd](Fwupd.md) to install the latest firmware for "Synaptics Prometheus Fingerprint Reader".

[fprint](Fprint.md) has more details on how to setup the fingerprint, for [PAM](PAM.md)-based authentication for example.

If the fingerprint reader is not detected by [fwupd](Fwupd.md) but is detected by `lsusb` you will need to reset the fingerprint reader in the UEFI.

## Backlight

> **Note:** If `quiet` kernel option is set you may have to add `fbcon=nodefer` or systemd-backlight will fail on boot

Backlight works correctly by manipulating the values, between 0-255, inside `/sys/class/backlight/amdgpu_bl0/brightness` or using a backlight managing utility.

## Smartcard reader

Seems to work and read cards. Following instructions from [smartcards](Smartcards.md).

## Power management

### Enabling S3 sleep

For Suspend to work as expected, in the UEFI setup, under *Config > Power* set the option *Sleep State* to *Linux*.

Reboot and verify whether deep sleep is available, as explained in [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method).

## Mobile broadband

The only supported WWAN card is the Fibocom L850-GL. All the existing workarounds to use a different card involve flashing a Sierra Wireless (Qualcomm) WWAN to escape the BIOS whitelist by enumerating slowly. This however does not work in the T14s, the card is entirely disabled and not even visible in *lsusb*. It is possible that the USB lanes are disabled on the M.2 port.

The L850-GL itself works: the mainline `iosm` driver has supported it since Linux 5.18, and ModemManager speaks its native RPC protocol since the 1.25 development cycle, so no out-of-tree driver is needed. The card does require an FCC unlock, PCI runtime power management crashes its firmware, and it does not survive suspend unless an ACPI reset is triggered on resume — see [Intel XMM 7360#Native ModemManager support](Intel_XMM_7360.md#native-modemmanager-support), where the reset method of this machine (`\_SB.PCI0.GPP5.L850._RST`) is used as the example.

## Wireless

See [Lenovo ThinkPad T14 (AMD) Gen 1#Wireless](Lenovo_ThinkPad_T14_(AMD)_Gen_1.md#wireless)

## Microphone

The microphone may not be operational. A possible fix is to [blacklist](Kernel_module.md#blacklisting) the `snd_pci_acp3x` module (to allow newer kernels to use `snd_rn_pci_acp3x`?)

## Webcam

The webcam needs the [upd72020x-fw](https://aur.archlinux.org/packages/upd72020x-fw/) (AUR) USB 3.0 chipset firmware.

## Install videos

- [T14s Arch video playlist](https://www.youtube.com/playlist?list=PLiKgVPlhUNuy_AnTdTxCVGsMgidyGuCcQ)
