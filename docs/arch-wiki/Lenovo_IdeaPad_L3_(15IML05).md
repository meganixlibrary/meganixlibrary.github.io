---
title: "Lenovo IdeaPad L3 (15IML05)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_IdeaPad_L3_(15IML05)"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 833542
updated: "2025-05-09"
---

# Lenovo IdeaPad L3 (15IML05)

## Function keys

- `fn+q` = Performance | Quiet modes
- `fn+s` = Print
- `fn+t` = Print
- `fn+b` = Control_L
- `fn+k` = Scroll_Lock
- `fn+i` = Insert
- `fn+p` = Pause

> **Note:** Switching Performance/Quiet mode can be done using the **BIOS** settings, or `fn+q`. The value in this file `/sys/devices/platform/INT3400:00/odvp0` indicates which mode is active; 1 for quiet, and 0 for performance.

## Fan control

`/sys/bus/platform/devices/VPC2004:*/fan_mode`

Changes fan mode. There are four available modes:

- 0 -> Super Silent Mode
- 1 -> Standard Mode
- 2 -> Dust Cleaning
- 4 -> Efficient Thermal Dissipation Mode
