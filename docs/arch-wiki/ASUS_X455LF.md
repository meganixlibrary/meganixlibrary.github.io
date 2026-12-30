---
title: "ASUS X455LF"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_X455LF"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 845562
updated: "2025-08-29"
---

# ASUS X455LF

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU (Intel) | `8086:1616` | Yes |
| GPU (NVIDIA) | `10de:1346` | Yes |
| Audio | `8086:160c` | Yes |
| Ethernet | `10ec:8168` | Untested |
| Wi-Fi | `168c:0036` | Yes |
| Bluetooth | `168c:0036` | Untested |
| Webcam | `04f2:b483` | Yes |

The laptop's model is X455LF-WX031DC

## Function keys

```
⎡ Virtual core pointer                    	id=2	[master pointer  (3)]
⎜   ↳ Virtual core XTEST pointer              	id=4	[slave  pointer  (2)]
⎜   ↳ ETPS/2 Elantech Touchpad                	id=14	[slave  pointer  (2)]
⎣ Virtual core keyboard                   	id=3	[master keyboard (2)]
    ↳ Virtual core XTEST keyboard             	id=5	[slave  keyboard (3)]
    ↳ Power Button                            	id=6	[slave  keyboard (3)]
    ↳ Video Bus                               	id=7	[slave  keyboard (3)]
    ↳ Video Bus                               	id=8	[slave  keyboard (3)]
    ↳ Sleep Button                            	id=9	[slave  keyboard (3)]
    ↳ Asus WMI hotkeys                        	id=12	[slave  keyboard (3)]
    ↳ AT Translated Set 2 keyboard            	id=13	[slave  keyboard (3)]
```

No touchscreen.

`Fn+Brightness` combination does not work. `Fn+Volume` and media control buttons do work. `Fn+ScreenOn`/`ScreenOff` works. `Fn+AirplaneMode` does not work.

On hibernation touchpad becomes unresponsive. Some users report boot some parameters fix it.

## Graphics

One can use the binary driver's [PRIME](PRIME.md) function to use either [NVIDIA](NVIDIA.md) (High drain, high performance, no hardware video acceleration (h264) meaning vdpau is not accessible? [\[1\]](https://devtalk.nvidia.com/default/topic/794999/linux/can-t-get-to-work-vdpau-on-optimus-notebook-but-everything-else-works-fine/post/4964577/#4964577) ) or [Intel](Intel_graphics.md) (low drain, hardware video acceleration (h264)).

## Firmware

User can disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md), AES-NI and Intel Virtualization but cannot disable Intel HyperThreating.

There is a choice of compatibility mode, user reports the option potentially becoming grayed out(?).
