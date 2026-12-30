---
title: "CUPS/Printer-specific problems: Samsung"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#Samsung"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: Samsung

Since 2016, or 2017, Samsung is no longer in the printers/scanners business. As of 2019, HP partially support some of Samsung printers/scanners. Before 2016, Samsung was a major player. Which is why there are still many Samsung machines around. In addition, Linux, and cups, keep evolving. The bottom line of all this is that supporting Samsung products is at a flux.

A major site for information about Samsung printers/scanners is [Samsung Unified Linux Driver Repository](https://www.bchemnet.com/suldr/). Despite its name, it is not affiliated by Samsung (HP). Neither it is devoted only to [samsung-unified-driver](https://aur.archlinux.org/packages/samsung-unified-driver/) (AUR). Yet the actual drivers suggested are the closed source from Samsung (HP). `samsung-unified-driver`, on the other hand, also encompass Windows and Mac. It might be the first stop to get a driver for a Samsung printer and scanner as it, or was, claim to support practically every one of these. Note that `samsung-unified-driver` includes software that can stand on its own, not tied to cups. If you can not get the printer to work with cups, you might try this route.

That said, there are more options. An overview is at [alternatives](https://www.bchemnet.com/suldr/alternatives.html).

- For [Samsung Printer Language](https://ghostarchive.org/archive/vj6tA), there is [splix](https://aur.archlinux.org/packages/splix/) (AUR). For a list of models that are supported, see its [home page](https://splix.sourceforge.net/). Other SPL Samsung printers, even though not in that list, might work with `splix`.
- QPDL (Quick Page Description Language) printers, some of which are supported by `splix`, are also supported by by `foo2qpdl`, provided by the [#foo2zjs](hp.md#foo2zjs) package. A list of known to work models is [here](https://web.archive.org/web/20210312142508/http://www.foo2qpdl.rkkda.com/).

`splix` and `foo2zjs` are free software.

You should also note that many Samsung printers support PostScript. Chances are that it will work with CUPS generic postscript printer, especially if it is only black & white and only printer, without a scanner added to it. Generic driver may be missing functionality or limited, for example in their support for duplex, color control, and resolution settings, and print quality may be lower.
