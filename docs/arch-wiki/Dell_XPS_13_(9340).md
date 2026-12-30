---
title: "Dell XPS 13 (9340)"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_13_(9340)"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 845584
updated: "2025-08-29"
---

# Dell XPS 13 (9340)

| Device | CPI/USB ID | Working? |
|---|---|---|
| GPU | `8086:7d55` | Yes |
| Audio | `8086:7e28` | Yes |
| Wi-Fi | `8086:272b` | Yes |
| Bluetooth | `8087:0036` | Yes |
| Touchpad | `04F3:31D1` | Yes |
| Webcam | `?` | No |
| Fingerprint sensor | `27c6:633c` | Yes |
| Ambient light sensor | `?` | Yes |

## Webcam

Currently not working, and will be responsible for errors in your log related to intel_vsc, int3472-discrete, and intel-ipu6. Some of these errors can be removed by disabling the webcam in the UEFI firmware. See [here for a discussion of this issue](https://bbs.archlinux.org/viewtopic.php?id=297262).

## Firmware

> **This article or section needs expansion.** **Reason:** What about [fwupd](Fwupd.md)? (Discuss in [Talk:Dell XPS 13 (9340)](https://wiki.archlinux.org/title/Talk:Dell_XPS_13_%289340%29))

Ensure [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware) is installed for audio.

## Troubleshooting

### Intel Turbo Boost and eGPU Stuttering

When connected to an external PCIe device (eGPU), Intel Turbo Boost may cause micro-stuttering. The stuttering appears to be related to how the CPU’s power or frequency scaling interacts with the eGPU, which does not occur when using the internal display. To resolve this issue, disable Intel Turbo Boost in the Performance section of the UEFI firmware.
