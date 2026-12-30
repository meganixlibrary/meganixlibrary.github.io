---
title: "Linux firmware"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Linux_firmware"
license: "GFDL-1.3-or-later"
aliases: ["Firmware"]
categories: ["Hardware", "Kernel"]
revision: 865909
updated: "2026-02-16"
---

# Linux firmware

**Related articles**

- [Kernel](Kernel.md)
- [Microcode](Microcode.md)
- [fwupd](Fwupd.md)

[Linux firmware](https://gitlab.com/kernel-firmware/linux-firmware#linux-firmware) is a collection of firmware [binary blobs](https://en.wikipedia.org/wiki/Binary_blob) distributed alongside the [kernel](https://en.wikipedia.org/wiki/Linux_kernel), necessary for partial or full functionality of certain hardware devices. These binary blobs were never permitted to include in a [GPL](https://en.wikipedia.org/wiki/GNU_General_Public_License)'d work, but have been permitted to redistribute under separate cover.

Typical kinds of hardware requiring [firmware](https://en.wikipedia.org/wiki/Firmware):

- [GPUs](Graphics_processing_unit.md),
- [Wired](Network_configuration/Ethernet.md) network adapters,
- [Wireless](Network_configuration/Wireless.md) network adapters,
- [Bluetooth](Bluetooth.md) controllers,
- Sound cards—[professional audio](Professional_audio.md) or onboard audio.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) [meta package](https://wiki.archlinux.org/title/Meta_package_and_package_group#Difference_between_meta_package_and_package_group) to pull all commonly used firmware. This is the recommended way for most users. To save some space you could opt into installing firmware only for individual hardware vendors your system uses.

> **Warning:** Lack of necessary firmware could make your system inoperable.

Primary packages pulled by [linux-firmware](https://archlinux.org/packages/?name=linux-firmware):

- [linux-firmware-amdgpu](https://archlinux.org/packages/?name=linux-firmware-amdgpu) — [AMD](AMDGPU.md) Radeon GPUs,
- [linux-firmware-atheros](https://archlinux.org/packages/?name=linux-firmware-atheros) — [Qualcomm Atheros](https://en.wikipedia.org/wiki/Atheros) Wi-Fi and Bluetooth adapters,
- [linux-firmware-broadcom](https://archlinux.org/packages/?name=linux-firmware-broadcom) — [Broadcom](Broadcom_wireless.md) and [Cypress](https://en.wikipedia.org/wiki/Cypress_Semiconductor) network adapters,
- [linux-firmware-cirrus](https://archlinux.org/packages/?name=linux-firmware-cirrus) — [Cirrus Logic](https://en.wikipedia.org/wiki/Cirrus_Logic) audio devices,
- [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel) — [Intel](Intel_graphics.md) audio devices, Bluetooth adapters, GPUs, network adapters, NPUs, webcams and other various devices,
- [linux-firmware-mediatek](https://archlinux.org/packages/?name=linux-firmware-mediatek) — [MediaTek](https://en.wikipedia.org/wiki/MediaTek) and [Ralink](https://en.wikipedia.org/wiki/Ralink) network adapters,
- [linux-firmware-nvidia](https://archlinux.org/packages/?name=linux-firmware-nvidia) — [NVIDIA](NVIDIA.md) GPUs and SoCs,
- [linux-firmware-other](https://archlinux.org/packages/?name=linux-firmware-other) — unsorted various devices,
- [linux-firmware-radeon](https://archlinux.org/packages/?name=linux-firmware-radeon) — [ATI](ATI.md) Radeon GPUs,
- [linux-firmware-realtek](https://archlinux.org/packages/?name=linux-firmware-realtek) — [Realtek](https://en.wikipedia.org/wiki/Realtek) network and Bluetooth adapters.

Optional packages:

- [linux-firmware-liquidio](https://archlinux.org/packages/?name=linux-firmware-liquidio) — [Cavium](https://en.wikipedia.org/wiki/Cavium) LiquidIO server adapters,
- [linux-firmware-marvell](https://archlinux.org/packages/?name=linux-firmware-marvell) — [Marvell](https://en.wikipedia.org/wiki/Marvell_Technology) network adapters,
- [linux-firmware-mellanox](https://archlinux.org/packages/?name=linux-firmware-mellanox) — [Mellanox](https://en.wikipedia.org/wiki/Mellanox_Technologies) Spectrum switches,
- [linux-firmware-nfp](https://archlinux.org/packages/?name=linux-firmware-nfp) — [Netronome](https://netronome.com/) Flow Processors,
- [linux-firmware-qcom](https://archlinux.org/packages/?name=linux-firmware-qcom) — [Qualcomm](https://en.wikipedia.org/wiki/Qualcomm) SoCs,
- [linux-firmware-qlogic](https://archlinux.org/packages/?name=linux-firmware-qlogic) — [QLogic](https://en.wikipedia.org/wiki/QLogic) networked devices.

Third-party packages:

- [alsa-firmware](https://archlinux.org/packages/?name=alsa-firmware) — loader programs in [alsa-tools](https://archlinux.org/packages/?name=alsa-tools) and hotplug firmware loader, see [ALSA#Firmware](Advanced_Linux_Sound_Architecture.md#firmware),
- [sane-gt68xx-firmware](https://archlinux.org/packages/?name=sane-gt68xx-firmware) — [gt68xx](http://www.meier-geinitz.de/sane/gt68xx-backend/)-based scanners,
- [sigrok-firmware-fx2lafw](https://archlinux.org/packages/?name=sigrok-firmware-fx2lafw) — [FX2 logic analyzers](https://sigrok.org/wiki/Fx2lafw),
- [sof-firmware](https://archlinux.org/packages/?name=sof-firmware) — [Sound Open Firmware](Advanced_Linux_Sound_Architecture.md#firmware).

## Tips and tricks

### Detecting loaded firmware

Sometimes you want to know what firmware is loaded by your system, for debugging or to pick firmware packages to install. That could be achieved using [dynamic debug](https://docs.kernel.org/admin-guide/dynamic-debug-howto.html):

- Add `dyndbg="func fw_log_firmware_info +p"` to the [kernel parameters](Kernel_parameters.md).
  > **Note:** The quotes may need to be escaped depending upon [boot loader](Arch_boot_process.md#boot-loader).

- List *loaded firmware* after modifying the kernel parameters:

`# journalctl -kg 'loaded f'`
```
Jan 01 00:00:00 example kernel: amdgpu 0000:03:00.0: Loaded FW: amdgpu/psp_13_0_0_sos.bin, sha256: SHA_sum
Jan 01 00:00:00 example kernel: amdgpu 0000:6d:00.0: Loaded FW: amdgpu/vcn_3_1_2.bin, sha256: SHA_sum
…
Jan 01 00:00:00 example kernel: bluetooth hci0: Loaded FW: mediatek/BT_RAM_CODE_MT7922_1_1_hdr.bin, sha256: SHA_sum
Jan 01 00:00:00 example kernel: mt7921e 0000:0a:00.0: Loaded FW: mediatek/WIFI_RAM_CODE_MT7922_1.bin, sha256: SHA_sum
…
```

## See also

- [Gentoo:Linux firmware](https://wiki.gentoo.org/wiki/Linux_firmware)
