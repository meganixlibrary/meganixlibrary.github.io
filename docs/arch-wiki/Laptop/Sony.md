---
title: "Laptop/Sony"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Sony"
license: "GFDL-1.3-or-later"
categories: ["Sony"]
revision: 886586
updated: "2026-10-01"
---

# Laptop/Sony

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – [Dell](Dell.md) – [Framework](Framework.md) – [HP](HP.md) – [IBM/Lenovo](Lenovo.md) – [MSI](MSI.md) – [Samsung](Samsung.md) – Sony – [Toshiba](Toshiba.md) – [Other](Other.md)

## Model list

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| Vaio VGN-C2Z | 2007-07-11 | Yes | Yes | Yes | Yes | Untested | Yes | Memory stick: Untested |  |
| Vaio VGN-NR320FH | 2008-11-06 | Yes | Yes | Yes | Yes | No | Yes | Memory Stick: Untested | Fn keys need sony-laptop and sonypid. |
| Vaio VGN-SA/SB | 2014-02-08 | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| Vaio SV-S1511X9E/B | 2018-01-01 | Yes\* | Yes | Yes | Yes | Yes | Hibernate: Untested |  | \*[nouveau](../Nouveau.md) needs `config=NvBios=PLATFORM` |
| Vaio SVT13 Touch | 2020-01-03 | Yes | Yes | Yes | Yes | Yes | Partial: fan speed control unsupported | Memory Stick: Untested | Action keys: only WEB is mapped to browser, ASSIST sends tilde(~) and VAIO does nothing.<br>Touchpad disable seems to do nothing. |
| Vaio SVF14 Touch | 2022-05-21 | Yes | Yes | Yes | [broadcom-wl](../Broadcom_wireless.md#broadcom-wl) | [broadcom-bt-firmware](https://aur.archlinux.org/packages/broadcom-bt-firmware/) (AUR) | Yes | Memory Stick: Untested | keyboard backlight needs `/sys/devices/platform/sony-laptop` set to 1 not -1<br>fix mouse and keyboard after hibernation with [kernel parameters](../Kernel_parameters.md) `i8042.direct i8042.dumbkbd`<br>Display backlight only works with [kernel parameters](../Kernel_parameters.md) `acpi_backlight=video`. you might also want to use [acpilight](https://aur.archlinux.org/packages/acpilight/) (AUR) |
| Vaio VGN-FW140E | 2025-06-05 | Yes | Yes | Yes | Yes | Untested | Yes | Memory Stick: Untested | Fix resume after suspend with [kernel parameters](../Kernel_parameters.md) `acpi_sleep=nonvs`<br>Fix extremely slow boot due to bad clocksource with [kernel parameters](../Kernel_parameters.md) `tsc=unstable`. |
| Vaio VGN-NR220E | 2025-07-06 | Yes | Yes | Yes | Yes | No | Yes | Memory Stick: Untested |  |

## Troubleshooting

If you encounter issues with power management, in particular regarding suspend and hibernate, you might have to add the [kernel parameter](../Kernel_parameters.md) `acpi_sleep=nonvs` to your boot loader.
