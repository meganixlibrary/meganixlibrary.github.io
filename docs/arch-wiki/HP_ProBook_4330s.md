---
title: "HP ProBook 4330s"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/HP_ProBook_4330s"
license: "GFDL-1.3-or-later"
categories: ["HP"]
revision: 885545
updated: "2026-09-12"
---

# HP ProBook 4330s

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Audio |  | Yes |
| Ethernet |  | Yes |
| Wireless |  | Yes |
| Bluetooth |  | Untested |
| Touchpad |  | Yes |
| Card reader |  | Yes |
| Webcam |  | Yes |

## Fan throttling

The fan can be controlled (throttled) in software, otherwise it never shuts off, even if the BIOS option "Fan always on while on AC power" is disabled. There are two programs supporting the 4330s:

- [NoteBook FanControl](https://github.com/hirschmann/nbfc)
- A daemonized script [in Python](https://github.com/deanrock/probook-fan-control) or [in Ruby](https://github.com/opinsys/puavo-hw-tools/tree/master/bin).

## Synaptics Touchpad

The [xf86-input-synaptics](https://archlinux.org/packages/?name=xf86-input-synaptics) driver is needed (see [Touchpad Synaptics](Touchpad_Synaptics.md)) for the touchpad to work, but the pointstick works out of the box.

## WLAN BIOS whitelist

HP BIOS allows only certain WLAN cards (whitelisting) to be used. This can be worked around by adding the following as the first GRUB command in every OS entry:

```
write_dword 0xFED1F418 0x1F501FEB
```

You can read more on engineering this hack on an [archive of its author blog](https://web.archive.org/web/20190319081929/http://milksnot.com/content/project-dirty-laundry-how-defeat-whitelisting-without-bios-modding).

## See also

- [Linux User Guide](https://h10032.www1.hp.com/ctg/Manual/c02879204.pdf)
- [Maintenance and Service Guide](https://h10032.www1.hp.com/ctg/Manual/c03054507.pdf)
