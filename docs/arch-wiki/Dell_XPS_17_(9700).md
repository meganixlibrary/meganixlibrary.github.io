---
title: "Dell XPS 17 (9700)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_17_(9700)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 887939
updated: "2026-10-15"
---

# Dell XPS 17 (9700)

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:9bc4` | Yes |
| GPU (NVIDIA) | `10de:1f95` | Yes |
| Wi-Fi | `8086:06F0` | Yes |
| Bluetooth | `8087:0026` | Partial |
| Audio | `8086:06c8` | Yes |
| Touchpad | `04f3:311c` | Yes |
| Webcam | `0bda:5510` | Yes |
| Infrared emitters |  | Yes |
| Ambient light sensor | Unknown | Yes |
| Fingerprint sensor | `27c6:533c` | Yes |
| SD card reader | `10ec:5260` | Yes |

## Installation

Before installing it is necessary to modify some UEFI Settings. They can be accessed by pressing the `F12` key repeatedly when booting.

- Change the SATA Mode from the default "RAID" to "AHCI". This will allow Linux to detect the NVMe SSD.
- Disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) to allow Linux to boot. This may be re-enabled at a later point. See [Secure Boot#Using a signed boot loader](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#using-a-signed-boot-loader)
- Disable *Early Logo Display* under *Pre-boot Behaviour*. This allows S1 sleep to function, as well as S3 sleep on some models. See [#Power Management](Dell_XPS_17_(9700).md#power-management).

### Dual Boot

Please note that changing from "RAID" to "AHCI" will break the default Windows installation and require a complete reinstall. The reinstall can be done through the Dell recovery in the BIOS.

Once reinstalled, Windows should boot normally in AHCI mode and without error. Then one can proceed with typical dual boot setup.

## Firmware

Dell [provides firmware updates](https://fwupd.org/lvfs/devices/com.dell.uefi7d606caf.firmware) that can be installed automatically using [fwupd](Fwupd.md) (or one of its graphical frontends such as Gnome Software or KDE Discover).

Alternatively, firmware updates can also be installed manually by downloading them from the [support page](https://www.dell.com/support/home/product-support/product/xps-17-9700-laptop/drivers) and placing the *.exe* file on a FAT32 drive or the [EFI system partition](EFI_system_partition.md), then selecting the file in the BIOS update page after pressing `F12` at boot time.

It is possible to install custom [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) root keys in the BIOS and use them for Secure Boot with Linux.

## Power Management

### Sleep

Like many modern laptops, [traditional S1/S3](https://downloads.dell.com/manuals/all-products/esuprt_laptop/esuprt_laptop_xps/xps-17-9700-laptop_administrator-guide_en-us.pdf) states are not supported and have been replaced by "Modern Standby". The ACPI configuration causes the system to suspend to idle by default s2idle which allows the CPU to dynamically enter power saving states. In order for the system to maintain residency in the lower sleep states, the SATA mode [may need to be set to "ACHI"](https://bugzilla.kernel.org/show_bug.cgi?id=211879) instead of the default "RAID". For models configured with a 2060 series NVIDIA GPU, the proprietary [NVIDIA driver](NVIDIA.md) may yield lower power usage in sleep states since power management is not supported for the [nouveau driver](Nouveau.md) as of the time of writing.

If the system seems to have a high power usage when idling, see [Power management/Suspend and hibernate#Changing suspend method](Power_management/Suspend_and_hibernate.md#changing-suspend-method). As of the time of writing, S3 sleep mode does not seem to work for models with NVIDIA GPUs when on battery power. Users of variants with no dedicated GPU report S3 sleep to be working.

### Hibernation

For hibernation to work, you must turn off "SMM Security Mitigation" under Security in the BIOS setup. Otherwise the system may freeze when attempting to hibernate.

## GPU

Using the integrated intel iGPU instead of the dedicated GPU can provide power savings. There are various methods for utilising [NVIDIA Optimus](NVIDIA_Optimus.md), however using [PRIME#PRIME render offload](PRIME.md#prime-render-offload) seems to have the best performance on the 9700.

## Bluetooth

Bluetooth works out of the box, but sometimes tends to get stuck in a turned off mode after boot or after manually turning it off. Sometimes, this can be fixed by a simple [restart](Help/Reading.md#control-of-systemd-units) of `bluetooth.service`, but frequently the only fix is to shut down the laptop and start it again.

## Wi-Fi

### Intel Killer AX1650s (i5 / i7 CPU models)

**\*\*Not sure if this is needed anymore... Test your Wi-Fi thoroughly before modifying this parameter. This may increase stability but reduce speeds.\*\***

Wi-Fi may prompt you repeatedly for the Wi-Fi network password when connecting to a 5Ghz network. This has to do with the poor support of the 11n protocol. You can instruct the iwlwifi driver to not use the 11n protocol with its [module parameters](Kernel_module.md#setting-module-options):

`/etc/modprobe.d/iwlwifi-opt.conf`
```
options iwlwifi 11n_disable=8
```

More information on this problem can be found here: [Network configuration/Wireless#iwlwifi](Network_configuration/Wireless/troubleshooting-drivers-and-firmware.md#iwlwifi) and <https://cachestocaches.com/2016/1/disabling-ubuntus-broken-wi-fi-driver/>

### Qualcomm Killer AX500s DBS (i9 CPU models)

Occasionally after turning Wi-Fi off, attempting to turn it back on will fail and the only fix seems to be a full reboot of the device. Sometimes removing and reinserting the driver kernel module \`ath11k_pci\` also works.

## Fingerprint sensor

The Goodix `27c6:533c` sensor is built into the power button. It is a touch sensor, so touch it without pressing. The [libfprint](https://archlinux.org/packages/?name=libfprint) package in the official repositories does not support this sensor. There are two options: an experimental open-source driver or the proprietary driver from Dell and Goodix.

### Open-source driver (experimental)

[libfprint-goodix53x5-533c-git](https://aur.archlinux.org/packages/libfprint-goodix53x5-533c-git/) (AUR) provides a native, open-source (LGPL) libfprint driver for the Goodix "Milan" 53x5 sensors, including the 533c. It is built from the [goodix-533c-variant-ops](https://github.com/nikicat/goodix53x5-libfprint/tree/goodix-533c-variant-ops) branch, which adds 533c support to [goodix53x5-libfprint](https://github.com/seaweeduk/goodix53x5-libfprint) ([pull request #334](https://github.com/seaweeduk/goodix53x5-libfprint/pull/334), still under review). It needs no proprietary blobs.

The package ships its own pinned build of fprintd with a private copy of libfprint, so it conflicts with [fprintd](https://archlinux.org/packages/?name=fprintd) and replaces it. It also installs a [udev](Udev.md) rule that keeps the sensor working across suspend and hibernation.

After installation, enroll and verify a finger as described in [Fprint](Fprint.md) (for example, execute *fprintd-enroll* and then *fprintd-verify*), and set up [PAM](PAM.md) the same way.

> **Note:** This driver is experimental. Upstream development and testing were done on the XPS 13 (9310). It has been reported to work for enrollment, verification and PAM login on the XPS 17 (9700). If the sensor stops responding after suspend, check the `fprintd.service` [journal](Systemd/Journal.md). Once 533c support is merged and released upstream, a non-git package should replace this one.

### Proprietary driver

> **Warning:** This driver is proprietary, closed source and only distributed in binary form.

The proprietary Ubuntu driver released by Dell and Goodix needs the "TOD" (Touch OEM Drivers) fork of libfprint, [libfprint-tod-git](https://aur.archlinux.org/packages/libfprint-tod-git/) (AUR), built from the [tod branch](https://gitlab.freedesktop.org/3v1n0/libfprint/-/tree/tod).

The driver itself is available as [libfprint-2-tod1-xps9300-bin](https://aur.archlinux.org/packages/libfprint-2-tod1-xps9300-bin/) (AUR). Alternatively, download it from the [Dell repository](https://git.launchpad.net/~oem-solutions-engineers/libfprint-2-tod1-goodix/+git/libfprint-2-tod1-goodix/?h=devel), extract the *.deb* file and copy its contents into place.

The rest of the process is the same as described in [Fprint](Fprint.md). Do not install [libfprint](https://archlinux.org/packages/?name=libfprint) from the official repositories, because it conflicts with libfprint-tod.

## Thunderbolt

The following thunderbolt devices have been tested:

| Device | Working? | Comments |
|---|---|---|
| [Dell WD19TB 130W](https://www.dell.com/en-us/work/shop/accessories/apd/210-arik) | Yes | Dual 4k through USB-c does not work, dual 4k using the thunderbolt upstream port is temperamental |
| [Dell TB16](https://www.dell.com/support/article/en-us/sln301105/dell-thunderbolt-dock-tb16-information-and-specifications?lang=en) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2023-04-23—HTTP 404\] | Yes | – |

## Audio

This laptop requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) for the internal sound card to work.

## Fan control

By default, fans are controlled by BIOS. Unfortunately even "Quiet" preset keeps fans spinning most of the time.

To change it, i8kmon from [i8kutils](https://aur.archlinux.org/packages/i8kutils/) (AUR) can be used.

Details: [Fan speed control#Dell laptops](Fan_speed_control.md#dell-laptops)

### BIOS Thermal Modes / Fan profiles

If you still decided to go with bios-driven fan control, you can switch thermal profiles like in Dell Power Manager from Windows. This can be done with [smbios-thermal-ctl(1)](https://man.archlinux.org/man/smbios-thermal-ctl.1).

- "Quiet" and "Cool Bottom" profiles limit CPU power to 11W (18W boost) and thus reduces overall system performance.
- "Balanced" and "Performance" profiles remove this limit.
- Thermal profile changes may not reliably alter the CPU power limit. When connected via Thunderbolt dock it appears to be worse.
- In some circumstances after booting (particularly with "Quiet" profile), power may be limited to 10W.
- Disconnecting and reconnecting power, changing thermal profile, or simply waiting may resolve these issues.
