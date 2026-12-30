---
title: "Microsoft Surface Book 2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Microsoft_Surface_Book_2"
license: "GFDL-1.3-or-later"
categories: ["Microsoft", "Tablet PCs"]
revision: 868387
updated: "2026-03-08"
---

# Microsoft Surface Book 2

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:5917` | Yes |
| GPU (NVIDIA) | `10de:1c8d` | Yes |
| Wi-Fi | `11ab:2b38` | Yes |
| Audio | `8086:9d71` | Yes |
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| Camera |  | Partial |
| Card reader |  | Yes |
| Bluetooth |  | Yes |

This page contains instructions, tips, pointers, and links for installing and configuring Arch Linux on Microsoft Surface Book 2 devices.

## Installation

The information in [Boot loaders](Arch_boot_process.md#boot-loader) applies here. [refind](https://archlinux.org/packages/?name=refind) and [systemd-boot](Systemd-boot.md) work well.

### UEFI setup and disabling Secure Boot

Disabling [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) is not necessary, but makes things easier.

Follow [the manufacturer's directions](https://support.microsoft.com/en-us/help/4023531) for accessing UEFI setup:

1. Shut down your Surface and wait about 10 seconds to be sure it is off.
2. Press and hold the volume-up button on your Surface, and, at the same time, press and release the power button.
3. When you see the Surface logo, release the volume-up button. The UEFI menu will appear within a few seconds.

### Boot from USB

Booting from USB is possible by reordering boot devices in the UEFI setup or by holding the volume down button while booting.

The "Enable Boot from USB devices" UEFI option needs to be enabled in order to boot to the installer.

## Graphics

### Drivers

The standard [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) driver works with the Surface Book devices.

The NVIDIA 1050 and 1060 cards in the Surface Book 2 Performance Base are recognized by the kernel and supported by [nvidia-580xx-dkms](https://aur.archlinux.org/packages/nvidia-580xx-dkms/) (AUR).

Without the kernel ([linux-surface](https://github.com/qzed/linux-surface)), there **was** a bug which causes it to be effectively useless because when a load is put on the NVIDIA graphics hardware, it immediately and severely throttles down to around 139MHz. The reason, as reported by *nvidia-smi*, is software thermal throttling. The cause is that, apparently, the fan cannot be controlled automatically, nor through *nvidia-smi* or *nvidia-settings*, even when the `Coolbits` option is set to 8.

### Console fonts

Because of the screen's resolution, the console font is barely readable - refer to [Linux console#Fonts](Linux_console.md#fonts) on how to change them.

Using [terminus-font](https://archlinux.org/packages/?name=terminus-font) with 32pt looks good on Surface Book 2 on the vconsole (add `FONT=ter-m32n` to `/etc/vconsole.conf` after installing).

## Touchscreen

Only works in a Window Manager or Desktop Environment that has full support for it. It is recognized as a mouse click otherwise.

## Audio

Surface Book 2 devices exhibit a hissing noise at times. See [Advanced Linux Sound Architecture#Disabling auto mute on startup](Advanced_Linux_Sound_Architecture.md#disabling-auto-mute-on-startup) for the fix.

Built-in speaker quality can be improved with the HDAJackRetask utility available in the [alsa-tools](https://archlinux.org/packages/?name=alsa-tools) package. In HDAJackRetask, override the 0x14 pin to 'Internal speaker (LFE)' and the 0x1e pin to 'Internal Speaker', then select 'Apply now' to test your settings.

## Wi-Fi

Requires the installation of the [linux-firmware-marvell](https://archlinux.org/packages/?name=linux-firmware-marvell) package for the wireless network interface to be recognized by the kernel.

Since September 2018, Surface Book 2 Wi-Fi may power off during use. When this happens, it is not visible with *lspci* and rebooting is a way to get it back on. However, this behavior can be prevented (temporarily) by installing [iw](https://archlinux.org/packages/?name=iw) and running the following command as root:

```
# iw dev wlp1s0 set power_save off
```

To permanently fix the issue with NetworkManager, add this to your [NetworkManager](NetworkManager.md) config. (Such as `/etc/NetworkManager/NetworkManager.conf`)

```
[connection]
wifi.powersave = 2
[device]
wifi.scan-rand-mac-address=false
```

## Keyboard base

Removal is a few seconds slower in Linux than in Windows, may cause touchscreen to stop working until reboot and may cause issues with dedicated graphics (if equipped). Installing [surface-dtx-daemon](https://aur.archlinux.org/packages/surface-dtx-daemon/) (AUR) reduces this time significantly.

## Camera

Front and rear cameras both function, but should be considered experimental at this time.

Install [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) and [libcamera](https://archlinux.org/packages/?name=libcamera) to use the cameras in applications that support libcamera. The qcam utility available in [libcamera-tools](https://archlinux.org/packages/?name=libcamera-tools) can be used to easily test camera functionality.

Both cameras work in [firefox](https://archlinux.org/packages/?name=firefox) after installing [pipewire-libcamera](https://archlinux.org/packages/?name=pipewire-libcamera) and enabling media.webrtc.camera.allow-pipewire in the browser.

## Accelerometer

Install the [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) package and [enable](Help/Reading.md#control-of-systemd-units) `iio-sensor-proxy.service`.

To check that that iio-sensor-proxy is working, run

```
$ monitor-sensor --accel
```

then rotate your device. The rotation should appear in your terminal window.

Compatible desktop environments, such as [KDE](KDE.md) Plasma, can automatically rotate the display once the service is enabled and the display rotation is enabled through the desktop environment's settings.
