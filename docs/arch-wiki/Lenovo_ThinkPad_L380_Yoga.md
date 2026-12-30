---
title: "Lenovo ThinkPad L380 Yoga"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_ThinkPad_L380_Yoga"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831075
updated: "2025-04-05"
---

# Lenovo ThinkPad L380 Yoga

> **This article or section is a candidate for merging with [Laptop/Lenovo#L series](Laptop/Lenovo/lenovo.md#l-series).** **Notes:** Nothing in here that can't be summed in a single sentence. (Discuss in [Talk:Lenovo ThinkPad L380 Yoga](https://wiki.archlinux.org/title/Talk:Lenovo_ThinkPad_L380_Yoga))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| SD-card reader |  | Yes |
| Touchscreen |  | Yes |

## Additional Functionality

The [thinkpad-yoga-scripts-git](https://aur.archlinux.org/packages/thinkpad-yoga-scripts-git/) (AUR) package does not work well, because the TouchPad and TrackPoint manufacturer was changed. Using <https://github.com/ffejery/thinkpad-l380-yoga-scripts> instead works. See [makepkg](https://wiki.archlinux.org/title/Makepkg) on how to build it. There is also an AUR: [thinkpad-l380-yoga-scripts-git](https://aur.archlinux.org/packages/thinkpad-l380-yoga-scripts-git/) (AUR). Remember to edit the `/opt/thinkpad-l380-yoga-scripts/rotate/thinkpad-rotate.py` as hinted in the readme, because you will probably want the Touchscreen and Pen to rotate together with the screen.
