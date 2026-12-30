---
title: "Laptop/Other"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Other"
license: "GFDL-1.3-or-later"
categories: ["Laptops"]
revision: 879093
updated: "2026-06-12"
---

# Laptop/Other

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – [Dell](Dell.md) – [Framework](Framework.md) – [HP](HP.md) – [IBM/Lenovo](Lenovo.md) – [MSI](MSI.md) – [Samsung](Samsung.md) – [Sony](Sony.md) – [Toshiba](Toshiba.md) – Other

## Avell

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| A40 LIV | 2022-04-13 | Yes | Yes | Yes | Yes | Yes | Hibernation untested |  | Small annoyances with brightness during reboot. |
| A70 MOB RTX 3050/3060 | 2022-09-18 | Yes | Yes | Yes | Yes | Yes | Hibernation untested\* | Thunderbolt: Untested | \*Performance is severely affected after waking from suspend, solution on the [forums](https://bbs.archlinux.org/viewtopic.php?pid=1548933#p1548933). |
| Storm 450r / ION A52r (R7-7435HS) | 2026-02-10 | Yes | Yes | Yes | Yes | Yes | Hibernation/suspend requires a [workaround](https://github.com/mmaachado/storm450r-power) for the NVIDIA driver. |  |  |
| Storm 350r / HYB A52r (R7-7435HS) | 2026-02-10 | Yes | Yes | Yes | Yes | Yes | Hibernation/suspend breaks Nvidia driver |  |  |

## Casper

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Nirvana X600.5700 | 2024-01-24 | Yes | Yes | – | Yes | Yes | Hibernation untested | Internal keyboard only works with some kernel versions. See [BBS#291569](https://bbs.archlinux.org/viewtopic.php?id=291569) | Add `pnpacpi=off` [kernel parameter](../Kernel_parameters.md) to fix internal keyboard. |

## Chuwi

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Corebook X (2022) | 2022-06-26 | Yes | Yes | Yes | Yes | Yes | No, battery undetected | Camera works |  |
| [MiniBook X (2023)](../Chuwi_MiniBook_X_(2023).md) | 2023-09-24 | Yes\* | Yes | – | Yes | No | Yes |  | \*[Screen rotation](../Tablet_PC.md#screen-rotation) needs to be set up to work correctly |
| MiniBook X N100 (2023) | 2023-12-29 | Yes | Yes | – | Yes | Yes | Yes | Camera works,<br>dual accelerometer does not work\* | \*[Screen rotation](../Tablet_PC.md#screen-rotation) needs a workaround, tablet mode is impossible. |

## Clevo

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| NP50DB | 2020-09-25 | Yes | Yes | Yes | Yes | Yes | Hibernation: Untested |  | Keyboard LEDs work with [clevo-drivers-dkms-git](https://aur.archlinux.org/packages/clevo-drivers-dkms-git/) (AUR). |
| N130BU | 2017-12-27 | Yes | Yes | Yes | Yes | Yes | Untested | Touchpad works with libinput but awkard default config ("Tapping" disabled) | Many small annoyances as some functionalities are not working out of the box. |
| M350 | 2006-01-05 | Yes | Yes | Yes | – | – | Partial: Hibernate not working | IEEE-1394: Untested | Front panel keys does not work |
| W150HRM | 2011-08-19 | Yes | Yes | Yes | Yes | Untested | Untested |  |  |
| W110ER | 2013-04-01 | Yes | Yes | Yes | Yes\* | Yes | Yes | USB3: Untested | \*Unreliable on some 802.11n networks: workaround by [disabling](../Kernel_module.md#setting-module-options) 802.11n with `11n_disable=1`<br>Tested only in BIOS mode, not in UEFI. |

## Colorful

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Colorful X15 AT (2023) | 2023-03-15 | Yes | Yes | Yes | Yes | Yes | Yes | Keyboard shortcuts and backlight needs [tuxedo-drivers-dkms](https://aur.archlinux.org/packages/tuxedo-drivers-dkms/) (AUR) | No manual fan speed control. |

## Cube

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| KNote i1101 | 2018-01-11 | Yes | Yes | – | Yes | Yes | Yes | Touchscreen needs [gsl-firmware-git](https://aur.archlinux.org/packages/gsl-firmware-git/) (AUR), Camera does not work | Accelerometer needs `bmc150_accel_i2c` kernel module. |

## Eve/Dough

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Eve V (2017) (i7 version) | 2022-08-23 | Yes | Yes | – | Yes | Yes | Yes | Camera does not work | Accelerometer needs [libad9361](https://archlinux.org/packages/?name=libad9361) |

## Fujitsu

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Lifebook WU4/H1 | 2023-06-03 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader: [Yes](../Fprint.md). |  |
| Lifebook U747 | 2023-01-01 | Yes | Yes | Yes | Yes | Yes | Suspend does not work\* | Internal keyboard requires `serio_raw serio atkbd psmouse i8042` [in the initramfs](../Mkinitcpio.md#modules) to be reliably detected at boot. | \*The device does not wake again. Otherwise, the suspend process seems to work. |
| Lifebook T902 | 2017-08-01 | Yes | Yes | Yes | Yes | Yes | Yes | [Touchscreen drivers needs to be manually removed and re-added after suspend](https://github.com/link07/Arch-Makepkgs-not-in-AUR/tree/master/wacom-touchscreen-fix). | Rotation lock, A and B buttons do nothing.<br>Tablet mode essentially unusable: rotating screen and disabling the keyboard / touchpad automatically does not work. |
| Lifebook T904 | 2014 | Yes | Untested | Untested | Yes | Untested | Untested | The fingerprint reader does not appear to be a [supported model](https://www.freedesktop.org/wiki/Software/fprint/libfprint/Supported_devices/). If unused, consider disabling physically in the BIOS. | Update BIOS to version 1.08 to fix fan noise. |
| Amilo Se 1520 | 2007 | Yes | Yes\* | Untested | Yes | – | Yes |  | \*SPDIF and external microphone do not work. Internal microphone cannot be disabled and has no volume control.<br>Special buttons on the left side of the keyboard do not work out of the box. |

### Suspend issue

The [Fujitsu Lifebook U9311](../Fujitsu_Lifebook_U9311.md) and other Tiger Lake/Alder Lake Fujitsu laptops face a long-standing BIOS bug related to Intel graphics since 2021. See [Fujitsu Lifebook U9311#Suspend](../Fujitsu_Lifebook_U9311.md#suspend).

## Gateway

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| MX6961 | 2007-05 | Yes | Yes | Yes | Yes | Yes | Hibernation untested | Modem: Untested | Fn keys for brightness and volume are unsupported. |

## Gigabyte

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Aero 14k | 2018-02-07 | Yes | Yes | Yes | Yes | Yes | Yes | Thunderbolt: Untested | Reset the BIOS to Windows 7 settings to boot the ArchISO.<br>Macro keys have to be defined using the windows application. |
| P34G v2 aka XMG C404 | 2020-06-27 | Yes | Yes | Yes | Yes | Yes | Poor power management drains the battery |  | Touchpad intermittent on boot/reset with XMG firmware, works fine with attempted coreboot port, but could not figure out power management: device runs hot |
| Aero 15 Classic XA | 2021-11-12 | Yes\* | Yes | Yes | Yes | Yes | Yes |  | \*very low performance with HDMI, use Thunderbolt 3 docking station instead.<br>To use the webcam, enable the webcam option in BIOS manually (from default 'AUTO').<br>Macro keys have to be defined using the windows application. |
| Aorus 17 XE4 | 2022-08-18 | Yes | Yes | Yes | Yes | Yes | Yes | Wake-from-suspend issue needs a [workaround](../Intel_graphics.md#freeze-after-wake-from-sleepsuspend-with-raptor-lake-and-alder-lake-p), and using NVIDIA's proprietary driver (i.e. not [nvidia-open](https://archlinux.org/packages/?name=nvidia-open)).<br>[Kernel parameters](../Kernel_parameters.md) `nowatchdog acpi_osi=! acpi_osi='Windows 2015'` may also be necessary. |  |
| U4 | 2023-02-12 | Yes | Yes | – | Yes | Yes | Untested | Untested: SD-card reader | Update to newest UEFI version to (partially) fix freezes on the GRUB menu when interacting or opening its' terminal. External USB keyboards will not work on the UEFI or grub menu.<br>Default NVME drive (ESR512GTLG-E6GBTNB4) has a very fragile firmware. If issued any NVME or S.M.A.R.T command, all filesystems fail to mount. The only known fix is to reboot. Also does not support any kind of namespace manipulation. |
| Aorus 5 SE4 | 2025-05-07 | Yes | Yes | Untested | Yes | Yes | Hibernation untested | Untested: SD-card reader, Thunderbolt | Some Fn key combo's not working. Fn is read as Touchpad off by default need to disabled as shortcut in DE. Need further testing |

## Honor

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Honor MagicBook Pro AMD | 2023-07-12 | Yes | Yes | – | Yes | Yes | Untested | No: Fingerprint `27c6:5117` |  |

## Lunnen

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Ground 16 | 2024-02-13 | Yes | Yes | – | Yes | Yes | Yes |  | Add `amdgpu.sg_display=0` to the [kernel parameters](../Kernel_parameters.md) to fix flickering screen after sleep and `pnpacpi=off` to fix not working keyboard. Do not forget to turn off Fastboot in BIOS when you disable pnpacpi. |

## Mechrevo

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| S2 Air | 2020-08-05 | Yes\* | Yes | Yes | Yes | Yes | Untested |  | \*HDMI 2.0 (4K@60FPS) is noisy, favor HDMI 1.4 (4k@30FPS or lower) |
| Code 01 (Tongfang PF5NU1G) | 2020-10-14 | Yes | Yes | Yes | Yes | Yes | Yes |  | `Fn+F5` does not seem to have any effect |
| Code 01 v2 (Ryzen 7 6800H ver, 2022) | 2024-01-29 | Yes | External earphone needs a second reboot to work | Yes | Yes | Yes | Suspend does not work when using `amd_pstate=guided` scheduler. Default scheduler works fine |  | Needs to configure CPU from bios before install |
| [WUJIE14X](../Mechrevo_WUJIE14X.md) | 2025-07-10 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| [WUJIE14S](https://linux-hardware.org/?probe=19285731aa) | 2024-09-14 | Yes | Yes | No port | Yes | Yes | Yes |  | `F2` for UEFI, `F7` for boot entries. `Fn+x` switch performance mode (EC controlled, independent of OS). `Fn+arrow` does **not** have a second layer. |

## Packard Bell

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| dot SE | 2018-09-30 | Yes | Yes | Untested | Yes | – | Yes |  | See [Touchpad Synaptics](../Touchpad_Synaptics.md) for advanced functionality |

## Panasonic

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Panasonic CF-RZ6 | 2024-03-28 | Yes | Yes | Yes | Yes | Yes | Yes | TPM: Untested |  |

## Positivo

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Positivo Vision R15 | 2025-1-18 | Yes | Yes | – | Yes | Yes | Yes |  |  |

## Purism

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Librem 15v4 | 2019-07-26 | HDMI Untested | Yes | – | Yes | Yes | Yes |  | See <https://puri.sm/products>.<br>Might be applicable to Librem 13v4 too. |

## Starlabs

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Starlite | 2024-11-21 | Yes | Yes | – | Yes | Yes | Yes |  | [Blacklist](../Kernel_module.md#blacklisting) `framebuffer_coreboot` to fix random hangs at boot, suspending and resuming |
| Starbook 7 | 2024-08-01 | Yes | Yes | – | Yes | Yes | Yes |  | can't update firmware with `fwupdmgr` |

## Teclast

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| X16 Pro | 2017-12-25 | Yes | Yes | – | Yes | Yes | No | Camera | Add `intel_idle.max_cstate=1` to the [kernel parameters](../Kernel_parameters.md) to avoid instability |
| X98 Plus II | 2018-04-23 | Yes | Yes | – | Yes | Yes | Yes | Camera (Unicam ov2680) |  |
| X5 Pro | 2017-04-20 | Yes | Yes | – | Yes | Yes | Yes | Camera |  |

## Xiaomi

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| RedmiBook 14 ii AMD | 2020-07-08 | Yes | Yes | – | Yes | Yes | Only s2idle by default\* |  | \*[patch ACPI tables](https://nns.ee/blog/2020/10/19/acpi-patching.html) to add deep sleep |

## Zwide

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| N8 Pro | 2026-04-22 | Yes | Yes | – | Yes | Yes | Without TLP support (primitive battery contoller), Most setting in UEFI setting, Non-critical ACPI errors | – | – |
