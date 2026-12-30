---
title: "HP EliteBook 2570p"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_EliteBook_2570p"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 853162
updated: "2025-11-17"
---

# HP EliteBook 2570p

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Pointstick |  | Yes |
| Keyboard |  | Yes |
| Video |  | Yes |
| Webcam |  | Yes |
| Ethernet |  | Yes |
| Bluetooth | `0a5c:21e1` | Partial |
| Card reader |  | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |
| Mobile broadband | `03f0:371d` | Yes |
| GPS |  | Yes |
| Fingerprint reader |  | No |

## Bluetooth

The integrated [Bluetooth](Bluetooth.md) device seems a bit buggy as a few random disconnects were observed in combination with some BT4.0 devices. One possible way to circumvent this is to replace the integrated Wi-Fi card with Wi-Fi+BT combo one such as Intel® Centrino® Advanced-N 6235 or similar (later 2570p BIOS-es should have WLAN whitelisting [removed](https://www.techinferno.com/index.php?/forums/topic/1982-125-hp-elitebook-2570p-owners-lounge/&page=41#comment-109982)) and then [connecting](https://www.techinferno.com/index.php?/forums/topic/1982-125-hp-elitebook-2570p-owners-lounge/&page=47#comment-132577) the Bluetooth interface of the card to the pins used by the docking connector. This is necessary as this laptop has no USB pins connected on the WLAN miniPCIe interface and the user also benefits from the Intel® Centrino® Advanced-N 6235's improved power efficiency over 6205.

## Power management

The following [kernel parameters](Kernel_parameters.md) can be enabled to provide additional power management for [Intel graphics](Intel_graphics.md). However, some of them are experimental on Ivy Bridge hardware and can lead to problems.

```
i915.i915_enable_fbc=1
drm.vblankoffdelay=1
```

This laptop has [ASPM](Power_management.md#active-state-power-management) disabled by default and even later versions of BIOS do not provide any options for enabling it. As this feature improves battery life for around 25%, it is a very useful one to have. It is possible to forcibly enable ASPM by using GRUB to write the proper bits to the configuration registers before the kernel is executed. The easiest way is to add the following to the `/etc/grub.d/01_enable-aspm`:

`/etc/grub.d/01_enable-aspm`
```
#! /bin/sh
set -e

prefix="/usr"
exec_prefix="/usr"
datarootdir="/usr/share"

. "${datarootdir}/grub/grub-mkconfig_lib"

export TEXTDOMAIN=grub
export TEXTDOMAINDIR="${datarootdir}/locale"

# HP EliteBook 2570p ASPM hardware enable
echo "write_byte 0xB9CF506D 0x03" # Enable in ACPI FADT/FACP (BIOS F.40-)
echo "write_byte 0xB9FFC06D 0x03" # Enable in ACPI FADT/FACP (BIOS F.40+)
echo "write_byte 0xB9FFC019 0x10" # Correct checksum
```

If ASPM has been successfully enabled, there will be no complaints from running `dmesg | grep ASPM` as root. Forcing ASPM in software with `pcie_aspm=force` [kernel parameter](Kernel_parameters.md) is not needed, however ASPM still needs to be enabled for every PCI device after the kernel is booted. This can be done by a [startup script](Autostarting.md) and its contents should be:

```
# HP EliteBook 2570p ASPM hardware enable
setpci -s "00:1c.0" "50.b=0x43" # PCI Express Root Port 1
setpci -s "00:1c.1" "50.b=0x43" # ExpressCard (alternatively 50.b=0x03)
setpci -s "00:1c.2" "50.b=0x43" # PCI Express Root Port 3
setpci -s "00:1c.3" "50.b=0x43" # PCI Express Root Port 4
setpci -s "02:00.0" "90.b=0x43" # SD/MMC Host Controller
setpci -s "02:00.2" "90.b=0x43" # SD Host Controller
setpci -s "03:00.0" "f0.b=0x43" # Network controller
```

Some of the lines are commented out because ASPM does not work properly with some WLAN cards (Intel® Centrino® Advanced-N 6235 for example), causing the kernel to not detect the card after some time (a reboot is needed). The final check if everything is set up correctly can be performed after a reboot by running `lspci -vv | grep ASPM.*abled\;` (as root).

## See also

- **HP Battery Check** tool in [HP Support Assistant](https://h20565.www2.hp.com/hpsc/swd/public/detail?sp4ts.oid=5284308&swItemId=ob_156672_1&swEnvOid=4059) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2023-05-07—domain name not resolved\] package is a Windows-only tool to display additional battery info such as per-cell readings and recharge cycle count
- [HP EliteBook 2570p users' forum](https://www.techinferno.com/index.php?/forums/topic/1982-125-hp-elitebook-2570p-owners-lounge/)
- [NotebookReview's review](http://www.notebookreview.com/notebookreview/hp-elitebook-2570p-review/)
- [NotebookCheck's review](https://www.notebookcheck.net/Review-HP-Elitebook-2570p-B6Q10EA-Notebook.82051.0.html)
- Possible PM tweaks: [1](https://www.techinferno.com/index.php?/forums/topic/1982-125-hp-elitebook-2570p-owners-lounge/#comment-35271) and [2](https://www.techinferno.com/index.php?/forums/topic/1982-125-hp-elitebook-2570p-owners-lounge/&page=41#comment-111566)
- Enabling ASPM with GRUB: [1](https://www.techinferno.com/index.php?/forums/topic/1982-125-hp-elitebook-2570p-owners-lounge/&page=42#comment-117096) and [2](http://forum.notebookreview.com/threads/hp-elitebook-2560p-owners-lounge.586353/page-15#post-8375856)
- [Linux User Guide](https://h20565.www2.hp.com/portal/site/hpsc/template.PAGE/action.process/public/psi/manualsDisplay/?sp4ts.oid=5259393&javax.portlet.action=true&spf_p.tpst=psiContentDisplay&javax.portlet.begCacheTok=com.vignette.cachetoken&spf_p.prp_psiContentDisplay=wsrp-interactionState%3DdocId%253Demr_na-c03500525%257CdocLocale%253Den_US&javax.portlet.endCacheTok=com.vignette.cachetoken) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2023-05-07—domain name not resolved\]
- [Specifications](https://web.archive.org/web/20210615165314/https://support.hp.com/bg-en/document/c03412731)
- [Maintenance and Service Guide](https://www.hp.com/ctg/Manual/c03559419.pdf) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—HTTP 404\]
- [EoL Disassembly Guide](https://www.hp.com/hpinfo/globalcitizenship/environment/productdata/Countries/_MultiCountry/disassembly_notebo_2012627193535.pdf) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—HTTP 404\]
- [HP EliteBook 2560p schematic](https://elektrotanya.com/hp_elitebook_2560p_probook_4530s_inventec_styx_rev_ax2_sch.pdf/download.html)
