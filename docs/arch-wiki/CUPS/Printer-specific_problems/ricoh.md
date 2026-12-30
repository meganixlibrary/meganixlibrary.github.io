---
title: "CUPS/Printer-specific problems: Ricoh"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#Ricoh"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: Ricoh

Install [openprinting-ppds-pxlmono-ricoh](https://aur.archlinux.org/packages/openprinting-ppds-pxlmono-ricoh/) (AUR) if your device is black and white, or [openprinting-ppds-pxlcolor-ricoh](https://aur.archlinux.org/packages/openprinting-ppds-pxlcolor-ricoh/) (AUR) if it is color. Note that Ricoh copiers are sometimes branded as Savin, Gestetner, Lanier, Rex-Rotary, Nashuatec, and/or IKON. So, if you have a device bearing one of these brands, it may be supported by these drivers as well.

- [List of supported black and white models](https://www.openprinting.org/driver/pxlmono-Ricoh)
- [List of supported color models](https://www.openprinting.org/driver/pxlcolor-Ricoh)

SG or GX series printers requiring [RPCS](https://en.wikipedia.org/wiki/en:Refined_Printing_Command_Stream) drivers may be suppported by [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR), which provides PPDs and needed filter programs found on the Japanese Ricoh website.

| Printer | Driver/filter | Notes |
|---|---|---|
| IPSiO GX e3300 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| IPSiO GX e5500 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| IPSiO SG 2010L | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| IPSiO SG 2100 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| IPSiO SG 3100 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| IPSiO SG 3100SF | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| IPSiO SG 7100 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 2200 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 2300 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 3100KE | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 3120SF | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 3120B SF | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 3200 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 3300 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 5100 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 5100FT | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 5200 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 5200FT | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| SG 7200 | [ricoh-rpcs-cups-bin](https://aur.archlinux.org/packages/ricoh-rpcs-cups-bin/) (AUR) | As the Japanese products seem to be called IPSiO instead of Aficio, products not listed here could still work with specific printer models. |
| 213W | *Generic PCL Laser* | Obtain a WPS code by holding down the Wi-Fi button for 2 seconds, then hitting the stop/start button. |
| **Printer** | **Driver/filter** | **Notes** |
