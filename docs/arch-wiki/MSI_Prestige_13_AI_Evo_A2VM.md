---
title: "MSI Prestige 13 AI Evo A2VM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MSI_Prestige_13_AI_Evo_A2VM"
license: "GFDL-1.3-or-later"
categories: ["MSI"]
revision: 845615
updated: "2025-08-29"
---

# MSI Prestige 13 AI Evo A2VM

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad | `06CB:CEBD` | Yes |
| Keyboard | `1038:1122` | Yes |
| GPU | `8086:64a0` | Yes |
| Webcam | `27c6:6092` | No |
| Bluetooth | `8087:0037` | Yes |
| Card reader | `10ec:525a` | Yes |
| Audio | `8086:a828` | Yes |
| Wi-Fi | `8086:a840` | Yes |
| TPM |  | Yes |
| Thunderbolt 4 | `8086:a831` | Yes |
| Fingerprint reader | `27c6:6092` | Yes |

[MSI Prestige 13 AI+ Evo A2VM](https://us-store.msi.com/Prestige-13-AI-Evo-A2VMG-014US) is an Intel Core Ultra 258V (Lunar Lake) ultraportable laptop releast in Fall 2024. ([PDF Spec Sheet](https://storage-asset.msi.com/specSheet/sg/bnp/Prestige%2013%20AI%2B%20Evo%20A2VMG-045SG.pdf))

Kernel 6.13 fixes a stuttering issue.

## Firmware

"BIOS updates" (for the UEFI) are located at the [MSI Support site](https://us.msi.com/Business-Productivity/Prestige-13-AI-plus-Evo-A2VM/support?sku_id=95244#bios).

## Sound

Sound requires [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) to be installed.

There have been reports of sporadic output corruption. If you experience this, you can try to [restart](Help/Reading.md#control-of-systemd-units) your sound server, e.g. the `pipewire.service` [user unit](Systemd/User.md).

## Suspend

Only s0ix/s2idle is supported (s3/deep is listed but fails to resume if used).

Using [batterylog](https://github.com/lhl/batterylog) to measure suspend battery drain gives a relatively good 11-12%/day with the \`6.12.0-rc6-1-mainline\` kernel:

```
Slept for 18.10 hours
Used 6.39 Wh, an average rate of 0.35 W
At 0.35/Wh drain you battery would be empty in 168.08 hours
For your 75.90 Wh battery this is 0.47%/hr or 11.17%/day
```

## Web camera

The MSI web camera is a MIPI camera attached to the Intel Lunar Lake IPU7. It does not currently work. The most detailed notes at the moment are here: <https://gist.github.com/JeremyGrosser/dff7991668d80220b4a3429590eb59a3#camera>

There is an ipu7-drivers open issue here: <https://github.com/intel/ipu7-drivers/issues/17>
