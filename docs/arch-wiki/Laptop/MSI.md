---
title: "Laptop/MSI"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/MSI"
license: "GFDL-1.3-or-later"
categories: ["MSI"]
revision: 882384
updated: "2026-07-27"
---

# Laptop/MSI

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – [Dell](Dell.md) – [Framework](Framework.md) – [HP](HP.md) – [IBM/Lenovo](Lenovo.md) – MSI – [Samsung](Samsung.md) – [Sony](Sony.md) – [Toshiba](Toshiba.md) – [Other](Other.md)

## Model list

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| GT72-6QE | 2017-06-14 | Yes | Yes | Yes | Yes | Yes | Yes |  | Disable [KMS](../Kernel_mode_setting.md) and the high resolution clock with the `nomodeset nohz=off clocksource=tsc` [kernel parameters](../Kernel_parameters.md) if encountering kernel panics. |
| [GE75 Raider 8SX](../MSI_GE75_Raider_8SX.md) | 2019-01-08 | Yes | Yes | Yes | Yes | Yes | Yes |  | See dedicated page. |
| [Modern 15 - A11S](../MSI_Modern_15_-_A11S.md) | 2021-06-01 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | – | Yes | Yes | Untested |  |  |
| [P14 A10RB/A10SC/A10RAS](../MSI_P14.md) | 2020-06-11 | Yes | Yes | – | Yes | Yes | Yes | No fingerprint driver for Linux. |  |
| [P15 A10SC](../MSI_P15.md) | 2020-05-29 | Yes | Yes | – | Yes | Yes | Yes | No fingerprint driver for Linux.<br>See [#BisonCam](MSI.md#bisoncam). | Some Fn keys do not work. Always on Fn keys can be disabled via `Fn+Esc`. |
| GV62 7RE | 2025-02-12 | Yes | Yes | Untested | Yes | Yes | Yes | See [#BisonCam](MSI.md#bisoncam) | See [#Intel Management Engine](MSI.md#intel-management-engine)<br>For NVIDIA see [Optimus](../NVIDIA_Optimus.md). |
| PS63 Modern | 2019-12-22 | Yes | Yes | Yes | Yes | Yes | Yes | See [#BisonCam](MSI.md#bisoncam) | Touchpad is disable when wake up from suspend, needs to reset the i2c bus. See [custom script](https://bbs.archlinux.org/viewtopic.php?pid=1865745#p1865745). |
| [GS63VR](../MSI_GS63VR.md) | 2019-08-15 | Yes | Yes | Yes | Yes | Untested | Yes |  |  |
| [GS65](../MSI_GS65.md) | 2018-06-01 | Yes | Yes | Yes | Yes | Yes | Yes |  | Sleep turns on airplane mode.<br>Nouveau does not work. |
| GS73VR | 2017-03-06 | Yes | Yes | Yes | Yes | Untested | Untested |  | See [Map scancodes to keycodes](../Map_scancodes_to_keycodes.md) for *P1* `0xef` and *ECO* `0xce` key. |
| [GS75](../MSI_GS75.md) | 2022-07-017 | Yes | Yes | Yes | Yes | Yes | Yes |  | Sleep turns on airplane mode. [NVIDIA](../NVIDIA.md) preferred for battery life. |
| GP602QF | 2018-06-20 | Yes | Yes | Yes | Yes | Yes | Untested | See [#BisonCam](MSI.md#bisoncam). | For NVIDIA see [Optimus](../NVIDIA_Optimus.md). |
| GE60-0ND | 2019-01-30 | Yes | Yes | Yes | Yes | Yes | Untested | See [#BisonCam](MSI.md#bisoncam). | For NVIDIA see [Optimus](../NVIDIA_Optimus.md). |
| GE66 Raider 10UH-14BE | 2022-12-05 | Yes | Yes | Yes | Yes | Yes | Yes |  | For NVIDIA see [Optimus](../NVIDIA_Optimus.md). |
| GF75 Thin 10SC | 2021-08-16 | Yes | Yes | Yes | Yes | Untested | Untested | See [#BisonCam](MSI.md#bisoncam). |  |
| [GS66 11UX](../MSI_GS66_11UX.md) | 2021-11-24 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Yes | Yes |  | NVMe drive, Screen refresh rate, and Audio have caveats. |
| Alpha 15/17 B5EEK | 2022-06-09 | Yes | Yes | Yes | Yes | Yes | Yes | MSI Mystic Light is unsupported. You can [turn mystic light off](https://wiki.archlinux.org/title/User:Mvasi90/Disable_SteelSeries_RGB_lights).<br>Changing color is not officially supported by Open RGB, but its possible using [HID Interface](https://wiki.archlinux.org/title/Talk:Laptop/MSI). | Some Fn keys do not work.<br>Sound quality worse than Windows: absent Nahimic support. |
| GP66 Leopard 11UH | 2023-01-08 | Yes | [Yes\*](../Advanced_Linux_Sound_Architecture.md#firmware) | Yes | Yes | Untested | Yes |  |  |
| GF65 Thin 10SER | 2023-02-06 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Delta 15 A5EFK | 2023-12-03 | Yes | Yes | Yes | Yes | Yes | Yes | [openrgb](https://archlinux.org/packages/?name=openrgb) can be used to control keyboard lighting. [Supergfxctl](../Supergfxctl.md) can be used to switch between the GPUs, as well as [PCI passthrough via OVMF](../PCI_passthrough_via_OVMF.md). | Audio/Mic mute LEDs do not work. |
| Creator Z16 | 2024-02-24 | Yes | Yes | – | Yes | Yes | Yes | No fingerprint driver for Linux.<br>See [#BisonCam](MSI.md#bisoncam). | See [BBS#293009](https://bbs.archlinux.org/viewtopic.php?id=293009) to get keyboard lighting working. |
| [GP62 7QF](https://linux-hardware.org/?probe=299601cb93) | 2024-09-03 | [Yes](https://github.com/erus/dotfiles/raw/master/N156HGE-EAL%20%231%202024-08-28%2009-16%202.2%20F-S%20XYZLUT+MTX.icc) | Yes | Yes | Yes | Yes | Yes\* | \*[Hibernation needs tweak](../Power_management/Suspend_and_hibernate.md#system-does-not-power-off-when-hibernating)<br>[Advanced UEFI settings](MSI.md#advanced-uefi-settings) needed to [disable the dGPU](https://www.reddit.com/r/MSILaptops/comments/y5nw0j/any_way_to_completely_disable_the_gaming_gpu/iskptyb/) |  |
| Bravo 15 B7EDP-024US | 2024-09-24 | Yes | Yes | Yes | Yes | Yes | No |  | Fails to wake up from suspend. |
| [Prestige 13 AI+ Evo A2VM](../MSI_Prestige_13_AI_Evo_A2VM.md) | 2024-09-03 | Yes | Yes | – | Yes | Yes | Yes | No webcam support |  |
| [Vector A18 HX A9WX](../MSI_Vector_A18_HX_A9WX.md) | 2025-06-15 | Yes | No Mic | Yes | Yes | Yes | Yes |  |  |
| Crosshair 16 HX AI D2XWGKG-054 | 2025-12-30 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |

## Tips and tricks

### BisonCam

Models with a BisonCam integrated webcam just need to activate it with `Fn+F6`.

### Embedded Controller

Some models are supported by a [community developed](https://github.com/BeardOverflow/msi-ec) driver.

If you need the added functionality, you can install it with [msi-ec-dkms-git](https://aur.archlinux.org/packages/msi-ec-dkms-git/) (AUR) or [msi-ec-git](https://aur.archlinux.org/packages/msi-ec-git/) (AUR).

### Intel Management Engine

Intel ME firmware needs to be updated from Windows.

See [Windows PE/Tips and tricks#Update Intel Management Engine firmware](../Windows_PE.md#update-intel-management-engine-firmware) with the files provided by MSI on their BIOS Update webpage.

It may still reported as vulnerable after update. Intel ME may be disabled in the [advanced UEFI settings](MSI.md#advanced-uefi-settings).

### Advanced UEFI settings

An unlocked version of the UEFI settings is available on most MSI laptops [since 2019](https://forum-en.msi.com/index.php?threads/get-into-advanced-bios-options.321578/). To access it, press `Alt+RCtrl+RShift` or `LAlt+Copilot+RShift` then `F2` once inside the UEFI.

> **Warning:** It is possible to completely brick your laptop with advanced settings. For example, you would not be able to use any screen (integrated or external) if you disable internal graphics, blocking the use of the UEFI to restore a working configuration. In such case, one might attempt to reset all UEFI settings by powering off the laptop, then holding the power button for ~30 seconds (the laptop will turn on, then turn off, then the power button starts blinking and stops blinking).

### Incomplete shutdown issue

If you face an issue where you power off the laptop using the `poweroff` command and the shutdown sequence completes successfully, but the keyboard backlight remains on and the fans keep spinning while the system becomes non-functional, check `journalctl -b -1`. If the logs look normal, then this is likely a firmware or hardware-related issue. It cannot be fixed directly, but the following workaround may help.

> **Note:** This workaround is only applicable to systems using GRUB. If you use a different boot loader, follow the appropriate steps for adding a shutdown entry and automatically selecting it for that specific boot loader. See [Arch boot process#Feature comparison](../Arch_boot_process.md#feature-comparison) for supported features and boot loader capabilities.

Add a new shutdown entry to GRUB:

`/etc/grub.d/32_custom`
```
menuentry "Shutdown" {
halt
}
```

Regenerate the GRUB configuration:

```
# grub-mkconfig -o /boot/grub/grub.cfg
```

Allow the following commands to run through `sudo` without requiring a password:

`/etc/sudoers.d/90-grub_reboot`
```
username ALL=(ALL:ALL) NOPASSWD: /usr/bin/grub-reboot, /usr/bin/reboot
```

Create a custom command for powering off the system:

`/usr/bin/poweroff-msi`
```
#!/bin/sh
sudo grub-reboot "Shutdown" && sudo reboot
```

Once `poweroff-msi` is made [executable](../Help/Reading.md#make-executable), you can use it to properly shut down the system. Make sure GRUB has a valid timeout configured, otherwise the workaround will not function correctly. Unfortunately, this issue is fairly common on some MSI laptops.
