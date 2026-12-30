---
title: "Lenovo ZHAOYANG E43A"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ZHAOYANG_E43A"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 860381
updated: "2026-01-06"
---

# Lenovo ZHAOYANG E43A

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Wi-Fi | `8086:4237` | Yes |
| Ethernet | `14e4:1698` | Yes |
| GPU | `10de:06eb` | Yes |
| Fingerprint reader | `124e:1000` | Untested |

## Installation

The UEFI boot options seems not working. Only legacy boot method tested.

## Function keys

| Key | Visible? | Marked? | Effect |
|---|---|---|---|
| `Fn+F1` | No | Yes | `XF86MonBrightnessDown` |
| `Fn+F2` | No | Yes | toggle screen off/on |
| `Fn+F3` | No | Yes | toggle display |
| `Fn+F4` | Yes | Yes | `XF86Launch7` |
| `Fn+F5` | Yes | Yes | `XF86AudioLowerVolume` |
| `Fn+F8` | No | Yes | toggle touchpad |
| `Fn+F9` | No | Yes | pulse/resume |
| `Fn+F10` | No | Yes | stop play |
| `Fn+F11` | No | Yes | play Next |
| `Fn+F12` | No | Yes | play Prev |
| `Fn+Insert` | Yes | Yes | Numlock |
| `Fn+Delete` | Yes | Yes | Scrlk |
| `Fn+PrtSc` | No | Yes | SysRq |
| `Fn+Pause` | Yes | Yes | Break |
