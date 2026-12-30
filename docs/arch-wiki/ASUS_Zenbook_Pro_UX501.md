---
title: "ASUS Zenbook Pro UX501"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_Zenbook_Pro_UX501"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 830915
updated: "2025-04-05"
---

# ASUS Zenbook Pro UX501

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:191b` | Yes |
| GPU (NVIDIA) | `10de:139b` | Untested |
| Wi-Fi | `10ec:818b` | Untested |
| Audio | `8086:a170` | Yes |
| Bluetooth | `0bda:8763` | Untested |
| Card reader | `1aea:6621` | Untested |
| Webcam | `0bda:57f6` | Untested |
| Touchpad |  | Yes |

This page contains instructions, tips, pointers, and links for installing and configuring Arch Linux on the ASUS Zenbook Pro UX501.

For general instructions see [Laptop](Laptop.md) and comparable models from the summary page [Laptop/ASUS](Laptop/ASUS.md) and [Category:ASUS](Category/ASUS.md).

## Kernel options

To prevent random lock ups just before or as X loads, add the following option to your boot loader config:

```
i915.enable_execlists=0
```

To get brightness media keys and brightness adjustment working, add the following:

```
acpi_osi= acpi_backlight=native
```

To allow X to start without locking up when the GPU is powered down via [bbswitch](Bumblebee.md#power-management), replace the `acpi_osi=` above with:

```
acpi_osi=! acpi_osi="Windows 2009"
```

## Microcode

Be sure to load the latest [microcode](Microcode.md) alongside your kernel to prevent random lock ups while using the modesetting driver.

## Module configuration

Before trying out the fixes below make sure you system is [completely up to date](https://wiki.archlinux.org/title/Pacman#Upgrading_packages).

To fix noise headphone noise use `model=dell-headset-multi` as explained in [Advanced Linux Sound Architecture/Troubleshooting#Wrong model autodetection](Advanced_Linux_Sound_Architecture/Troubleshooting.md#wrong-model-autodetection).

Restoring the laptop from suspend will bring the noise back. In order to fix this use <https://github.com/dakatapetrov/zenbook-pro-ux501vw-sound-fix>.

To enable power-saving functionality for the Intel graphics card [create](Help/Reading.md#append-add-create-edit):

`/etc/modprobe.d/i915.conf`
```
options i915 enable_fbc=1 lvds_downclock=1 semaphores=1
```

But be careful with `/etc/modprobe.d/i915.conf`. It may cause screen freezing.

## Fan control

To setup variable fan control, [install](Help/Reading.md#installation-of-packages) the [lm_sensors](https://archlinux.org/packages/?name=lm_sensors) package and load the `coretemp` module at boot:

`/etc/modules-load.d/lm_sensors.conf`
```
coretemp
```

## Virtual terminal fonts

The 4K resolution causes the default virtual terminal font to be extremely small, and the loss of detail caused by the fact that the UX501 uses a false-4K Pentile display instead of a true-4K display can make it even more difficult to read.

See [HiDPI#Linux console (tty)](HiDPI.md#linux-console-tty), a good balance between size and readability is `ter-v28b`.

## Headphones not detected

To attempt to scan for your headphones again run:

```
# alsactl restore
```

## Unable to boot installer (error: out of memory)

To fix this, download and install the latest [BIOS update](https://www.asus.com/us/supportonly/ux501vw/helpdesk_bios/).

## See also

- **[Bumblebee](Bumblebee.md)** - To configure intel/nvidia hybrid graphics
- **[iwlwifi issue](https://bbs.archlinux.org/viewtopic.php?id=213363)** - if you have \[\*\*\* \] A start job is running for wlp3s0 (14 s / 1min 30s).
- **[cheat sheet](https://github.com/nicholasglazer/arch-cheat-sheet)** - Arch guide did with this laptop model
