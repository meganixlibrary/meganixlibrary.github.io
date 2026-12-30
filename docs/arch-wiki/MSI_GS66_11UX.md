---
title: "MSI GS66 11UX"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MSI_GS66_11UX"
license: "GFDL-1.3-or-later"
categories: ["MSI"]
revision: 845613
updated: "2025-08-29"
---

# MSI GS66 11UX

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `06cb:cdad` | Yes |
| Keyboard | `1038:1122` | Yes |
| Display |  | Yes |
| GPU (Intel) | `8086:9a60` | Yes |
| GPU (NVIDIA) | `10de:249d` | Yes |
| Webcam | `5986:2127` | Yes |
| Ethernet | `10ec:3000` | Yes |
| Bluetooth | `8087:0032` | Yes |
| Thunderbolt | `8086:9a31` | Yes |
| Audio | `8086:43c8` | Partial |
| Wi-Fi | `8086:2725` | Yes |

MSI [has released](https://www.msi.com/Laptop/GS66-Stealth-11UX) refreshed GS66 laptops with 11th Intel processors and NVIDIA Ampere graphics. Exact models are 11UH, 11UG and 11UE. Note that these models should not be confused with [10UX models](https://www.msi.com/Laptop/GS66-Stealth-10UX/Specification) as they are [reported to work out of the box](https://www.reddit.com/r/MSILaptops/comments/gros6b/linux_on_gs66_first_impressions/) with Linux.

For a general overview of laptop-related articles and recommendations, see [Laptop](Laptop.md).

## Installation

### UEFI configuration

- Pressing `Ins` during startup will open the UEFI.
- Pressing `F11` during startup will open a boot menu.

This laptop also has [advanced UEFI settings](Laptop/MSI.md#advanced-uefi-settings) if desired.

Before installing Arch Linux, several steps need to be done in the UEFI:

- [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) must be disabled in *Security > Secure Boot*.
- VMD controller must be enabled in *Advanced > VMD controller*.

## Audio

Arch Linux will not detect audio hardware unless you install [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware).

The audio device exhibits clipping issues under Linux, whereby audio may be lost at the start or end of playback. During continuous playback, the device behaves as expected.

This occurs using ALSA directly, meaning it is independent of software mixers like [PulseAudio](PulseAudio.md) or [PipeWire](PipeWire.md), and also occurs in legacy mode, using driver `options snd-intel-dspcfg dsp_driver=1`, and with power management disabled. It is unknown what is required to make the device operate optimally under Linux.

Alternatively, you can workaround this issue by constantly playing inaudible (25000hz) tone through your speakers in the background all the time:

```
$ sox -n -r 96000 -c 2 -t wav - synth sine 25000 | pw-play -
```

## Graphics

When an external display is connected, especially high framerate (e.g. 240Hz) via HDMI or DisplayPort, it reports its true refresh rate, but only the cursor seems to use the reported refresh rate, while the rest stays at ~120Hz. Other issues include artifacts and glitches.

To fix this, switch to dedicated NVIDIA GPU (using Mux switch, via UEFI or via Windows) as a workaround. See also [upstream issue](https://forums.developer.nvidia.com/t/nvidia-please-get-it-together-with-external-monitors-on-wayland).

## Tips and tricks

### Keyboard RGB control

Install [msi-perkeyrgb](https://aur.archlinux.org/packages/msi-perkeyrgb/) (AUR) and see the [project's README#usage](https://github.com/Askannz/msi-perkeyrgb#usage). Using the `--model gs65` argument works fine with GS66 11UX models that have an US keyboard. This has not been tested with all other keyboards, but it does not work with Spanish keyboards.

### Disable fan when idle

> **This article or section is out of date.** **Reason:** [isw](https://aur.archlinux.org/packages/isw/) (AUR) is abandoned: the maintained alternative is [mcontrolcenter-bin](https://aur.archlinux.org/packages/mcontrolcenter-bin/) (AUR). (Discuss in [Talk:MSI GS66 11UX](https://wiki.archlinux.org/title/Talk:MSI_GS66_11UX))

Laptop fan never powers off, even when system is completely idle. This can be fixed by installing [isw](https://aur.archlinux.org/packages/isw/) (AUR) package, configuring EC register to be available with write support and issuing this command on boot:

```
# isw -s 0x72 0
```

### MSI Center replacement (MControlCenter)

This device has quite some features, controllable via software, such as fan speed control, fan turbo mode, battery charge thresholds as well as power modes. All of these can be controlled via [MControlCenter](https://github.com/dmitry-s93/MControlCenter) ([mcontrolcenter-bin](https://aur.archlinux.org/packages/mcontrolcenter-bin/) (AUR)) application. For more information, see [Fan speed control](Fan_speed_control.md).

### Mux switch

By default, this device operates in [Hybrid graphics](Hybrid_graphics.md) which works completely fine, but one of the key features of this device is [mux switch](https://www.msi.com/blog/msi-discrete-graphics-mode-explained). In short, it allows physically wiring NVIDIA GPU to the display, which eliminates the need for the integrated graphics processor and resulting in improved performance.

MSI only provides Windows application ([UWP](https://microsoft.com/en-us/p/msi-center/9nvmnjcr03xv) or [ZIP](https://download.msi.com/uti_exe/vga/MSI-Center.zip)) to switch between Hybrid graphics (Intel + NVIDIA) and discrete graphics (NVIDIA) mode. Basically it sets some sort of a flag (presumably in EC register) and reboots. During the reboot, it seem to temporarily boot into the UEFI, change the graphics mode and reboot back to Windows. Some reverse engineering to achieve the same functionality has been done on a similar model (see [the GitHub issue](https://github.com/Zibri/MSI-GT7x-VGA-SWITCH/issues/4) and [the GitHub project](https://github.com/Zibri/MSI-GT7x-VGA-SWITCH)), but there was no success for this specific model.

While there is an option in the UEFI to change such graphics, it is greyed out. Fortunately, UEFI version [E16V4IMS.107](https://download.msi.com/bos_exe/nb/E16V4IMS.107.zip) ([mirror](https://web.archive.org/web/20230116203721/https://download.msi.com/bos_exe/nb/E16V4IMS.107.zip)) is the most up-to-date version that does not have such option greyed out and allows to change graphics. Note that you will need to activate advanced options, allow UEFI downgrading and flash this UEFI file as a regular UEFI update.

### CPU undervolting

CPU undervolting is done via [intel-undervolt](https://archlinux.org/packages/?name=intel-undervolt) as described in [Undervolting CPU](Undervolting_CPU.md). However, it will not work until overclocking support is enabled in the UEFI advanced settings. Once enabled, saved and rebooted, you can undervolt CPU within Linux. Note that re-connecting battery will reset overclocking support and it needs to be enabled within the UEFI again.

## See also

- [TLP](TLP.md) - general power usage optimization for notebooks.
