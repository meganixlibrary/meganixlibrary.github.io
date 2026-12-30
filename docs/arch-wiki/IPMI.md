---
title: "IPMI"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/IPMI"
license: "GFDL-1.3-or-later"
categories: ["System administration"]
revision: 886267
updated: "2026-09-26"
---

# IPMI

[Intelligent Platform Management Interface](https://en.wikipedia.org/wiki/Intelligent_Platform_Management_Interface) (IPMI) is a set of computer interface specifications for an autonomous computer subsystem that provides management and monitoring capabilities independently of the host system's CPU, firmware (BIOS or [UEFI](Unified_Extensible_Firmware_Interface.md)) and operating system.

Arch Linux has the following IPMI-related packages:

- **freeipmi** — Sensor monitoring, system event monitoring, power control, and serial-over-LAN (SOL).
  <https://www.gnu.org/software/freeipmi/> || [freeipmi](https://archlinux.org/packages/?name=freeipmi)

- **openipmi** — Full-function IPMI (Intelligent Platform Management Interface) system.
  <https://openipmi.sourceforge.net/> || [openipmi](https://archlinux.org/packages/?name=openipmi)

- **ipmiutil** — A simple program that lists results from the hardware detection library.
  <https://sourceforge.net/projects/ipmiutil/> || [ipmiutil](https://aur.archlinux.org/packages/ipmiutil/) (AUR)

- **ipmitool** — Command-line interface to IPMI-enabled devices.
  <https://github.com/ipmitool/ipmitool> || [ipmitool](https://archlinux.org/packages/?name=ipmitool)

- **ipmiview** — Supermicro IPMI tool.
  <https://www.supermicro.com/en/solutions/management-software/ipmi-utilities> || [ipmiview](https://aur.archlinux.org/packages/ipmiview/) (AUR)

- **ipmicfg** — Supermicro IPMI configuration tool.
  <https://www.supermicro.com/en/solutions/management-software/ipmi-utilities> || [ipmicfg](https://aur.archlinux.org/packages/ipmicfg/) (AUR)

> **This article or section needs expansion.** **Reason:** Needs info about how these tools differ (Discuss in [Talk:IPMI#Add more information about how listed utilities differ](https://wiki.archlinux.org/title/Talk:IPMI#Add_more_information_about_how_listed_utilities_differ))

## Firmware

To update the [Baseboard Management Controller](https://en.wikipedia.org/wiki/Baseboard_Management_Controller) firmware on Supermicro servers, you can use [supermicro-update-manager](https://aur.archlinux.org/packages/supermicro-update-manager/) (AUR).

## See also

- [Wikipedia:out-of-band management](https://en.wikipedia.org/wiki/out-of-band_management)
