---
title: "Laptop/Framework"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Laptop/Framework"
license: "GFDL-1.3-or-later"
categories: ["Framework"]
revision: 851210
updated: "2025-10-30"
---

# Laptop/Framework

[Acer](Acer.md) – [Apple](Apple.md) – [ASUS](ASUS.md) – [Dell](Dell.md) – Framework – [HP](HP.md) – [IBM/Lenovo](Lenovo.md) – [MSI](MSI.md) – [Samsung](Samsung.md) – [Sony](Sony.md) – [Toshiba](Toshiba.md) – [Other](Other.md)

## Laptop 13

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [11th Gen Intel Core](../Framework_Laptop_13_(11th_Gen_Intel_Core).md) | 2021-07 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader |  |
| [12th Gen Intel Core](../Framework_Laptop_13_(12th_Gen_Intel_Core).md) | 2022-08 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader |  |
| [13th Gen Intel Core](../Framework_Laptop_13_(13th_Gen_Intel_Core).md) | 2023-05 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader |  |
| [AMD Ryzen 7040 Series](../Framework_Laptop_13_(AMD_Ryzen_7040_Series).md) | 2023-10 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader |  |
| [Intel Core Ultra Series](../Framework_Laptop_13_(Intel_Core_Ultra_Series_1).md) | 2024-08 | Yes | Yes | Yes | Yes | Untested | Yes |  |  |
| [AMD Ryzen AI 300 Series](../Framework_Laptop_13_(AMD_Ryzen_AI_300_Series).md) | 2025-04 | Yes | Yes | Untested | Yes | Yes | Yes | Fingerprint reader |  |

## Laptop 16

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| [AMD Ryzen 7040 Series](../Framework_Laptop_16.md) | 2024-02 | Yes | Yes | Yes | Yes | Yes | Yes | Fingerprint reader |  |

## Laptop 12

| Model version | Date | Video | Sound | Ethernet | Wi‑Fi | Bluetooth | Power management | Other | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| 13th Gen Intel Core | 2025-08 | Yes | Yes | Yes | Yes | Yes | Yes | Touchscreen | If `gpio_keys` for tablet mode are not detected in `dmesg`, add `MODULES=(pinctrl_tigerlake soc_button_array)` to `/etc/mkinitcpio.d/99-framework-12.conf` and [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation). [\[1\]](https://github.com/FrameworkComputer/linux-docs/blob/617a1804675c6eb851671f38d8e9a03e27f1f9a6/framework12/debugging.md) |

## Expansion Cards

| Card Name | PCI/USB ID | Working? | Notes |
|---|---|---|---|
| USB-C | N/A | Yes | Passive adapter |
| USB-A | N/A | Yes | Passive adapter |
| SD | `32ac:0009` | Yes |  |
| MicroSD | `090c:3350` | Yes |  |
| HDMI | `32ac:0002` | Yes |  |
| DisplayPort | `32ac:0003` | Yes |  |
| 250GB Storage | `13fe:6500` | Yes |  |
| 1TB Storage | `13fe:6500` | Yes |  |
| Ethernet | `0bda:8156` | Yes |  |
| Audio | `32ac:0010` | Yes |  |
